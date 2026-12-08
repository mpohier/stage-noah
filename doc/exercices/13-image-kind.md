# Exercice 13 : charger l'image dans Kind

## Objectif

Comprendre que Kind ne partage pas automatiquement les images Docker locales.

## Consignes

Construire l'image puis la charger dans le cluster :

```bash
make docker-build
kind load docker-image dev-stage-noah:latest --name dev-stage-noah
```

## Critères de réussite

L'image doit être disponible dans le cluster et son déploiement ne doit pas échouer avec une erreur `ImagePullBackOff`.

[Exercice précédent](12-cluster-kind.md) · [Retour au parcours](README.md) · [Exercice suivant](14-helm-install.md)
