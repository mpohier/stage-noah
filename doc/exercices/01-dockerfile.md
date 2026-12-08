# Exercice 1 : compléter le Dockerfile

## Objectif

Conteneuriser le serveur Flask.

## Consignes

Compléter le fichier [Dockerfile](../../Dockerfile) pour :

1. définir un répertoire de travail dans l'image ;
2. copier les fichiers nécessaires au projet ;
3. installer le package Python et ses dépendances ;
4. exposer le port HTTP du service ;
5. définir la commande de démarrage du serveur.

## Critères de réussite

```bash
docker build -t dev-stage-noah:latest .
docker run --rm -p 8080:8080 dev-stage-noah:latest
curl http://127.0.0.1:8080/ping
```

La dernière commande doit retourner un code HTTP `200` et la réponse JSON suivante :

```json
{"status":"ok"}
```

[Exercice précédent](00-cloner-et-branche.md) · [Retour au parcours](README.md) · [Exercice suivant](02-build-docker-make.md)
