from dataclasses import dataclass
from environs import Env

@dataclass
class DatabaseConfig:
    name: str

@dataclass
class TgBot:
    token: str
    admin_ids: list[int]

@dataclass
class Config:
    bot: TgBot
    db: DatabaseConfig
    api_key: str
    pid: str


def load_config(path: str | None = None) -> Config:

    env: Env = Env()
    env.read_env(path)

    return Config(
        bot=TgBot(
            token=env('BOT_TOKEN'),
            admin_ids=list(map(int, env.list('ADMIN_IDS')))
        ),
        db=DatabaseConfig(
        name=env('DB_NAME')
        ),
        api_key = env('API_KEY'),
        pid = env('PID')
    )

DB_PATH = "database.db"
