from aiohttp import web

from config import TELEGRAM_BOT
from handlers.tg_handlers import dispatcher


async def handle_tg_webhook(request: web.Request) -> web.Response:
    update = await request.json()
    await dispatcher.feed_webhook_update(TELEGRAM_BOT, update)
    return web.Response()
