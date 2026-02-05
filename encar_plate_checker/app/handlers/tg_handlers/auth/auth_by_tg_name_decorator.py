import functools

from aiogram.types import Message

from config import TelegramBotConfig
from .handler_type import HandlerType


# _ALLOWED_TG_USERNAMES = (
#     "leontev_vs",
#     "alenavitalna",
# )


def auth_by_tg_name(func: HandlerType) -> HandlerType:
    @functools.wraps(func)
    async def wrapper(message: Message) -> None:
        if not message.from_user.username in TelegramBotConfig().allowed_tg_usernames:
            await message.answer("no-no-no, mr. Fish!")
            return
        await func(message)
    return wrapper
