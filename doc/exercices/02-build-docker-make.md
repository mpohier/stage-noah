# Exercice 2 : ajouter une cible de build Docker

## Objectif

Éviter de recopier manuellement la commande de build Docker.

## Consignes

Modifier le [Makefile](../../Makefile) et ajouter :

- une variable `IMAGE_NAME` avec la valeur par défaut `dev-stage-noah:latest` ;
- une cible `docker-build` qui construit l'image.

La cible doit être déclarée dans `.PHONY`.

## Critères de réussite

```bash
make docker-build
```

Il doit également être possible de choisir un autre nom :

```bash
make docker-build IMAGE_NAME=dev-stage-noah:test
```

[Exercice précédent](01-dockerfile.md) · [Retour au parcours](README.md) · [Exercice suivant](03-run-docker-make.md)
