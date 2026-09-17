from repos.encar_ad_repo import EncarAdRepo
from .models import CarInfo, AdInfo


class CarInfoGetter:
    def __init__(self, encar_ad_repo: EncarAdRepo) -> None:
        self._encar_ad_repo = encar_ad_repo

    async def get_car_info_by_number(self, plate_number: str) -> CarInfo:
        raw_ad_links = await self._encar_ad_repo.get_ad_links_by_plate_number(plate_number=plate_number)
        ad_links = [AdInfo(**link.model_dump()) for link in raw_ad_links]
        return CarInfo(
            plate_number=plate_number,
            ads=ad_links,
        )
