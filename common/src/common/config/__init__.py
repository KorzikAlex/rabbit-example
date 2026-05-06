"""
Общие настройки для сервисов.
"""

from .get_settings import get_settings
from .settings import Settings

__all__ = [
    "Settings",
    "get_settings",
]

