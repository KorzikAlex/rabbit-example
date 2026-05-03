from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """
    Класс настроек, который может быть расширен
    для хранения различных конфигурационных параметров приложения.
    """
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")
