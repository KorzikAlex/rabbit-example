#!/usr/bin/env python
"""
Главный файл приложения FastAPI, который определяет маршруты и запускает сервер.
"""

from fastapi import Depends, FastAPI
# import uvicorn

from .pika_client import PikaClient, get_pika_client
from .logger import logger
from .schemas import MessageIn

app = FastAPI()
"""
Это объект приложения FastAPI,
который будет использоваться
для определения маршрутов и обработки запросов.
"""


@app.post(path="/send")
def post_message(
    payload: MessageIn,
    client: PikaClient = Depends(get_pika_client),
) -> None:
    """
    Функция для отправки сообщения в очередь RabbitMQ.
    :param client: Экземпляр PikaClient, который будет использоваться для отправки сообщения.
    :param payload: Сообщение, которое нужно отправить.
    """
    client.publish(message=payload.message, routing_key=payload.routing_key)
    logger.info(f"Message sent: {payload.message} to {payload.routing_key}")


# def main() -> None:
#     """
#     Функция для запуска приложения FastAPI с помощью uvicorn.
#     """
#     uvicorn.run(app=app, host="0.0.0.0", port=8000)
#
#
# if __name__ == "__main__":
#     main()
