from kafka import KafkaProducer
import json


class Producer:
    def __init__(self):
        self.__producer = KafkaProducer(bootstrap_servers=['localhost:9092'],
                                         value_serializer=lambda x:
                                         json.dumps(x).encode('utf-8')
                                        )

    def publish_message(self, topic, dataset):
        self.__producer.send(topic, dataset)
        self.__producer.flush()

