from pydantic import BaseModel


class AdInfo(BaseModel):
    ad_link: str
    is_contract: bool = False


class CarInfo(BaseModel):
    plate_number: str
    ads: list[AdInfo]
