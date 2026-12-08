# Exercice 14 : installer le chart avec Helm

## Objectif

Déployer le projet dans Kubernetes.

## Consignes

Installer le chart dans le cluster Kind :

```bash
helm install dev-stage-noah charts/dev-stage-noah
```

Attendre que le déploiement soit prêt :

```bash
kubectl rollout status deployment/dev-stage-noah
kubectl get pods
kubectl get services
```

## Critères de réussite

- le Pod est en état `Running` ;
- les probes sont réussies ;
- le Pod est `Ready` ;
- le `Service` existe.

[Exercice précédent](13-image-kind.md) · [Retour au parcours](README.md) · [Exercice suivant](15-test-kubernetes.md)
