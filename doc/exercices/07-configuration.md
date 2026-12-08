# Exercice 7 : centraliser la configuration

## Objectif

Éviter d'écrire les informations de configuration directement dans les routes.

## Consignes

Créer un module de configuration qui expose au minimum :

- le nom du service ;
- la version du service ;
- l'hôte du serveur ;
- le port du serveur.

La configuration doit pouvoir être remplacée avec des variables d'environnement.

Utiliser ensuite cette configuration dans `/status` et au démarrage du serveur.

## Critères de réussite

```bash
SERVICE_NAME=mon-service SERVICE_VERSION=0.2.0 \
  WEB_PORT=9000 python -m server
```

La route `/status` doit exposer les valeurs configurées.

[Exercice précédent](06-route-echo.md) · [Retour au parcours](README.md) · [Exercice suivant](08-route-info.md)
