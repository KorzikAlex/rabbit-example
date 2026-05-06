"""
Этот модуль настраивает логирование для приложения.
Логи включают временную метку, имя логгера, уровень логирования и сообщение.
Уровень логирования и путь к файлу логов настраиваются через конфигурацию приложения.
"""

import logging

from common.config import get_settings

logging.basicConfig(
    level=get_settings().log_level,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    filename=get_settings().log_file,
    filemode="w",
)

logger = logging.getLogger(__name__)
"""
logger - это экземпляр логгера, который будет использоваться для записи логов в приложении.
"""
