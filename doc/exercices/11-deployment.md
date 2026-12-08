# Exercice 11 : configurer le déploiement Kubernetes

## Objectif

Décrire comment Kubernetes doit lancer le conteneur.

## Consignes

Configurer le `Deployment` Helm avec :

- l'image construite par Docker ;
- le port conteneur `8080` ;
- la politique `imagePullPolicy: IfNotPresent` ;
- les variables `WEB_HOST=0.0.0.0` et `WEB_PORT=8080` ;
- une `livenessProbe` sur `/ping` ;
- une `readinessProbe` sur `/ping`.

Les paramètres de l'image doivent être configurables dans `values.yaml`.

## Critères de réussite

Le rendu Helm doit contenir les deux probes et les bonnes variables d'environnement :

```bash
helm template dev-stage-noah charts/dev-stage-noah
```

[Exercice précédent](10-chart-helm.md) · [Retour au parcours](README.md) · [Exercice suivant](12-cluster-kind.md)
