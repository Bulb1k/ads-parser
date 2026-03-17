from pathlib import Path

from environs import Env
from pydantic_settings import BaseSettings, SettingsConfigDict


env = Env()
env.read_env(".env")

BASE_DIR = Path(__file__).resolve().parent.parent.parent


class Settings(BaseSettings):
    PROJECT_NAME: str = env.str("PROJECT_NAME")

    DATABASE_URL: str = env.str("DATABASE_URL")
    DB_ECHO: bool = env.bool("DB_ECHO", default=False)

    SERVER_ADDRESS: str = env.str("SERVER_ADDRESS")
    SERVER_PORT: int = env.int("SERVER_PORT")

    TEMPLATES_DIR: Path = BASE_DIR / "app" / "templates"

    DEBUG: bool = True

    API_KEY: str = env.str("API_KEY", "sk-your-default-api-key-2024")

    MAIL_USERNAME: str = env.str("MAIL_USERNAME", default="")
    MAIL_PASSWORD: str = env.str("MAIL_PASSWORD", default="")
    MAIL_FROM: str = env.str("MAIL_FROM", default="")
    MAIL_PORT: int = env.int("MAIL_PORT", default=587)
    MAIL_SERVER: str = env.str("MAIL_SERVER", default="smtp.gmail.com")
    MAIL_STARTTLS: bool = env.bool("MAIL_STARTTLS", default=True)
    MAIL_SSL_TLS: bool = env.bool("MAIL_SSL_TLS", default=False)
    NOTIFICATION_EMAIL: str | None = env.str("NOTIFICATION_EMAIL", default=None)

    TURBOSMS_API_KEY: str = env.str("TURBOSMS_API_KEY", default="")
    TURBOSMS_SENDER: str = env.str("TURBOSMS_SENDER", default="Msg")
    NOTIFICATION_PHONE: str | None = env.str("NOTIFICATION_PHONE", default=None)


    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


settings = Settings()
