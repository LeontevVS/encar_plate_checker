from aiogram import Router
from aiogram.types import Message

from services.plate_checking_task_processor.instance import get_plate_checking_task_processor
from .auth.auth_by_tg_name_decorator import auth_by_tg_name


message_router = Router()


@message_router.message()
@auth_by_tg_name
async def message_handler(message: Message) -> None:
    service = get_plate_checking_task_processor()
    await service.process_plate_checking_task(message=message)
