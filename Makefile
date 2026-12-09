IMAGE_NAME ?= dev-stage-noah:latest
CONTAINER_NAME ?= dev-stage-noah
CHART_DIR ?= charts/dev-stage-noah

.PHONY: run test docker-build docker-run docker-stop kind-create kind-delete kind-load helm-lint helm-install helm-upgrade helm-uninstall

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

kind-create:
	kind create cluster --name $(CONTAINER_NAME)

kind-delete:
	kind delete cluster --name $(CONTAINER_NAME)

kind-load:
	kind load docker-image $(IMAGE_NAME) --name $(CONTAINER_NAME)

helm-lint:
	helm lint $(CHART_DIR)

helm-install:
	helm install $(CONTAINER_NAME) $(CHART_DIR)

helm-upgrade:
	helm upgrade --install $(CONTAINER_NAME) $(CHART_DIR)

helm-uninstall:
	helm uninstall $(CONTAINER_NAME)
