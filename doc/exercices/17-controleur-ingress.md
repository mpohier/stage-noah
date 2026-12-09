# Exercice 17 : installer un contrôleur Ingress

## Objectif

Installer le composant qui transforme les ressources `Ingress` en règles de routage HTTP.

## Consignes

Ajouter le dépôt Helm du contrôleur `ingress-nginx`, puis l'actualiser :

```bash
helm repo add ingress-nginx https://kubernetes.github.io/ingress-nginx
helm repo update
```

Installer le contrôleur dans le namespace `ingress-nginx` :

```bash
helm upgrade --install ingress-nginx ingress-nginx/ingress-nginx \
  --namespace ingress-nginx \
  --create-namespace \
  --set controller.service.type=NodePort \
  --set controller.service.nodePorts.http=30080 \
  --set controller.service.nodePorts.https=30443
```

Le port HTTP `30080` correspond au `containerPort` exposé vers le port local `8080` dans la configuration Kind de l'exercice 12.

Attendre que le contrôleur soit prêt :

```bash
kubectl wait --namespace ingress-nginx \
  --for=condition=ready pod \
  --selector=app.kubernetes.io/component=controller \
  --timeout=120s
```

Vérifier ensuite le Service du contrôleur :

```bash
kubectl get pods -n ingress-nginx
kubectl get service -n ingress-nginx
```

À ce stade, aucune règle Ingress applicative n'existe encore. Une requête vers le contrôleur doit donc atteindre sa réponse par défaut :

```bash
curl -i http://127.0.0.1:8080/ping
```

## Critères de réussite

- le contrôleur `ingress-nginx` est en état `Running` et `Ready` ;
- le Service du contrôleur utilise le NodePort `30080` ;
- le port local `8080` atteint le contrôleur ;
- la réponse observée est la réponse par défaut du contrôleur, généralement un code `404` puisqu'aucun Ingress ne pointe encore vers l'application.

[Exercice précédent](16-service-kubernetes.md) · [Retour au parcours](README.md) · [Exercice suivant](18-ingress.md)
