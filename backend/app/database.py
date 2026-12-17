from pydantic_settings import BaseSettings, SettingsConfigDict
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Session


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")
    database_url: str
    jwt_secret_key: str
    access_token_expire_minutes: int = 480
    frontend_url: str = "http://localhost:5173"


settings = Settings()
engine = create_engine(settings.database_url)


class Base(DeclarativeBase):
    pass


def get_db():
    with Session(engine) as db:
        yield db
