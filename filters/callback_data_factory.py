from aiogram.filters.callback_data import CallbackData

class PaginationCallbackData(CallbackData, prefix="pagination"):
    action: str
    content_type: str
    current_page: int
    total_pages: int