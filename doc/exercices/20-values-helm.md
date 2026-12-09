# Exercice 20 : rendre le chart configurable

## Objectif

Adapter les ressources Kubernetes sans modifier directement les templates.

## Consignes

Ajouter dans `values.yaml` des options pour configurer :

- le nombre de réplicas ;
- le dépôt, le tag et la politique de chargement de l'image ;
- le type et le port du Service ;
- `WEB_HOST` et `WEB_PORT` ;
- les ressources CPU et mémoire ;
- l'activation des probes ;
- l'activation, la classe, l'hôte et le chemin de l'Ingress.

## Critères de réussite

```bash
helm upgrade --install dev-stage-noah charts/dev-stage-noah \
  --set replicaCount=2 \
  --set image.tag=test \
  --set ingress.enabled=true \
  --set ingress.host=dev-stage-noah.local
```

Le déploiement doit contenir deux Pods après la mise à jour, à condition que les images requises soient disponibles dans Kind. L'Ingress rendu doit utiliser les valeurs fournies.

[Exercice précédent](19-make-kubernetes.md) · [Retour au parcours](README.md) · [Exercice suivant](21-documentation.md)
