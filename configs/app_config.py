from pydantic import BaseSettings


class Settings(BaseSettings):
    DATABASE_URL: str = "postgresql+psycopg2://urlshort:urlshort@localhost:5432/urlshort"
    REDIS_URL: str = "redis://localhost:6379"
    BASE_HOST: str = "http://localhost:8000"


settings = Settings()