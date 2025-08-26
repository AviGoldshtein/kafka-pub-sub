from kafka import KafkaProducer
import json
import os


class Producer:
    def __init__(self):
        bootstrap_server = os.getenv("KAFKA_BOOTSTRAP")
        self.__producer = KafkaProducer(bootstrap_servers=[bootstrap_server],
                                         value_serializer=lambda x:
                                         json.dumps(x).encode('utf-8')
                                        )

    def publish_messages(self, topic, dataset):
        self.__producer.send(topic, dataset)
        self.__producer.flush()

