from .models import CarInfo


class CarInfoGetter:
    def __init__(self) -> None:
        pass

    async def get_car_info_by_number(self, plate_number: str) -> CarInfo | None:
        pass
