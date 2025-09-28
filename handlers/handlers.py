from peewee import IntegrityError
from aiogram import F, Router
from aiogram.filters import Command, CommandStart
from aiogram.types import Message, CallbackQuery
import httpx

from lexicon.lexicon import LEXICON_RU
from database.models import User
from database.db import save_history, save_favorite
from keyboards.opportunities_kb import (create_opportunities_keyboard, save_or_choose,
                                        create_categories_keyboard, create_countries_keyboard)
from keyboards.pagination import create_pagination_keyboard
from api.api import create_api_url, preparing_response
from filters.callback_data_factory import PaginationCallbackData
from utils.for_history import making_history


router = Router()


@router.message(CommandStart())
async def process_start_command(message: Message):
    user_id = message.from_user.id
    username = message.from_user.username
    first_name = message.from_user.first_name
    last_name = message.from_user.last_name
    try:
        User.create(
            user_id=user_id,
            username=username,
            first_name=first_name,
            last_name=last_name,
        )
        await message.answer(text=LEXICON_RU['/start_new'])
    except IntegrityError:
        await message.answer(text=LEXICON_RU['/start_old'])
    finally:
        await message.answer(text=LEXICON_RU['/start_all'],
                             reply_markup=create_opportunities_keyboard())


@router.message(Command(commands='help'))
async def process_help_command(message: Message):
    user_id = message.from_user.id
    if User.get_or_none(User.user_id == user_id) is None:
        await message.answer(text=LEXICON_RU['register_error'])
        return
    await message.answer(text=LEXICON_RU['/help'],
                         reply_markup=create_opportunities_keyboard())


@router.message(Command(commands='history'))
async def process_help_command(message: Message):
    user_id = message.from_user.id
    if User.get_or_none(User.user_id == user_id) is None:
        await message.answer(text=LEXICON_RU['register_error'])
        return
    try:
        data_history = await making_history(user_id)
        if not data_history:
            await message.answer(text=LEXICON_RU['no_history'])
            return
        await message.answer(text=LEXICON_RU['/history'])
        user = User.get(User.user_id == message.from_user.id)
        user.page_counter = 1
        user.save()
        current_page = user.page_counter
        total_pages = len(data_history)
        await message.answer(text=data_history[current_page - 1],
                             reply_markup=create_pagination_keyboard('history',
                                                                     current_page, total_pages))

    except Exception as e:
        await message.answer("Произошла ошибка при получении истории запросов")
        print(f"Ошибка при получении истории: {str(e)}")


@router.callback_query(F.data == "bt_any_joke")
async def process_any_joke(callback: CallbackQuery, pid: str, api_key: str):
    async with httpx.AsyncClient() as client:
        response = await client.get(create_api_url(pid, api_key))

    text = preparing_response(response.text)

    joke_id = await save_history(callback, text)

    await callback.message.edit_reply_markup(reply_markup=None)

    await callback.message.answer(text=LEXICON_RU['take_joke'],
                                     reply_markup=None)
    await callback.message.answer(text=text, reply_markup=save_or_choose(joke_id))
    await callback.answer()


@router.callback_query(F.data == "bt_joke_category")
async def process_joke_category(callback: CallbackQuery):
    await callback.message.edit_reply_markup(reply_markup=None)
    await callback.message.answer(
        text=LEXICON_RU["choose"],
        reply_markup=create_categories_keyboard()
    )
    await callback.answer()


@router.callback_query(F.data == "bt_joke_country")
async def process_one_joke(callback: CallbackQuery):
    user = User.get(User.user_id == callback.from_user.id)
    user.page_counter = 1
    user.save()
    await callback.message.edit_reply_markup(reply_markup=None)
    await callback.message.answer(
        text=LEXICON_RU["choose"],
        reply_markup=create_countries_keyboard(user.page_counter)
    )
    await callback.answer()


