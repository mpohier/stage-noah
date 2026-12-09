# Exercice 21 : compléter la documentation

## Objectif

Permettre à une autre personne de démarrer le projet sans aide externe.

## Consignes

Compléter le README principal avec :

- les prérequis ;
- l'installation Python ;
- le lancement local ;
- les tests ;
- les commandes Docker ;
- le déploiement Kind/Helm ;
- l'installation du contrôleur Ingress ;
- les ports exposés par Kind ;
- les tests directs du Pod, du Service et de l'Ingress ;
- les commandes de nettoyage ;
- les routes disponibles et leurs réponses.

## Critères de réussite

Une personne qui ne connaît pas le projet doit pouvoir :

1. l'installer ;
2. lancer les tests ;
3. construire l'image ;
4. démarrer Kind ;
5. installer le contrôleur Ingress ;
6. installer le chart ;
7. appeler `/ping` successivement via le Pod, le Service et l'Ingress ;
8. supprimer les ressources créées.

[Exercice précédent](20-values-helm.md) · [Retour au parcours](README.md) · [Exercice suivant](22-rebase-main.md)
