from pika.adapters.blocking_connection import BlockingChannel
from pika.spec import Basic, BasicProperties

from common.config import get_settings
from common.pika_client import PikaClient

from .logger import logger


def handle_message(
    ch: BlockingChannel,
    method: Basic.Deliver,
    properties: BasicProperties,
    body: bytes,
) -> None:
    """
    Обработка сообщения из очереди.
    """
    message = body.decode("utf-8")
    logger.info("[worker] received: %s", message)
    ch.basic_ack(delivery_tag=method.delivery_tag)


def main() -> None:
    """
    Точка входа worker для прослушивания очереди.
    """
    settings = get_settings()
    client = PikaClient(settings)
    queue = settings.worker_queue
    logger.info("[worker] listening queue: %s", queue)
    try:
        client.consume(queue=queue, callback=handle_message)
    except KeyboardInterrupt:
        logger.info("Stopping listen...")
    finally:
        client.close()


if __name__ == "__main__":
    main()
