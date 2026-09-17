from aiogram import Dispatcher
from .message_handler import message_router

_routers = [
    message_router,
]
dispatcher = Dispatcher()
dispatcher.include_routers(*_routers)
