from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, ReplyKeyboardRemove
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
get_news_kb = ReplyKeyboardMarkup(
    keyboard = [
        [KeyboardButton(text=" 📰 Новости на сегодня")]
    ],
    resize_keyboard = True,
    input_field_placeholder = "узнай новости на сегодня"
)

get_more_news_kb = ReplyKeyboardMarkup(
    keyboard = [
        [KeyboardButton(text=" 📰 Хочу еще новостей")]
    ],
    resize_keyboard = True,
    input_field_placeholder = "хочешь еще новостей?"
)




del_get_news_kb = ReplyKeyboardRemove()

async def link_kb(news_url):
    inline_link_kb = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="ссылка", url=news_url)]
        ]
    )
    return inline_link_kb
