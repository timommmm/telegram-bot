from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
import asyncio

# Токен твоего бота
BOT_TOKEN = "8388195492:AAHnAu-qyd_Jn9H9o2BKMmVxVEgD2PSTKe8"

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

def create_links_keyboard():
    """Инлайн-клавиатура с кнопками на соцсети"""
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="📺 Rutube", url="https://rutube.ru/channel/45561662")],
            [InlineKeyboardButton(text="🎮 Twitch", url="https://www.twitch.tv/phoenix_so3?sr=a")],
            [InlineKeyboardButton(text="🎮 Commander Pass", url="https://link.standoff2.com/ru/referral/bind/199997168")],
            [InlineKeyboardButton(text="📢 Telegram канал", url="https://t.me/GoldnPhonX")]
        ]
    )
    return keyboard

@dp.message(Command("start"))
async def start_command(message: types.Message):
    await message.answer(
        "Привет. Это бот канала https://t.me/GoldnPhonX\n\n"
        "Вот все ссылки:",
        reply_markup=create_links_keyboard()
    )

async def main():
    print("🤖 Бот работает! Напиши /start в Telegram")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())