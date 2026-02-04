from repos.encar_ad_repo import EncarAdRepo
from .models import CarInfo


class CarInfoGetter:
    def __init__(self, encar_ad_repo: EncarAdRepo) -> None:
        self._encar_ad_repo = encar_ad_repo

    async def get_car_info_by_number(self, plate_number: str) -> CarInfo:
        ad_links = await self._encar_ad_repo.get_ad_links_by_plate_number(plate_number=plate_number)
        return CarInfo(
            plate_number=plate_number,
            ad_links=ad_links,
        )
