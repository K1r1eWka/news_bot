from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import CommandStart
from aiogram.types import BotCommand
from aiogram.enums import ParseMode
from aiogram.types import BotCommandScopeAllPrivateChats

from keyboards import get_news_kb, del_get_news_kb, link_kb, get_more_news_kb


import asyncio
import os
from dotenv import find_dotenv, load_dotenv

from news_data import get_news

  

load_dotenv(find_dotenv())
news = get_news()

bot = Bot(token=os.getenv("YOUR_TELEGRAM_TOKEN"))
dp = Dispatcher()

commands_list = [
    BotCommand(command="/start", description="старт бота")
]

  

@dp.message(CommandStart())
async def cmd_start(message: types.Message):
    await message.answer("Привет хочешь узнать самые свежие новости на сегодня, тогда нажми на кнопку ниже 'Новости на сегодня'и получи свою порцию новостей!", reply_markup=get_news_kb)


@dp.message(F.text.contains("Новости на сегодня"))
@dp.message(F.text.contains("Хочу еще новостей"))
async def show_news(message: types.Message):
    await message.answer("Нахожу свежие новости...", reply_markup=del_get_news_kb)
    for _ in range(5):
        try:
            await asyncio.sleep(0.5)
            new = next(news)
            news_title = new[0]
            news_link = new[1]
            kb = await link_kb(news_link)
            await message.answer_photo(photo=new[2], caption=f"🗞️  <b>{news_title}</b>", parse_mode=ParseMode.HTML, reply_markup=kb)
        except StopIteration:
            await message.answer("🔚 Свежие новости на сегодня закончились!")
            break

    await message.answer("Хочешь еще новостей?", reply_markup=get_more_news_kb)



        
  
async def main():
    await bot.delete_webhook(drop_pending_updates=True)
    await bot.set_my_commands(commands=commands_list, scope=BotCommandScopeAllPrivateChats())
    await dp.start_polling(bot)

  

if __name__ == "__main__":
    asyncio.run(main()) 