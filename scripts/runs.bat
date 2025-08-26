@REM local run
uvicorn apps.publisher.main:app --host 127.0.0.1 --port 8000 --reload
uvicorn apps.subsriber_non_nteresting.main:app --host 127.0.0.1 --port 8001 --reload
uvicorn apps.subsriber_interesting.main:app --host 127.0.0.1 --port 8002 --reload


@REM project flow run ################

@REM network creation
docker network create 20news-net

@REM volume for mongo
docker volume create mongo_data

@REM run kafka
docker run -d --name kafka --hostname kafka --network 20news-net -e KAFKA_CFG_NODE_ID=1 -e KAFKA_CFG_PROCESS_ROLES=broker,controller -e KAFKA_CFG_CONTROLLER_QUORUM_VOTERS=1@kafka:9093 -e KAFKA_CFG_LISTENERS=PLAINTEXT://:9092,CONTROLLER://:9093 -e KAFKA_CFG_ADVERTISED_LISTENERS=PLAINTEXT://kafka:9092 -e KAFKA_CFG_CONTROLLER_LISTENER_NAMES=CONTROLLER -e KAFKA_CFG_AUTO_CREATE_TOPICS_ENABLE=true -p 9092:9092 bitnami/kafka:3.7

@REM run mongo
docker run -d --name mongo --hostname mongo --network 20news-net -p 27017:27017 -v mongo_data:/data/db mongo:latest

@REM building images
cd C:\Users\a0548\Studies_\part_two\projects\kafka-pub-sub\apps
docker build -t avigoldshtein/publisher publisher/
docker build -t avigoldshtein/subsriber_interesting subsriber_interesting/
docker build -t avigoldshtein/subsriber_non_nteresting subsriber_non_nteresting/

@REM run Publisher
docker run -d --name publisher-con --network 20news-net -e KAFKA_BOOTSTRAP=kafka:9092 -p 8000:8000 avigoldshtein/publisher:latest

@REM run Subscribers
docker run -d --name interesting_sub --network 20news-net -e KAFKA_BOOTSTRAP=kafka:9092 -e MONGO_URI=mongodb://mongo:27017 -e MONGO_DB=twenty_news -p 8002:8002 avigoldshtein/subsriber_interesting:latest
docker run -d --name non_interesting_sub --network 20news-net -e KAFKA_BOOTSTRAP=kafka:9092 -e MONGO_URI=mongodb://mongo:27017 -e MONGO_DB=twenty_news -p 8001:8001 avigoldshtein/subsriber_non_nteresting:latest




@REM building with docker compose
cd C:\Users\a0548\Studies_\part_two\projects\kafka-pub-sub
docker compose up --build