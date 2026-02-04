from repos.encar_ad_repo import get_encar_ad_repo
from .car_info_getter import CarInfoGetter


def get_car_info_getter() -> CarInfoGetter:
    return CarInfoGetter(encar_ad_repo=get_encar_ad_repo())
