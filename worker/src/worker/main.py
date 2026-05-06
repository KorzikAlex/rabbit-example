from pika.adapters.blocking_connection import BlockingChannel
from pika.spec import Basic, BasicProperties

from common.config import get_settings
from common.pika_client import PikaClient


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
    print(f"[worker] received: {message}")
    ch.basic_ack(delivery_tag=method.delivery_tag)


def main() -> None:
    """
    Точка входа worker для прослушивания очереди.
    """
    settings = get_settings()
    client = PikaClient(settings)
    # queue = input("Enter queue name: ")
    queue = "string"
    try:
        client.consume(queue=queue, callback=handle_message)
    except KeyboardInterrupt:
        print("Stopping listen...")
    finally:
        client.close()


if __name__ == "__main__":
    main()
