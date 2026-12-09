# Exercice 15 : tester directement le Pod

## Objectif

Accéder directement au conteneur déployé sans passer par un `Service` ni un `Ingress`.

## Consignes

Créer un port-forward vers le `Deployment` :

```bash
kubectl port-forward deployment/dev-stage-noah 18080:8080
```

Dans un autre terminal, tester les routes :

```bash
curl http://127.0.0.1:18080/ping
curl http://127.0.0.1:18080/status
```

Arrêter ensuite le port-forward avec `Ctrl+C`.

## Critères de réussite

Les deux routes renvoient le code HTTP `200` et le JSON attendu. Cette étape valide uniquement la chaîne `machine locale -> port-forward -> Pod`.

[Exercice précédent](14-helm-install.md) · [Retour au parcours](README.md) · [Exercice suivant](16-service-kubernetes.md)
