from collections.abc import Callable, Awaitable
from typing import TypeVar

from aiogram.types import Message


HandlerType = TypeVar(
    "HandlerType",
    bound=Callable[[Message], Awaitable[None]]
)
