"""
Модуль для получения настроек приложения.
"""

from functools import lru_cache

from backend.config.settings import Settings


@lru_cache()
def get_settings() -> Settings:
    """
    Функция для получения настроек приложения.

    Использует декоратор lru_cache для кэширования результата,
    чтобы избежать повторного создания объекта настроек при каждом вызове.

    :return: Объект настроек приложения.
    """
    return Settings()
