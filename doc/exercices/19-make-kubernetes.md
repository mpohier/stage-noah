# Exercice 19 : automatiser Kind et Helm avec Make

## Objectif

Regrouper le cycle de déploiement dans des commandes simples.

## Consignes

Ajouter les cibles suivantes au Makefile :

- `kind-create` : utilise `kind/kind-config.yaml` ;
- `kind-delete` ;
- `kind-load` ;
- `ingress-controller-install` ;
- `helm-lint` ;
- `helm-install` ;
- `helm-upgrade` ;
- `helm-uninstall`.

Utiliser des variables pour le nom du cluster, de l'image, de la release et du chart plutôt que de répéter ces valeurs.

## Critères de réussite

Le projet doit pouvoir être déployé avec :

```bash
make kind-create
make docker-build
make kind-load
make ingress-controller-install
make helm-install
```

Puis nettoyé avec :

```bash
make helm-uninstall
make kind-delete
```

[Exercice précédent](18-ingress.md) · [Retour au parcours](README.md) · [Exercice suivant](20-values-helm.md)
