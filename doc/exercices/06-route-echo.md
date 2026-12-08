# Exercice 6 : ajouter une route `POST /echo`

## Objectif

Découvrir les requêtes HTTP avec un corps JSON.

## Consignes

Ajouter une route `POST /echo` qui :

1. reçoit un objet JSON ;
2. retourne exactement cet objet ;
3. répond avec le code HTTP `200` ;
4. retourne une erreur JSON avec le code `400` si le corps n'est pas un JSON exploitable.

Exemple :

```bash
curl -X POST http://127.0.0.1:8080/echo \
  -H 'Content-Type: application/json' \
  -d '{"message":"test"}'
```

Réponse attendue :

```json
{"message":"test"}
```

Erreur attendue sans objet JSON :

```json
{"error":"invalid_json"}
```

## Critères de réussite

- un test couvre le cas valide ;
- un test couvre le cas invalide ;
- les tests passent avec `make test`.

[Exercice précédent](05-tdd-hello.md) · [Retour au parcours](README.md) · [Exercice suivant](07-configuration.md)
