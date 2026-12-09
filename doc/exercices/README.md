# Parcours d'exercices `dev-stage-noah`

Ce parcours construit progressivement un petit service web Python avec Flask, le teste, le conteneurise puis le déploie dans un cluster Kubernetes Kind avec Helm.

## Objectifs

À la fin du parcours, le stagiaire devra être capable de :

- développer et tester un service HTTP en Python ;
- comprendre les routes, les codes HTTP et le format JSON ;
- construire et exécuter une image Docker ;
- automatiser les commandes répétitives avec Make ;
- déployer une application dans Kind avec Helm ;
- documenter son travail.

## Prérequis

- Python 3.11 ou supérieur ;
- Docker ;
- Make ;
- Kind, `kubectl` et Helm ;
- Git.

Le démarrage du projet est décrit dans le [README principal](../../README.md).

## Parcours

0. [Cloner le projet et créer une branche](00-cloner-et-branche.md)
1. [Compléter le Dockerfile](01-dockerfile.md)
2. [Ajouter une cible de build Docker](02-build-docker-make.md)
3. [Exécuter le conteneur avec Make](03-run-docker-make.md)
4. [Ajouter une route `GET /hello`](04-route-hello.md)
5. [Écrire les tests avant l'implémentation](05-tdd-hello.md)
6. [Ajouter une route `POST /echo`](06-route-echo.md)
7. [Centraliser la configuration](07-configuration.md)
8. [Ajouter une route `GET /info`](08-route-info.md)
9. [Renforcer l'image Docker](09-docker-securite.md)
10. [Générer un chart Helm minimal](10-chart-helm.md)
11. [Configurer le déploiement Kubernetes](11-deployment.md)
12. [Créer un cluster Kind](12-cluster-kind.md)
13. [Charger l'image dans Kind](13-image-kind.md)
14. [Installer le chart avec Helm](14-helm-install.md)
15. [Tester directement le Pod](15-test-kubernetes.md)
16. [Ajouter un Service Kubernetes](16-service-kubernetes.md)
17. [Installer un contrôleur Ingress](17-controleur-ingress.md)
18. [Ajouter un Ingress et tester le routage](18-ingress.md)
19. [Automatiser Kind et Helm avec Make](19-make-kubernetes.md)
20. [Rendre le chart configurable](20-values-helm.md)
21. [Compléter la documentation](21-documentation.md)
22. [Rebaser une branche de développement sur `main`](22-rebase-main.md)

## Exercices bonus

- Vérifier les réponses JSON cohérentes pour les erreurs `404`.
- Créer des tests Helm avec `helm-unittest`.
- Déplacer la configuration non sensible dans une `ConfigMap`.
- Ajouter un exemple de `Secret` avec une donnée fictive, sans secret réel dans Git.
- Mesurer et réduire la taille de l'image Docker.

## Résultat attendu

À la fin du parcours, une suite de commandes Make doit permettre de :

1. construire le service ;
2. exécuter ses tests ;
3. construire l'image Docker ;
4. démarrer Kind ;
5. charger l'image ;
6. installer le chart Helm ;
7. vérifier le déploiement ;
8. supprimer les ressources créées.
