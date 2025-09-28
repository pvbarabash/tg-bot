from peewee import Model, IntegerField, CharField, ForeignKeyField, DateTimeField, TextField, BooleanField
from peewee import SqliteDatabase
from config.config import DB_PATH


db = SqliteDatabase(DB_PATH)

class BaseModel(Model):
    class Meta:
        database = db


class User(BaseModel):
    user_id = IntegerField(primary_key=True)
    username = CharField()
    first_name = CharField()
    last_name = CharField(null=True)
    page_counter = IntegerField(null=True)


class SearchHistory(BaseModel):
    user = ForeignKeyField(User, backref='searches')
    query = CharField()
    search_date = DateTimeField()
    response = TextField()
    is_favorite = BooleanField()