import asyncio

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from config.config import Config, load_config
from handlers import handlers
from keyboards.set_menu import set_main_menu
from database.create_tables import create_models


async def main() -> None:
    config: Config = load_config()
    bot = Bot(token=config.bot.token, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    dp = Dispatcher()
    dp.workflow_data.update({'api_key': config.api_key, 'pid': config.pid})
    create_models()
    await set_main_menu(bot)
    dp.include_router(handlers.router)
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)

asyncio.run(main())