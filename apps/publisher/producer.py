from kafka import KafkaProducer
import json
import os


class Producer:
    def __init__(self):
        """initialize with a KafkaProducer object"""
        bootstrap_server = os.getenv("KAFKA_BOOTSTRAP")
        self.__producer = KafkaProducer(bootstrap_servers=[bootstrap_server],
                                         value_serializer=lambda x:
                                         json.dumps(x).encode('utf-8')
                                        )

    def publish_messages(self, topic, dataset) -> None:
        """
        publish an event to a specific topic on the liked kafka server
        :param topic: the specified topic
        :param dataset: the event to upload
        """
        self.__producer.send(topic, dataset)
        self.__producer.flush()

