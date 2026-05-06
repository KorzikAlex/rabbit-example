"""
Общий пакет с конфигурацией и RabbitMQ клиентом.
"""

from .config import Settings, get_settings
from .pika_client import PikaClient, get_pika_client

__all__ = [
    "Settings",
    "get_settings",
    "PikaClient",
    "get_pika_client",
]

