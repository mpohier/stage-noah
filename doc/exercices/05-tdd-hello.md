# Exercice 5 : écrire les tests avant l'implémentation

## Objectif

Découvrir l'approche TDD : test d'abord, implémentation ensuite.

## Consignes

Ajouter les tests nécessaires à la route `/hello` avant d'écrire la route.

Les tests doivent vérifier :

1. le code HTTP ;
2. le contenu JSON ;
3. l'appel sans paramètre ;
4. l'appel avec le paramètre `name`.

Observer que les tests échouent avant l'implémentation, puis implémenter seulement le code nécessaire pour les faire passer.

## Critères de réussite

```bash
make test
```

Tous les tests doivent réussir après l'implémentation.

[Exercice précédent](04-route-hello.md) · [Retour au parcours](README.md) · [Exercice suivant](06-route-echo.md)
