# Exercice 10 : générer un chart Helm minimal

## Objectif

Découvrir la structure d'un chart Helm.

## Consignes

Générer un chart :

```bash
helm create charts/dev-stage-noah
```

Puis simplifier le contenu pour conserver au minimum :

- `Chart.yaml` ;
- `values.yaml` ;
- `_helpers.tpl` ;
- un `Deployment`.

Le `Service` sera ajouté lors d'un exercice ultérieur. Supprimer les autres ressources qui ne sont pas utilisées.

## Critères de réussite

```bash
helm lint charts/dev-stage-noah
helm template dev-stage-noah charts/dev-stage-noah
```

Les deux commandes doivent réussir sans erreur.

[Exercice précédent](09-docker-securite.md) · [Retour au parcours](README.md) · [Exercice suivant](11-deployment.md)
