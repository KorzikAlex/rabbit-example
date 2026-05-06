# rabbit-example
Этот репозиторий содержит пример приложения, использующего RabbitMQ для обмена сообщениями между компонентами. В нем представлены инструкции по запуску приложения как с помощью Docker Compose, так и локально.

## Содержание

- [rabbit-example](#rabbit-example)
  - [Содержание](#содержание)
  - [Предварительные требования](#предварительные-требования)
    - [Общие](#общие)
    - [Для локального запуска](#для-локального-запуска)
    - [Предварительные Действия](#предварительные-действия)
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

### Предварительные Действия

Склонировать репозиторий
```shell
git clone https://github.com/KorzikAlex/rabbit-example.git
```

Скопировать `.env.example` в `.env` и при необходимости отредактировать переменные окружения.

```shell
cp .env.example .env
```

## Запуск в Docker Compose

В .env файле RABBITMQ_HOST должен быть установлен на `rabbitmq`,
так как это имя сервиса, определенное в `docker-compose.yaml`.

```shell
docker compose up --build
```

Чтобы изменить очередь, которую слушает worker, задайте переменную окружения
`WORKER_QUEUE` в `.env`.

После запуска доступны следующие сервисы:

GUI Management:
- **RabbitMQ Management UI:** http://127.0.0.1:15672
- **FastAPI Docs:** http://127.0.0.1:8000/docs

Services:
- **FastAPI:** http://127.0.0.1:8000
- **RabbitMQ:** amqp://127.0.0.1:5672

## Локальный запуск

- Установить зависимости

```shell
uv sync --all-packages
```

- В .env файле RABBITMQ_HOST должен быть установлен на `localhost` или `127.0.0.1`.

- Для смены очереди worker задайте `WORKER_QUEUE` в `.env`.

- Запустить RabbitMQ, согласно документации для вашей операционной системы ИЛИ поднимите docker контейнер с RabbitMQ:

```shell
docker compose up rabbitmq
```

- Активируйте виртуальное окружение (.venv) и запустите FastAPI сервер:

```shell
uv run --package backend fastapi dev
```

- Запустите worker из корня:

```shell
uv run --package worker worker
```
