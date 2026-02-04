import asyncio

from common.consts import Contours
from config import ContourConfig, TELEGRAM_BOT
from handlers.tg_handlers import dispatcher


async def _run_prod() -> None:
    pass


async def _run_local() -> None:
    await dispatcher.start_polling(TELEGRAM_BOT)


async def main():
    contour = ContourConfig().contour
    match contour:
        case Contours.PRODUCTION:
            await _run_prod()
        case Contours.LOCAL:
            await _run_local()


if __name__ == "__main__":
    asyncio.run(main())
