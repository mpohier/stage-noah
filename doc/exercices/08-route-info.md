# Exercice 8 : ajouter une route `GET /info`

## Objectif

Utiliser des informations fournies par Python et l'environnement d'exécution.

## Consignes

Ajouter une route `GET /info` qui retourne :

- le nom du service ;
- la version du service ;
- la version de Python ;
- éventuellement l'hôte sur lequel tourne le processus.

Exemple de réponse :

```json
{
  "service": "dev-stage-noah",
  "version": "0.1.0",
  "python": "3.11"
}
```

## Critères de réussite

- les valeurs dynamiques sont calculées au lancement ;
- la route est testée ;
- le README documente la route.

[Exercice précédent](07-configuration.md) · [Retour au parcours](README.md) · [Exercice suivant](09-docker-securite.md)
