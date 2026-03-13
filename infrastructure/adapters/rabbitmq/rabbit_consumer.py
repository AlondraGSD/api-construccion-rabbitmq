import pika
from datetime import datetime
from infrastructure.config import RABBITMQ_HOST, RABBITMQ_PORT


def callback(ch, method, properties, body):

    fecha = datetime.now()

    with open("infrastructure/adapters/rabbitmq/mensajes.txt", "a") as f:
        f.write(f"{body.decode()} - {fecha}\n")

    print("Mensaje recibido:", body.decode())


connection = pika.BlockingConnection(
    pika.ConnectionParameters(host=RABBITMQ_HOST, port=int(RABBITMQ_PORT))
)

channel = connection.channel()

channel.queue_declare(queue='usuarios')

channel.basic_consume(
    queue='usuarios',
    on_message_callback=callback,
    auto_ack=True
)

print("Esperando mensajes...")

channel.start_consuming()