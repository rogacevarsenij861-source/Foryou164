import asyncio
import os

from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.types import (
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    Message,
    WebAppInfo,
)

# Токен и URL берутся из переменных окружения (задаются на Railway/Render)
BOT_TOKEN = os.getenv("BOT_TOKEN", "PUT_YOUR_TOKEN_HERE")
WEBAPP_URL = os.getenv("WEBAPP_URL", "https://your-app.netlify.app")


def main_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="открыть",
                    web_app=WebAppInfo(url=WEBAPP_URL),
                )
            ]
        ]
    )


dp = Dispatcher()


@dp.message(CommandStart())
async def on_start(message: Message):
    await message.answer(
        text="для тебя 🌸",
        reply_markup=main_keyboard(),
    )


@dp.message(F.text == "для тебя")
async def on_for_you(message: Message):
    await message.answer(
        text="для тебя 🌸",
        reply_markup=main_keyboard(),
    )


async def main():
    bot = Bot(token=BOT_TOKEN)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
