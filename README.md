# rabbit-example
Этот репозиторий содержит пример приложения, использующего RabbitMQ для обмена сообщениями между компонентами. В нем представлены инструкции по запуску приложения как с помощью Docker Compose, так и локально.

## Содержание

- [rabbit-example](#rabbit-example)
  - [Содержание](#содержание)
  - [Предварительные требования](#предварительные-требования)
    - [Общие](#общие)
    - [Для локального запуска](#для-локального-запуска)
    - [Действия](#действия)
  - [Запуск в Docker Compose](#запуск-в-docker-compose)
  - [Локальный запуск](#локальный-запуск)

## Предварительные требования

### Общие

- [Docker](https://www.docker.com/)
- [Docker Compose](https://docs.docker.com/compose/)
- [Git](https://git-scm.com/)

### Для локального запуска

- [Python 3.12.10](https://www.python.org/downloads/release/python-31210/)
- [RabbitMQ](https://www.rabbitmq.com/download.html)
- [Пакетный менеджер uv](https://docs.astral.sh/uv/getting-started/installation/)

### Действия

Склонировать репозиторий
```shell
git clone https://github.com/KorzikAlex/rabbit-example.git
```

Скопировать `.env.example` в `.env` и при необходимости отредактировать переменные окружения.

```shell
cp .env.example .env
```

## Запуск в Docker Compose

```shell
docker compose up --build
```

После запуска доступны следующие сервисы:
- **RabbitMQ Management UI:** http://127.0.0.1:15672
- **RabbitMQ Server:** amqp://127.0.0.1:5672
- **Nginx:** http://127.0.0.1:8080
- **FastAPI:** http://127.0.0.1:8000

## Локальный запуск

- Установить зависимости

```shell
uv sync --all-packages
```

- Запустить RabbitMQ, согласно документации для вашей операционной системы.

- Запустить FastAPI приложение

```shell
fastapi dev
```
