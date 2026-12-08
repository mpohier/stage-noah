# Exercice 12 : créer un cluster Kind

## Objectif

Créer un cluster Kubernetes local.

## Consignes

Créer un cluster nommé `dev-stage-noah` avec Kind.

Le cluster doit être visible avec `kubectl`.

## Critères de réussite

```bash
kind create cluster --name dev-stage-noah
kubectl cluster-info
kubectl get nodes
```

Le nœud doit atteindre l'état `Ready`.

[Exercice précédent](11-deployment.md) · [Retour au parcours](README.md) · [Exercice suivant](13-image-kind.md)
