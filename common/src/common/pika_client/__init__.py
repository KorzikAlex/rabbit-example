"""
Общий клиент RabbitMQ.
"""

from .get_pika_client import get_pika_client
from .pika_client import PikaClient

__all__ = [
    "PikaClient",
    "get_pika_client",
]

