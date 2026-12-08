# Exercice 17 : rendre le chart configurable

## Objectif

Adapter les ressources Kubernetes sans modifier directement les templates.

## Consignes

Ajouter dans `values.yaml` des options pour configurer :

- le nombre de réplicas ;
- le dépôt, le tag et la politique de chargement de l'image ;
- le port du service ;
- `WEB_HOST` et `WEB_PORT` ;
- les ressources CPU et mémoire ;
- l'activation des probes.

## Critères de réussite

```bash
helm upgrade --install dev-stage-noah charts/dev-stage-noah \
  --set replicaCount=2 \
  --set image.tag=test
```

Le déploiement doit contenir deux Pods après la mise à jour, à condition que les images requises soient disponibles dans Kind.

[Exercice précédent](16-make-kubernetes.md) · [Retour au parcours](README.md) · [Exercice suivant](18-documentation.md)
