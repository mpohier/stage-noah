# Exercice 18 : ajouter un Ingress et tester le routage

## Objectif

Exposer le Service Flask à l'extérieur du cluster en passant par le contrôleur `ingress-nginx`.

## Consignes

Ajouter un template `templates/ingress.yaml` au chart Helm. La ressource doit :

- être désactivable avec une option dans `values.yaml` ;
- utiliser l'IngressClass `nginx` ;
- accepter un hôte configurable ;
- router toutes les requêtes `/` vers le Service de l'application ;
- utiliser le port HTTP déclaré par le Service.

Exemple de configuration à prévoir :

```yaml
ingress:
  enabled: true
  className: nginx
  host: dev-stage-noah.local
  path: /
  pathType: Prefix
```

Mettre à jour la release :

```bash
helm upgrade --install dev-stage-noah charts/dev-stage-noah
kubectl get ingress
kubectl describe ingress dev-stage-noah
```

Vérifier d'abord la chaîne vers le Pod :

```bash
kubectl port-forward deployment/dev-stage-noah 18080:8080
curl http://127.0.0.1:18080/ping
```

Puis tester le Service :

```bash
kubectl port-forward service/dev-stage-noah 18081:80
curl http://127.0.0.1:18081/ping
```

Enfin, tester la chaîne complète via l'Ingress avec le nom d'hôte attendu :

```bash
curl --resolve dev-stage-noah.local:8080:127.0.0.1 \
  http://dev-stage-noah.local:8080/ping
curl --resolve dev-stage-noah.local:8080:127.0.0.1 \
  http://dev-stage-noah.local:8080/status
```

## Critères de réussite

- l'Ingress référence la classe `nginx` ;
- le backend de l'Ingress référence le Service de l'application ;
- l'appel direct au Pod répond avec `200` ;
- l'appel via le Service répond avec `200` ;
- l'appel via le port local `8080`, le contrôleur et l'Ingress répond avec `200` ;
- la chaîne complète est comprise : `machine locale -> port Kind 8080 -> NodePort 30080 -> ingress-nginx -> Ingress -> Service -> Pod`.

[Exercice précédent](17-controleur-ingress.md) · [Retour au parcours](README.md) · [Exercice suivant](19-make-kubernetes.md)
