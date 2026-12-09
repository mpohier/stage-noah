IMAGE_NAME ?= dev-stage-noah:latest
CONTAINER_NAME ?= dev-stage-noah

.PHONY: run test docker-build docker-run docker-stop

run:
	python -m server

test:
	python -m pytest

docker-build:
	docker build -t $(IMAGE_NAME) .

docker-run:
	docker run -d --rm --name $(CONTAINER_NAME) -p 8080:8080 $(IMAGE_NAME)

docker-stop:
	docker stop $(CONTAINER_NAME)
