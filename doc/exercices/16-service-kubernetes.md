# Exercice 16 : ajouter un Service Kubernetes

## Objectif

Exposer les Pods du serveur derrière une adresse réseau stable dans le cluster.

## Consignes

Ajouter un template `templates/service.yaml` au chart Helm.

Le `Service` doit :

- être de type `ClusterIP` ;
- exposer le port HTTP configuré dans `values.yaml` ;
- transférer le trafic vers le port nommé du conteneur ;
- sélectionner uniquement les Pods du `Deployment` grâce aux mêmes labels.

Prévoir dans `values.yaml` au minimum :

```yaml
service:
  type: ClusterIP
  port: 80
```

Le port du conteneur reste `8080`. Mettre à jour la release :

```bash
helm upgrade --install dev-stage-noah charts/dev-stage-noah
```

Vérifier le Service et ses endpoints :

```bash
kubectl get service dev-stage-noah
kubectl get endpoints dev-stage-noah
```

Tester ensuite cette couche avec un port-forward vers le Service :

```bash
kubectl port-forward service/dev-stage-noah 18081:80
```

Dans un autre terminal :

```bash
curl http://127.0.0.1:18081/ping
curl http://127.0.0.1:18081/status
```

## Critères de réussite

- le Service possède une adresse `ClusterIP` ;
- les endpoints correspondent au Pod de l'application ;
- les routes répondent par HTTP `200` via le port-forward du Service ;
- la chaîne testée est `machine locale -> port-forward -> Service -> Pod`.

[Exercice précédent](15-test-kubernetes.md) · [Retour au parcours](README.md) · [Exercice suivant](17-controleur-ingress.md)
