from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder
from lexicon.lexicon import LEXICON_RU
from keyboards.pagination import create_pagination_keyboard


def create_opportunities_keyboard() -> InlineKeyboardMarkup:
    kb_builder = InlineKeyboardBuilder()
    buttons = ["bt_joke_category", "bt_joke_country", "bt_any_joke", "bt_see_favorite"]

    for button in buttons:
        kb_builder.row(
            InlineKeyboardButton(
                text=LEXICON_RU[button],
                callback_data=button
            )
        )
    return kb_builder.as_markup()


def create_categories_keyboard() -> InlineKeyboardMarkup:
    kb_builder = InlineKeyboardBuilder()
    buttons = ["ethnic", "professional", "children", "black", "political", "gender", "all"]

    for i, button in enumerate(buttons):
        kb_builder.row(
            InlineKeyboardButton(
                text=LEXICON_RU[button],
                callback_data=f'bt_joke_category.{i+1}'
            )
        )
    return kb_builder.as_markup()


def create_countries_keyboard(page_number: int) -> InlineKeyboardMarkup:
    items_per_page = 5
    buttons = [(1, 'Россия'), (2, 'СССР'), (3, 'США'), (4, 'Украина'),
               (5, 'Франция'), (6, 'Болгария'), (7, 'Эстония'), (8, 'Израиль'),
               (9, 'Великобритания'), (10, 'Армения'), (11, 'Беларусь'),
               (12, 'ЧССР'), (13, 'Российская империя'), (14, 'ГДР'), (15, 'Польша'),
               (16, 'Германия'), (17, 'Италия'), (18, 'Финляндия'), (19, 'Швеция'),
               (20, 'Австро-Венгрия'), (21, 'Латвия'), (22, 'Венгрия'), (23, 'Дания'),
               (24, 'Египет'), (25, 'Австралия'), (26, 'Бразилия'), (27, 'Норвегия'),
               (28, 'Австрия'), (29, 'Ирландия'), (31, 'Испания'), (32, 'Греция'),
               (33, 'Швейцария'), (34, 'Бельгия'), (35, 'Нидерланды'), (36, 'Япония'),
               (37, 'Турция'), (38, 'Румыния'), (39, 'Португалия'), (40, 'Китай'),
               (41, 'Канада'), (43, 'Сербия'), (44, 'Хорватия'), (45, 'Босния и Герцеговина'),
               (46, 'Словения'), (47, 'Албания'), (48, 'Аргентина'), (50, 'Македония'),
               (51, 'Новая Зеландия'), (52, 'Россия+'), (53, 'Германия+'), (54, 'ФРГ'),
               (55, 'Германская империя'), (56, 'Третий рейх'), (57, 'Веймарская республика'),
               (58, 'СФРЮ'), (59, 'Югославия+'), (60, 'Австрия+'), (61, 'РСФСР'),
               (62, 'Российская республика'), (63, 'Эстония+'), (64, 'ЭССР'), (66, 'Польша+'),
               (67, 'Чехословакия+'), (68, 'Чехословакия'), (69, 'ПНР'), (70, 'Царство Польское'),
               (72, 'Индия'), (73, 'Куба'), (0, 'Оставить выбор любой страны')]
    start = page_number * items_per_page
    end = start + items_per_page

    main_kb = InlineKeyboardBuilder()

    for item in buttons[start:end]:
        main_kb.row(InlineKeyboardButton(text=item[1], callback_data=f'bt_joke_country.{item[0]}'))

    main_kb = main_kb.as_markup()

    total_pages = 13
    pagination_kb = create_pagination_keyboard('country', page_number, total_pages)

    combined_kb = InlineKeyboardMarkup(inline_keyboard=main_kb.inline_keyboard + pagination_kb.inline_keyboard)
    return combined_kb


def save_or_choose(joke_id: int) -> InlineKeyboardMarkup:
    choose_kb = create_opportunities_keyboard()
    save_kb = InlineKeyboardBuilder()
    save_kb.row(InlineKeyboardButton(text=LEXICON_RU['save'], callback_data=f'save.{joke_id}'))
    save_kb = save_kb.as_markup()
    combined_kb = InlineKeyboardMarkup(inline_keyboard=save_kb.inline_keyboard + choose_kb.inline_keyboard)
    return combined_kb




