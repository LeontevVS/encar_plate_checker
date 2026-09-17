from pydantic import BaseModel


class EncarAdInfo(BaseModel):
    ad_link: str
    is_contract: bool = False
