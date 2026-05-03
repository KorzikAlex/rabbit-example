from fastapi import FastAPI

from functools import lru_cache

from .config.settings import Settings


@lru_cache()
def get_settings() -> Settings:
    """
    Функция для получения настроек приложения.
    Использует декоратор lru_cache для кэширования результата,
    чтобы избежать повторного создания объекта настроек при каждом вызове.
    :return: Объект настроек приложения.
    """
    return Settings()


app = FastAPI()
"""
Это объект приложения FastAPI,
который будет использоваться
для определения маршрутов и обработки запросов.
"""


@app.get("/")
async def hello_world() -> dict[str, str]:
    return {"message": "Hello, World!"}


if __name__ == "__main__":
    pass
