import re
from collections.abc import Awaitable, Callable

from aiogram.enums import ContentType
from aiogram.types import Message

from config import TELEGRAM_BOT


class PlateNumbersGetter:
    def __init__(self) -> None:
        self._bot = TELEGRAM_BOT
        self._content_getters_map: dict[ContentType, Callable[[Message], Awaitable[str]]] = {
            ContentType.DOCUMENT: self._get_content_document,
            ContentType.TEXT: self._get_content_text,
        }

    async def get_plate_numbers(self, message: Message) -> list[str]:
        content_type = ContentType(message.content_type)
        raw_content = await self._content_getters_map[content_type](message)
        pattern = re.compile(r'^\d{3}.\d{4}$')
        return [line for line in raw_content.splitlines() if pattern.match(line)]

    async def _get_content_document(self, message: Message) -> str:
        file_buffer = await self._bot.download(message.document.file_id)
        with file_buffer:
            return file_buffer.read().decode()

    async def _get_content_text(self, message: Message) -> str:
        return message.text
