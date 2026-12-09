IMAGE_NAME ?= dev-stage-noah:latest

.PHONY: run test docker-build

run:
	python -m server

test:
	python -m pytest

docker-build:
	docker build -t $(IMAGE_NAME) .
