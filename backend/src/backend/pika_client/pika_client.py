"""
Клиент для взаимодействия с RabbitMQ с помощью библиотеки Pika.
"""

from time import sleep
from typing import Callable

from pika import (
    ConnectionParameters,
    PlainCredentials,
    BlockingConnection,
)
from pika.adapters.blocking_connection import BlockingChannel
from pika.spec import Basic, BasicProperties

from backend.config import Settings
from backend.logger import logger


def _declare_queue(
    channel: BlockingChannel, queue_name: str, durable: bool = True
) -> None:
    """
    Функция для объявления очереди в RabbitMQ.
    :param channel: Канал, который будет использоваться для объявления очереди.
    :param queue_name: Имя очереди, которую нужно объявить.
    :param durable: Флаг, указывающий, должна ли очередь быть устойчивой (durable).
    Если True, очередь будет сохраняться при перезапуске RabbitMQ.
    :return: None
    """
    channel.queue_declare(
        queue=queue_name, durable=durable, arguments={"x-queue-type": "quorum"}
    )


def _callback(
    ch: BlockingChannel,
    method: Basic.Deliver,
    properties: BasicProperties,
    body: bytes,
) -> None:
    """
    Функция обратного вызова для обработки полученных сообщений из RabbitMQ.
    :param ch: Канал, который будет использоваться для обработки сообщения.
    :param method: Метод доставки, который содержит информацию о доставке сообщения, такую как delivery_tag.
    :param properties: Свойства сообщения, которые могут содержать дополнительные метаданные о сообщении.
    :param body: Тело сообщения в виде байтов, которое было получено из RabbitMQ.
    Обычно это будет строка, закодированная в байты.
    :return: None
    """
    res = body.decode(encoding="utf-8")
    print(f" [x] Received {res}")
    sleep(body.count(b"."))
    print(" [x] Done")
    ch.basic_ack(delivery_tag=method.delivery_tag)


class PikaClient:
    """
    Класс для взаимодействия с RabbitMQ с помощью библиотеки Pika.
    """

    def __init__(self, settings: Settings) -> None:
        """
        Инициализация PikaClient с настройками для подключения к RabbitMQ.
        :param settings:
        """
        self._settings = settings
        self._logger = logger

    def _connection_parameters(self) -> ConnectionParameters:
        """
        Функция для создания параметров подключения к RabbitMQ.
        :return: Параметры подключения, которые будут использоваться для создания соединения с RabbitMQ.
        """
        credentials = PlainCredentials(
            username=self._settings.rabbitmq_username,
            password=self._settings.rabbitmq_password,
        )

        connection_params = ConnectionParameters(
            host=self._settings.rabbitmq_host,
            port=self._settings.rabbitmq_port,
            credentials=credentials,
        )

        return connection_params

    def publish(
        self,
        message: str,
        routing_key: str,
        properties: BasicProperties = BasicProperties(),
    ) -> None:
        """
        Функция для публикации сообщения в RabbitMQ.
        :param properties: Свойства сообщения, которые могут содержать дополнительные метаданные о сообщении.
        :param message: Строка, которая будет отправлена в очередь RabbitMQ.
        :param routing_key: Строка, которая указывает, в какую очередь RabbitMQ будет отправлено сообщение.
        :return: None
        """
        connection = BlockingConnection(self._connection_parameters())
        channel = connection.channel()
        _declare_queue(channel=channel, queue_name=routing_key)
        try:
            channel.basic_publish(
                exchange="",
                routing_key=routing_key,
                body=message.encode("utf-8"),
                properties=properties,
            )
            self._logger.info(f"Message published: {message} to {routing_key}")
        except Exception as e:
            self._logger.error(f"Failed to publish message: {e}")
        finally:
            if connection.is_open:
                connection.close()

    def consume(self, queue: str, callback: Callable = _callback) -> None:
        """
        Функция для потребления сообщений из RabbitMQ.
        :param queue: Строка, которая указывает, из какой очереди RabbitMQ будут потребляться сообщения.
        :param callback: Функция обратного вызова, которая будет вызываться при получении сообщения из RabbitMQ.
        Эта функция должна принимать четыре аргумента: канал, метод доставки, свойства сообщения и тело сообщения.
        :return: None
        """
        connection = BlockingConnection(self._connection_parameters())
        channel = connection.channel()
        _declare_queue(channel=channel, queue_name=queue)

        channel.basic_consume(
            queue=queue,
            on_message_callback=callback,
        )
        try:
            channel.start_consuming()
        finally:
            if connection.is_open:
                connection.close()
