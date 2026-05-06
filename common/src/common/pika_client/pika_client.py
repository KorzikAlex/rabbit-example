"""
Клиент для взаимодействия с RabbitMQ с помощью библиотеки Pika.
"""

from logging import getLogger
from typing import Callable

from pika import BlockingConnection, ConnectionParameters, PlainCredentials
from pika.adapters.blocking_connection import BlockingChannel
from pika.spec import Basic, BasicProperties

from ..config import Settings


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


class PikaClient:
    """
    Класс для взаимодействия с RabbitMQ с помощью библиотеки Pika.
    """

    def __init__(self, settings: Settings):
        """
        Инициализация PikaClient с настройками для подключения к RabbitMQ.
        :param settings:
        """
        self._settings = settings
        self._logger = getLogger(self.__class__.__name__)

    def _connection_parameters(self) -> ConnectionParameters:
        """
        Функция для создания параметров подключения к RabbitMQ.
        :return: Параметры подключения, которые будут использоваться для создания соединения с RabbitMQ.
        """
        credentials = PlainCredentials(
            username=self._settings.rabbitmq_username,
            password=self._settings.rabbitmq_password,
        )

        return ConnectionParameters(
            host=self._settings.rabbitmq_host,
            port=self._settings.rabbitmq_port,
            credentials=credentials,
        )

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
            self._logger.info("Message sent: %s to %s", message, routing_key)
        except Exception as exc:
            self._logger.error("Error sending %s to %s: %s", message, routing_key, exc)
        finally:
            if connection.is_open:
                connection.close()

    def consume(self, queue: str, callback: Callable) -> None:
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
        except KeyboardInterrupt:
            self._logger.info("Stopping consuming from queue: %s", queue)
        finally:
            if connection.is_open:
                connection.close()


