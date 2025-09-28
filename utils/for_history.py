from database.models import SearchHistory
from utils.datetime_history_format import datetime_history_format
from lexicon.lexicon import LEXICON_RU
from typing import List

async def making_history(user_id: int, is_loved: bool=False) -> List[str]|None:
    if not is_loved:
        history = SearchHistory.filter(user_id=user_id).order_by(-SearchHistory.search_date).limit(10)
        result = [(f'{LEXICON_RU[entry.query]} — {datetime_history_format(entry.search_date)}'
                   f'\n{entry.response}') for entry in reversed(history)]
    else:
        history = SearchHistory.filter(user_id=user_id, is_favorite=True)
        result = [f'\n{entry.response}' for entry in reversed(history)]

    if not history:
        return None
    return result
