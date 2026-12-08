# Exercice 15 : tester le service dans Kubernetes

## Objectif

Accéder à un `Service` Kubernetes depuis la machine locale.

## Consignes

Créer un port-forward vers le service :

```bash
kubectl port-forward service/dev-stage-noah 8080:8080
```

Dans un autre terminal, tester les routes :

```bash
curl http://127.0.0.1:8080/ping
curl http://127.0.0.1:8080/status
```

## Critères de réussite

Les deux routes renvoient le code HTTP `200` et le JSON attendu.

[Exercice précédent](14-helm-install.md) · [Retour au parcours](README.md) · [Exercice suivant](16-make-kubernetes.md)
