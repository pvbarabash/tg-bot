from database.models import db

class BotDatabase:
    def __init__(self):
        self.db = db

    def __enter__(self):
        self.db.connect()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.db.close()