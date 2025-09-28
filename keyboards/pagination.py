from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder
from lexicon.lexicon import LEXICON_RU
from filters.callback_data_factory import PaginationCallbackData


def create_pagination_keyboard(content_type: str, current_page: int, total_pages: int) -> InlineKeyboardMarkup:

    kb_builder = InlineKeyboardBuilder()
    if 1 < current_page < total_pages:
        kb_builder.row(
            InlineKeyboardButton(
                text=LEXICON_RU['backward'],
                callback_data=PaginationCallbackData(action='backward',
                                                     content_type=content_type,
                                                     current_page=current_page,
                                                     total_pages=total_pages).pack()
            ),
            InlineKeyboardButton(
                text=f'{current_page}/{total_pages}',
                callback_data=f'{current_page}/{total_pages}'
            ),
            InlineKeyboardButton(
                text=LEXICON_RU['forward'],
                callback_data=PaginationCallbackData(action='forward',
                                                     content_type=content_type,
                                                     current_page=current_page,
                                                     total_pages=total_pages).pack()
            )
        )
    elif current_page == 1:
        kb_builder.row(InlineKeyboardButton(
                text=f'{current_page}/{total_pages}',
                callback_data=f'{current_page}/{total_pages}'
            ),
            InlineKeyboardButton(
                text=LEXICON_RU['forward'],
                callback_data=PaginationCallbackData(action='forward',
                                                     content_type=content_type,
                                                     current_page=current_page,
                                                     total_pages=total_pages).pack()
            )
        )
    elif current_page == total_pages:
        kb_builder.row(
            InlineKeyboardButton(
                text=LEXICON_RU['backward'],
                callback_data=PaginationCallbackData(action='backward',
                                                     content_type=content_type,
                                                     current_page=current_page,
                                                     total_pages=total_pages).pack()
            ),
            InlineKeyboardButton(
                text=f'{current_page}/{total_pages}',
                callback_data=f'{current_page}/{total_pages}'
            )
        )

    kb_builder.row(InlineKeyboardButton(
                text=f'Вернуться',
                callback_data='return_back'
            ))

    return kb_builder.as_markup()