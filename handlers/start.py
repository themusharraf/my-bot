from aiogram import Router
from aiogram.types import Message
from datetime import datetime
from aiogram.filters.command import Command, CommandStart

router = Router()


@router.message(CommandStart())
async def command_start(message: Message):
    await message.answer("Assalomu alaykum Bot ga Xush kelibsiz!")


@router.message(Command("help"))
async def command_help(message: Message):
    await message.answer("Salom sizga nima yordam bera olaman!")


@router.message(Command("about"))
async def command_about(message: Message):
    await message.answer("My name is Musharraf I'm AI Software Engineer")


@router.message(Command("time"))
async def command_time(message: Message):
    sana = datetime.now().strftime("%Y-%m-%d")
    vaqt = datetime.now().strftime("%H:%M:%S")
    await message.answer(f"Hozirgi sana: {sana} vaqt: {vaqt}")
