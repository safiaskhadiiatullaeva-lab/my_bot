import os
import asyncio
import logging

from dotenv import load_dotenv
from aiogram.types import Message
from aiogram import Bot, Dispatcher,F
from aiogram.filters import CommandStart, Command
from pyexpat.errors import messages
load_dotenv()

TOKEN = os.getenv("BOT_TOKEN")
dp = Dispatcher()

IMAGE = "://img.magnific.com/fhttpsree-photo/cheerful-woman-t-shirt-showing-thumb-up-smiling-approve-like-girl-with-short-hair-natural-look-praise-good-work-standing-white-wall_176420-34361.jpg"



@dp.message(CommandStart())
async def command_start(message: Message):
    await message.answer("Assalomu alaykum Bot ga Xush kelibsiz!")

@dp.message(Command("help"))
async def command_help(message: Message):
     await message.answer("Salom sizga nima yordam bera olaman!")


@dp.message(F.text)
async def get_text(message: Message):
    if message.text == "hi" or message.text == "salom":
        await message.reply("Hi👋 nima gap")
    elif message.text == "nima gap":
        await message.reply("nima gap😅")
    else:
        await message.reply("🫨")


@dp.message(F.photo)
async def get_photo(message: Message):
    await message.answer_photo(IMAGE,caption="Ha rasa yaxshi")


@dp.message(Command("about"))
async def about(message: Message):
    await message.answer("Men haqimda qisqacha ma'lumot")


@dp.message(Command("start"))
async def start(message: Message):
    await message.answer("Va alaykum assalom!")


from datetime import datetime

@dp.message(Command("time"))
async def time(message: Message):
    await message.answer(str(datetime.now()))


@dp.message(F.text)
async def kalk(message: Message):
    await message.answer(str(eval(message.text)))


async def main():
    bot = Bot(token=TOKEN)
    await dp.start_polling(bot)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())