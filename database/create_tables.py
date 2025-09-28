from database.models import BaseModel
from database.connection import BotDatabase
from database.models import db

def create_models():
    with BotDatabase():
        db.create_tables(BaseModel.__subclasses__())