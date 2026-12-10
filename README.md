# stage-noah

Application web Python/Flask conteneurisée avec Docker et déployée sur Kubernetes (Kind + Helm + Ingress NGINX), pilotée par un Makefile.

## Prérequis
- Linux (Ubuntu recommandé)
- Python 3.11+, pip et venv
- make, docker, kind, helm et kubectl

## Installation Python
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -e ".[dev]" || pip install -e . pytest

## Lancement local
make run

## Tests
make test

## Commandes Docker
make docker-build
make docker-run
make docker-stop

## Ports exposés par Kind
Dans kind/kind-config.yaml, le nœud control-plane (ingress-ready=true) expose :
- Port hôte 80 -> Port conteneur 80 (TCP)
- Port hôte 443 -> Port conteneur 443 (TCP)

## Déploiement Kind, contrôleur Ingress et Helm
sudo make kind-create
mkdir -p ~/.kube
sudo kind get kubeconfig --name dev-stage-noah > ~/.kube/config
chmod 600 ~/.kube/config

sudo make docker-build
sudo make kind-load
make ingress-controller-install
make helm-lint
make helm-install
kubectl rollout status deployment/dev-stage-noah

Mise à jour avec options (--set) :
helm upgrade --install dev-stage-noah charts/dev-stage-noah \
  --set replicaCount=2 \
  --set image.tag=latest \
  --set ingress.enabled=true \
  --set ingress.host=dev-stage-noah.local

## Tests directs du Pod, du Service et de l'Ingress (/ping)
POD_NAME=$(kubectl get pods -l app.kubernetes.io/instance=dev-stage-noah -o jsonpath='{.items[0].metadata.name}')
kubectl exec "$POD_NAME" -- python -c "import urllib.request; print(urllib.request.urlopen('http://127.0.0.1:8081/ping').read().decode())"

kubectl run curl-test --rm -i --restart=Never --image=curlimages/curl -- http://dev-stage-noah:8081/ping

curl -H "Host: dev-stage-noah.local" http://127.0.0.1/ping

## Routes disponibles et réponses
- GET /ping : vérifie la disponibilité de l'application (200).
- GET /status : retourne l'état du service (200).
- GET /hello : retourne un message de bienvenue (200).
- POST /echo : renvoie le contenu transmis dans la requête (200).
- GET /info : retourne les informations de configuration/environnement (200).

## Nettoyage
make helm-uninstall
sudo make kind-delete
