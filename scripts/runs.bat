python -m apps.publisher.main


docker run -d -p 9092:9092 --name broker apache/kafka:latest
docker run -d -p 27017:27017 --name mongo mongo/latest


python -m apps.subsriber_interesting.manager

uvicorn apps.publisher.main:app --host 127.0.0.1 --port 8000 --reload
uvicorn apps.subsriber_non_nteresting.main:app --host 127.0.0.1 --port 8001 --reload
uvicorn apps.subsriber_interesting.main:app --host 127.0.0.1 --port 8002 --reload