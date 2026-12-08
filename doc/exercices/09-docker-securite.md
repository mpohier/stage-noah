# Exercice 9 : renforcer l'image Docker

## Objectif

Découvrir deux bonnes pratiques de sécurité des conteneurs.

## Consignes

Modifier le Dockerfile pour :

1. créer et utiliser un utilisateur non-root ;
2. ajouter un `HEALTHCHECK` utilisant la route `/ping`.

Le mécanisme utilisé par le `HEALTHCHECK` doit exister dans l'image finale.

## Critères de réussite

```bash
docker build -t dev-stage-noah:secure .
docker run --rm -d --name dev-stage-noah dev-stage-noah:secure
docker inspect --format '{{.State.Health.Status}}' dev-stage-noah
docker rm -f dev-stage-noah
```

L'état de santé doit devenir `healthy`.

[Exercice précédent](08-route-info.md) · [Retour au parcours](README.md) · [Exercice suivant](10-chart-helm.md)
