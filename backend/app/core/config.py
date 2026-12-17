from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Configurações da aplicação, lidas de variáveis de ambiente ou do .env."""

    model_config = SettingsConfigDict(
        env_file=".env", env_file_encoding="utf-8", extra="ignore"
    )

    app_name: str = "FiadoFacil"
    app_env: str = "development"
    debug: bool = False

    database_url: str = (
        "postgresql+psycopg://usuario:senha@localhost:5432/fiado_facil"
    )

    jwt_secret_key: str = Field(default="troque-por-uma-chave-secreta-com-32-caracteres-ou-mais")
    jwt_algorithm: str = "HS256"
    access_token_expire_minutes: int = 30

    # Origens permitidas pelo CORS, separadas por vírgula.
    cors_origins: str = "http://localhost:5173,http://127.0.0.1:5173"

    @property
    def cors_origins_list(self) -> list[str]:
        return [o.strip() for o in self.cors_origins.split(",") if o.strip()]


@lru_cache
def get_settings() -> Settings:
    return Settings()
