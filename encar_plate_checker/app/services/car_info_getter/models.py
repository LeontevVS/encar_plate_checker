from pydantic import BaseModel


class CarInfo(BaseModel):
    plate_number: str
    ad_links: list[str]
