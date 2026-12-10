from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):

    APP_NAME: str = "SummarAI"
    APP_ENV: str = "development"
    DEBUG: bool = False

    GROQ_API_KEY: str
    GROQ_MODEL: str
    MAX_OUTPUT_TOKENS: int = 1000

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore"
    )


settings = Settings()