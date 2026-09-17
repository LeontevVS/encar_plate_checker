from services.car_info_getter import get_car_info_getter
from services.plate_numbers_getter import get_plate_numbers_getter
from .plate_checking_task_processor import PlateCheckingTaskProcessor


def get_plate_checking_task_processor() -> PlateCheckingTaskProcessor:
    return PlateCheckingTaskProcessor(
        plate_numbers_getter=get_plate_numbers_getter(),
        car_info_getter=get_car_info_getter(),
    )
