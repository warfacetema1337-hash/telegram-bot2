from aiogram import Bot, Dispatcher, F
from aiogram.types import Message
from aiogram.types import InlineKeyboardMarkup
from aiogram.types import InlineKeyboardButton
from aiogram.types import CallbackQuery

from dotenv import load_dotenv

import asyncio
import os

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
CHANNEL_ID = os.getenv("CHANNEL_ID")
ADMIN_ID = int(os.getenv("ADMIN_ID"))

bot = Bot(BOT_TOKEN)
dp = Dispatcher()

posts = {}

@dp.message()
async def new_post(message: Message):

    post_id = len(posts) + 1

    posts[post_id] = message.text

    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="✅ Опубликовать",
                    callback_data=f"yes_{post_id}"
                ),

                InlineKeyboardButton(
                    text="❌ Отклонить",
                    callback_data=f"no_{post_id}"
                )
            ]
        ]
    )

    await bot.send_message(
        ADMIN_ID,
        f"Новая предложка:\n\n{message.text}",
        reply_markup=keyboard
    )

    await message.answer("Предложка отправлена.")

@dp.callback_query(F.data.startswith("yes_"))
async def approve(callback: CallbackQuery):

    post_id = int(callback.data.split("_")[1])

    text = posts[post_id]

    await bot.send_message(
        CHANNEL_ID,
        text
    )

    await callback.message.edit_text(
        f"✅ Опубликовано:\n\n{text}"
    )

@dp.callback_query(F.data.startswith("no_"))
async def reject(callback: CallbackQuery):

    post_id = int(callback.data.split("_")[1])

    text = posts[post_id]

    await callback.message.edit_text(
        f"❌ Отклонено:\n\n{text}"
    )

import asyncio

async def main():
    print("БОТ ЗАПУЩЕН")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
from flask import Flask
import threading

app = Flask(__name__)

@app.route('/')
def home():
    return "Bot is running"

def run_web():
    app.run(host="0.0.0.0", port=10000)

threading.Thread(target=run_web).start()