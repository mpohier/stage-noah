# Exercice 4 : ajouter une route `GET /hello`

## Objectif

Découvrir le routage Flask et les paramètres de requête.

## Consignes

Dans le serveur Flask :

1. ajouter une route `GET /hello` ;
2. retourner `{"message":"Hello"}` par défaut ;
3. si le paramètre `name` est fourni, retourner `{"message":"Hello <name>"}`.

## Exemples

```bash
curl http://127.0.0.1:8080/hello
curl 'http://127.0.0.1:8080/hello?name=Noah'
```

Réponses attendues :

```json
{"message":"Hello"}
```

```json
{"message":"Hello Noah"}
```

## Critères de réussite

- la route retourne un code HTTP `200` ;
- la réponse est du JSON ;
- le comportement avec et sans paramètre `name` est testé.

[Exercice précédent](03-run-docker-make.md) · [Retour au parcours](README.md) · [Exercice suivant](05-tdd-hello.md)
