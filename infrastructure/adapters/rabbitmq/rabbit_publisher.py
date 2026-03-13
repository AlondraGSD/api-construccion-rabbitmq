import pika
from infrastructure.config import RABBITMQ_HOST, RABBITMQ_PORT


def enviar_mensaje(mensaje):

    connection = pika.BlockingConnection(
        pika.ConnectionParameters(host=RABBITMQ_HOST, port=int(RABBITMQ_PORT))
    )

    channel = connection.channel()

    channel.queue_declare(queue='usuarios')

    channel.basic_publish(
        exchange='',
        routing_key='usuarios',
        body=mensaje
    )

    connection.close()