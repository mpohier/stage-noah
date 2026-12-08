# Exercice 16 : automatiser Kind et Helm avec Make

## Objectif

Regrouper le cycle de déploiement dans des commandes simples.

## Consignes

Ajouter les cibles suivantes au Makefile :

- `kind-create` ;
- `kind-delete` ;
- `kind-load` ;
- `helm-lint` ;
- `helm-install` ;
- `helm-upgrade` ;
- `helm-uninstall`.

Utiliser les variables existantes plutôt que de répéter le nom de l'image et du cluster.

## Critères de réussite

Le projet doit pouvoir être déployé avec :

```bash
make kind-create
make docker-build
make kind-load
make helm-install
```

Puis nettoyé avec :

```bash
make helm-uninstall
make kind-delete
```

[Exercice précédent](15-test-kubernetes.md) · [Retour au parcours](README.md) · [Exercice suivant](17-values-helm.md)
