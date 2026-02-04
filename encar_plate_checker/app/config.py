from aiogram import Bot
from pydantic import Field
from pydantic_settings import BaseSettings

from common.consts import Contours


class TelegramBotConfig(BaseSettings):
    token: str = Field(alias="TELEGRAM_BOT_TOKEN")


TELEGRAM_BOT = Bot(token=TelegramBotConfig().token)


class ContourConfig(BaseSettings):
    contour: Contours = Field(alias="CONTOUR")
