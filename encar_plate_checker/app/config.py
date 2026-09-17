from aiogram import Bot
from pydantic import Field
from pydantic_settings import BaseSettings

from common.consts import Contours


class TelegramBotConfig(BaseSettings):
    token: str = Field(alias="TELEGRAM_BOT_TOKEN")
    allowed_tg_usernames: list[str] = Field(alias="ALLOWED_TG_USERNAMES")


TELEGRAM_BOT = Bot(token=TelegramBotConfig().token)


class ProxiesConfig(BaseSettings):
    proxies: list[str] = Field(alias="PROXIES")


class ContourConfig(BaseSettings):
    contour: Contours = Field(alias="CONTOUR")
