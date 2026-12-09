# Exercice 22 : rebaser une branche de développement sur `main`

## Objectif

Mettre sa branche de développement à jour avec les dernières modifications de `main` en conservant un historique lisible.

## Pourquoi utiliser `git rebase`

Un rebase rejoue les commits de la branche de développement au-dessus de la dernière version de `main`. Cela permet d'obtenir un historique linéaire sans ajouter de commit de fusion.

Avant un rebase, vérifier l'état du dépôt. Les modifications locales non validées doivent être commitées ou mises de côté.

## Consignes

1. Vérifier que la branche de développement est active.
2. Récupérer les dernières références du dépôt distant.
3. Mettre `main` à jour.
4. Revenir sur la branche de développement.
5. Rebaser la branche sur `main`.
6. Résoudre les éventuels conflits.
7. Relancer les tests après le rebase.
8. Publier la branche mise à jour.

Exemple pour une branche `feature/noah-exercices` :

```bash
git status
git fetch origin
git switch main
git pull --ff-only origin main
git switch feature/noah-exercices
git rebase main
```

## Résoudre un conflit

Si un conflit apparaît, Git interrompt le rebase. Inspecter les fichiers concernés :

```bash
git status
```

Modifier les fichiers pour conserver les bonnes parties du code, puis marquer chaque conflit comme résolu :

```bash
git add <fichier-resolu>
git rebase --continue
```

Si nécessaire, répéter l'opération jusqu'à la fin du rebase.

Pour annuler le rebase et retrouver l'état précédent :

```bash
git rebase --abort
```

## Valider après le rebase

Relancer les validations du projet :

```bash
make test
git status
```

Vérifier que les commits de la branche apparaissent bien après ceux de `main` :

```bash
git log --oneline --graph --decorate -10
```

## Publier une branche déjà publiée

Un rebase réécrit les identifiants des commits. Si la branche avait déjà été poussée, une mise à jour simple sera refusée. Utiliser alors :

```bash
git push --force-with-lease origin feature/noah-exercices
```

`--force-with-lease` est préférable à `--force` : il refuse la publication si la branche distante contient des changements que la copie locale ne connaît pas.

Ne jamais rebaser ni réécrire une branche partagée sans se coordonner avec les autres personnes qui l'utilisent.

## Critères de réussite

- la branche de développement reprend tous les commits récents de `main` ;
- aucun conflit n'est laissé dans l'arbre de travail ;
- les tests passent après le rebase ;
- l'historique de la branche est linéaire par rapport à `main` ;
- la branche distante a été mise à jour avec `--force-with-lease` si nécessaire ;
- l'arbre de travail est propre.

[Exercice précédent](21-documentation.md) · [Retour au parcours](README.md)
