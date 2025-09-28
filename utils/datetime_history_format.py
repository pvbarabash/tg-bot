from datetime import datetime

def datetime_history_format(search_date: datetime) -> str:
    now = datetime.now()

    if search_date.date() == now.date():
        return search_date.strftime('%H:%M')

    return search_date.strftime('%d.%m.%Y')