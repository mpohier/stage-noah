# Exercice 3 : exécuter le conteneur avec Make

## Objectif

Simplifier le démarrage et l'arrêt du conteneur.

## Consignes

Ajouter les cibles suivantes au Makefile :

- `docker-run` : démarre le conteneur et publie le port `8080` ;
- `docker-stop` : arrête et supprime le conteneur.

Donner un nom fixe au conteneur, par exemple `dev-stage-noah`.

## Critères de réussite

```bash
make docker-run
curl http://127.0.0.1:8080/ping
make docker-stop
```

[Exercice précédent](02-build-docker-make.md) · [Retour au parcours](README.md) · [Exercice suivant](04-route-hello.md)
