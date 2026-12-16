import os
import asyncio
import logging

from datetime import datetime
from dotenv import load_dotenv
from aiogram.types import Message
from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart, Command

load_dotenv()

TOKEN = os.getenv("BOT_TOKEN")
dp = Dispatcher()

IMAGE = "https://img.magnific.com/free-photo/cheerful-woman-t-shirt-showing-thumb-up-smiling-approve-like-girl-with-short-hair-natural-look-praise-good-work-standing-white-wall_176420-34361.jpg"


@dp.message(CommandStart())
async def command_start(message: Message):
    await message.answer("Assalomu alaykum Bot ga Xush kelibsiz!")


@dp.message(Command("help"))
async def command_help(message: Message):
    await message.answer("Salom sizga nima yordam bera olaman!")


@dp.message(Command("about"))
async def command_about(message: Message):
    await message.answer("My name is Musharraf I'm AI Software Engineer")


@dp.message(Command("time"))
async def command_time(message: Message):
    sana = datetime.now().strftime("%Y-%m-%d")
    vaqt = datetime.now().strftime("%H:%M:%S")
    await message.answer(f"Hozirgi sana: {sana} vaqt: {vaqt}")


@dp.message(F.text)
async def calc(message: Message):
    code = eval(message.text)
    await message.answer(f"{message.text}={code}")


@dp.message(F.sticker)
async def command_sticker(message: Message):
    await message.answer_sticker("CAACAgQAAxkBAAMLayIhbLeZZjVzrRGnkoVwds4GWDwAArIXAALSywhS9vMMpeEywSk9BA")


@dp.message(F.text)
async def get_text(message: Message):
    if message.text == "hi" or message.text == "salom":
        await message.reply("Hi 👋️ nima gap")
    elif message.text == "nima gap":
        await message.reply("nima gap 😅")
    else:
        await message.reply("🫨")


@dp.message(F.photo)
async def get_photo(message: Message):
    await message.answer_photo(IMAGE, caption="Ha rasm yaxshi")


async def main():
    bot = Bot(token=TOKEN)
    await dp.start_polling(bot)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())
