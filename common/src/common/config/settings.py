"""
Модуль для управления настройками приложения.
"""

from pathlib import Path

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

ENV_FILE = Path(__file__).resolve().parents[4] / ".env"
"""
Путь к файлу .env,
который будет использоваться
для загрузки переменных окружения (локально).
"""


class Settings(BaseSettings):
    """
    Класс настроек, общий для backend и worker.
    """

    model_config = SettingsConfigDict(
        env_file=ENV_FILE,
        env_file_encoding="utf-8",
        case_sensitive=False,
    )
    """
    Конфигурация для загрузки переменных окружения из файла .env.
    """

    rabbitmq_host: str = Field(default="127.0.0.1", validation_alias="RABBITMQ_HOST")
    """
    Адрес хоста RabbitMQ, который будет использоваться для подключения.
    """

    rabbitmq_port: int = Field(default=5672, validation_alias="RABBITMQ_PORT")
    """
    Порт RabbitMQ, который будет использоваться для подключения.
    """

    rabbitmq_username: str = Field(validation_alias="RABBITMQ_DEFAULT_USER")
    """
    Имя пользователя для подключения к RabbitMQ.
    """

    rabbitmq_password: str = Field(validation_alias="RABBITMQ_DEFAULT_PASS")
    """
    Пароль для подключения к RabbitMQ.
    """

    log_level: str = Field(default="INFO", validation_alias="LOG_LEVEL")
    """
    Уровень логирования для приложения.
    """

    log_file: str = Field(default="app.log", validation_alias="LOG_FILE")
    """
    Имя файла для логирования приложения.
    """

    worker_queue: str = Field(default="string", validation_alias="WORKER_QUEUE")
    """
    Имя очереди, которую слушает worker.
    """