@router.callback_query(PaginationCallbackData.filter())
async def process_forward_backward_press(callback: CallbackQuery, callback_data: PaginationCallbackData):
    prefix, action, content_type, current_page, total_pages = callback_data.pack().split(':')
    total_pages = int(total_pages)
    user_id = callback.from_user.id
    user = User.get(User.user_id == user_id)
    if action == 'forward':
        user.page_counter += 1
        user.save()

    elif action == "backward":
        user.page_counter -= 1
        user.save()

    if content_type == 'country':
        await callback.message.edit_reply_markup(
                reply_markup=create_countries_keyboard(user.page_counter),
        )
    elif content_type == 'history':
        data_history = await making_history(user_id)
        await callback.message.edit_text(
            text=data_history[user.page_counter - 1],
            reply_markup=create_pagination_keyboard(
                'history', user.page_counter, total_pages)
        )
    elif content_type == 'favorite':
        data_favorite = await making_history(user_id, True)
        await callback.message.edit_text(
            text=data_favorite[user.page_counter - 1],
            reply_markup=create_pagination_keyboard(
                'favorite', user.page_counter, total_pages)
        )
    await callback.answer()


@router.callback_query(F.data.startswith(('bt_joke_category', 'bt_joke_country')))
async def process_category(callback: CallbackQuery, api_key: str, pid: str):
    var, number = callback.data.split('.')
    if var == 'bt_joke_category':
        if number == '7':
            async with httpx.AsyncClient() as client:
                response = await client.get(create_api_url(pid, api_key))
        else:
            async with httpx.AsyncClient() as client:
                response = await client.get(create_api_url(pid, api_key, category=number))
    else:
        if number == '0':
            async with httpx.AsyncClient() as client:
                response = await client.get(create_api_url(pid, api_key))
        else:
            async with httpx.AsyncClient() as client:
                response = await client.get(create_api_url(pid, api_key, country=number))
    text = preparing_response(response.text)
    joke_id = await save_history(callback, text)
    await callback.message.edit_text(text=LEXICON_RU['take_joke'],
                             reply_markup=None)
    await callback.message.answer(text=text,
                                  reply_markup=save_or_choose(joke_id))
    await callback.answer()


@router.callback_query(F.data.startswith("save"))
async def save_as_favorite(callback: CallbackQuery):
    joke_id = callback.data.split('.')[1]
    save_res = await save_favorite(joke_id)
    await callback.message.edit_reply_markup(reply_markup=None)
    if save_res:
        await callback.message.answer(text=LEXICON_RU['good_fav_save'],
                                         reply_markup=create_opportunities_keyboard())
    else:
        await callback.message.answer(text=LEXICON_RU['error_save'],
                                         reply_markup=create_opportunities_keyboard())

    await callback.answer()


@router.callback_query(F.data == 'bt_see_favorite')
async def see_favorite(callback: CallbackQuery):
    user_id = callback.from_user.id
    await callback.message.edit_reply_markup(reply_markup=None)
    try:
        data_history = await making_history(user_id, True)
        if not data_history:
            await callback.message.answer(text=LEXICON_RU['no_favorite'],
                                          reply_markup=create_opportunities_keyboard())
            return
        await callback.message.answer(text=LEXICON_RU['favorite'])
        user = User.get(User.user_id == callback.from_user.id)
        user.page_counter = 1
        user.save()
        current_page = user.page_counter
        total_pages = len(data_history)
        await callback.message.answer(text=data_history[current_page - 1],
                             reply_markup=create_pagination_keyboard('favorite',
                                                                     current_page, total_pages))

    except Exception as e:
        await callback.message.answer("Произошла ошибка при получении истории запросов")
        print(f"Ошибка при получении истории: {str(e)}")

    await callback.answer()


@router.callback_query(F.data == 'return_back')
async def return_back(callback: CallbackQuery):

    await callback.message.edit_text(text=LEXICON_RU['/start_all'],
                               reply_markup=create_opportunities_keyboard())
    await callback.answer()


@router.message()
async def handle_any_content(message: Message):
    await message.answer(text=LEXICON_RU['another_message'])
    await message.answer(text=LEXICON_RU['/start_all'],
                         reply_markup=create_opportunities_keyboard())