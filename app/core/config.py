
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    APP_NAME: str
    APP_VERSION: str

    GROQ_API_KEY: str
    GROQ_MODEL: str
    GROQ_TIMEOUT: float
    GROQ_MAX_RETRIES: int

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()
