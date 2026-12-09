CLUSTER_NAME ?= dev-stage-noah
IMAGE_NAME ?= dev-stage-noah:latest
RELEASE_NAME ?= dev-stage-noah
CHART_DIR ?= charts/dev-stage-noah
KIND_CONFIG ?= kind/kind-config.yaml
INGRESS_MANIFEST ?= https://raw.githubusercontent.com/kubernetes/ingress-nginx/main/deploy/static/provider/kind/deploy.yaml

.PHONY: run test docker-build docker-run docker-stop \
	kind-create kind-delete kind-load ingress-controller-install \
	helm-lint helm-install helm-upgrade helm-uninstall

run:
	python -m server

test:
	python -m pytest

docker-build:
	docker build -t $(IMAGE_NAME) .

docker-run:
	docker run -d --rm --name $(RELEASE_NAME) -p 8080:8080 $(IMAGE_NAME)

docker-stop:
	docker stop $(RELEASE_NAME)

kind-create:
	kind create cluster --name $(CLUSTER_NAME) --config $(KIND_CONFIG)

kind-delete:
	kind delete cluster --name $(CLUSTER_NAME)

kind-load:
	kind load docker-image $(IMAGE_NAME) --name $(CLUSTER_NAME)

ingress-controller-install:
	kubectl apply -f $(INGRESS_MANIFEST)
	kubectl wait --namespace ingress-nginx \
		--for=condition=ready pod \
		--selector=app.kubernetes.io/component=controller \
		--timeout=180s

helm-lint:
	helm lint $(CHART_DIR)

helm-install:
	helm install $(RELEASE_NAME) $(CHART_DIR)

helm-upgrade:
	helm upgrade --install $(RELEASE_NAME) $(CHART_DIR)

helm-uninstall:
	helm uninstall $(RELEASE_NAME)
