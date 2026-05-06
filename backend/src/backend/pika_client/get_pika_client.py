"""
Модуль для получения PikaClient для взаимодействия с RabbitMQ.
"""

from functools import lru_cache

from backend.config import get_settings
from .pika_client import PikaClient


@lru_cache()
def get_pika_client() -> PikaClient:
    """
    Функция для получения экземпляра PikaClient.
    :return: Экземпляр PikaClient, который будет использоваться для взаимодействия с RabbitMQ.
    """
    return PikaClient(get_settings())
