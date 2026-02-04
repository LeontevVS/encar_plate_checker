from aiogram import Router
from aiogram.types import Message

from services.plate_numbers_getter import get_plate_numbers_getter
from .auth.auth_by_tg_name_decorator import auth_by_tg_name


message_router = Router()


@message_router.message()
@auth_by_tg_name
async def message_handler(message: Message) -> None:
    response = "Принял в работу, мой господин"
    plate_numbers_getter = get_plate_numbers_getter()
    plate_numbers = await plate_numbers_getter.get_plate_numbers(message)
    if not plate_numbers:
        await message.answer("invalid data")
        return
    await message.answer(" bobr\n".join(plate_numbers))
