from pydantic import BaseSettings

class Settings(BaseSettings):
    database_url: str
    redis_url: str = "redis://redis:6379/0"
    openai_api_key: str
    timezone: str = "Asia/Kolkata"

    class Config:
        env_file = ".env"

settings = Settings()
