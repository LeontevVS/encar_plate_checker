import asyncio
from datetime import UTC, datetime

from aiogram.types import Message, BufferedInputFile

from services.car_info_getter import CarInfoGetter, CarInfo
from services.plate_numbers_getter import PlateNumbersGetter


class PlateCheckingTaskProcessor:
    def __init__(
        self,
        plate_numbers_getter: PlateNumbersGetter,
        car_info_getter: CarInfoGetter
    ) -> None:
        self._plate_numbers_getter = plate_numbers_getter
        self._car_info_getter = car_info_getter

    async def process_plate_checking_task(self, message: Message) -> None:
        plate_numbers = await self._plate_numbers_getter.get_plate_numbers(message)
        if not plate_numbers:
            await message.answer("invalid data")
            return
        cars_info = []
        for plate_number in plate_numbers:
            car_info = await self._car_info_getter.get_car_info_by_number(plate_number=plate_number)
            cars_info.append(car_info)
            await asyncio.sleep(1)
        response = await self._get_formated_resp_text(cars_info=cars_info)
        filename = f"ad_links_{int(datetime.now(tz=UTC).timestamp())}.txt"
        file = BufferedInputFile(
            response.encode("utf-8"),
            filename=filename,
        )
        await message.answer_document(file)

    async def _get_formated_resp_text(self, cars_info: list[CarInfo]) -> str:
        res = ""
        for car_info in cars_info:
            res += f"{car_info.plate_number}\n"
            for ad in car_info.ads:
                ad_link_str = ad.ad_link
                if ad.is_contract:
                    ad_link_str = "[contract] " + ad_link_str
                res += f"\t{ad_link_str}\n"
        return res
