import asyncio
import ssl

from aiogram.types import BufferedInputFile
from aiogram.webhook.aiohttp_server import setup_application
from aiohttp import web

from common.consts import Contours
from config import ContourConfig, TELEGRAM_BOT
from handlers.tg_handlers import dispatcher
from handlers.web_handlers.tg_webhook import handle_tg_webhook

CERT_PATH = "/certs/fullchain.pem"
KEY_PATH = "/certs/privkey.pem"


def _run_prod() -> None:
    async def on_startup(app):
        with open(CERT_PATH, "rb") as file:
            content = file.read()
        file = BufferedInputFile(
            content,
            filename="fullchain.pem",
        )
        await TELEGRAM_BOT.set_webhook(
            url="https://194.87.250.115:8443/api/v1/tg/webhook",
            certificate=file,
            drop_pending_updates=True,
        )
        print("Webhook set")

    async def on_shutdown(app):
        await TELEGRAM_BOT.delete_webhook()
        await TELEGRAM_BOT.session.close()
        print("on_shutdown")

    application = web.Application()
    application.router.add_post("/api/v1/tg/webhook", handle_tg_webhook)
    application.on_startup.append(on_startup)
    application.on_shutdown.append(on_shutdown)

    ssl_context = ssl.create_default_context(ssl.Purpose.CLIENT_AUTH)
    ssl_context.load_cert_chain(CERT_PATH, KEY_PATH)

    web.run_app(
        application,
        host="0.0.0.0",
        port=8443,
        ssl_context=ssl_context,
    )


def _run_local() -> None:
    asyncio.run(dispatcher.start_polling(TELEGRAM_BOT))


def main():
    contour = ContourConfig().contour
    match contour:
        case Contours.PRODUCTION:
            _run_prod()
        case Contours.LOCAL:
            _run_local()


if __name__ == "__main__":
    main()
