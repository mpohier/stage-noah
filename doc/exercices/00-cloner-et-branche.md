# Exercice 0 : cloner le projet et créer une branche

## Objectif

Préparer son environnement de travail Git sans modifier directement la branche principale, puis vérifier que le projet cloné fonctionne avant de commencer les modifications.

## Consignes

1. Cloner le dépôt fourni par le formateur.
2. Entrer dans le répertoire du projet.
3. Vérifier la branche courante.
4. Créer une branche de développement à partir de la branche principale.
5. Publier la nouvelle branche sur le dépôt distant.
6. Vérifier que la branche distante est correctement suivie par la branche locale.
7. Installer les dépendances de développement.
8. Exécuter les tests du projet.
9. Démarrer le serveur puis appeler les routes décrites dans le README.

Nom conseillé pour la branche :

```text
feature/<prenom>-exercices
```

Exemple :

```bash
git clone <url-du-depot>
cd dev-stage-noah
git branch --show-current
git switch -c feature/noah-exercices
git branch --show-current
git push --set-upstream origin feature/noah-exercices
```

Avant de créer la branche, mettre la copie locale à jour si nécessaire :

```bash
git pull
```

Préparer ensuite l'environnement Python et lancer les tests :

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e '.[dev]'
make test
```

Dans un premier terminal, démarrer le serveur :

```bash
make run
```

Dans un second terminal, vérifier les routes existantes :

```bash
curl http://127.0.0.1:8080/ping
curl http://127.0.0.1:8080/status
```

Arrêter ensuite le serveur avec `Ctrl+C`.

## Critères de réussite

```bash
git status
git branch -vv
```

- le dépôt est cloné et ouvre correctement le projet ;
- la branche active est différente de `main` ;
- le nom de la branche suit la convention convenue ;
- la branche apparaît sur le dépôt distant ;
- la branche locale suit la branche distante avec `[origin/feature/<prenom>-exercices]` ;
- les tests existants passent ;
- `/ping` et `/status` répondent avec le code HTTP `200` ;
- l'arbre de travail reste propre après ces vérifications.

[Retour au parcours](README.md) · [Exercice suivant](01-dockerfile.md)
