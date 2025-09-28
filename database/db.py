from datetime import datetime
from database.models import SearchHistory
from aiogram.types import CallbackQuery


async def save_history(callback: CallbackQuery, response_text: str) -> int:
    try:
        user_id = callback.from_user.id
        query = callback.data
        if '.' in query:
            var, number = query.split('.')
            search_id = SearchHistory.create(
                user_id=user_id,
                query=var,
                search_date=datetime.now(),
                response=response_text,
                is_favorite=False
            ).id
        else:
            search_id = SearchHistory.create(
                user_id=user_id,
                query=query,
                search_date=datetime.now(),
                response=response_text,
                is_favorite=False
            ).id
        return search_id

    except Exception as e:
        print(f"Ошибка при сохранении истории: {str(e)}")


async def save_favorite(joke_id: int) -> bool:
    try:
        joke = SearchHistory.get_by_id(joke_id)
        joke.is_favorite = True
        joke.save()
        return True
    except Exception as e:
        print(f"Ошибка при сохранении любимого анекдота: {str(e)}")
        return False
