# dev-stage-noah

Squelette minimal de serveur web Python 3.11+ avec Flask. Il utilise un modèle synchrone, sans framework `asyncio`, et expose les routes `GET /ping` et `GET /status`.

## Lancement local

Depuis la racine du dépôt :

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e .
python -m server
```

Le serveur écoute par défaut sur `http://127.0.0.1:8080`.

Pour vérifier les routes depuis un autre terminal :

```bash
curl http://127.0.0.1:8080/ping
curl http://127.0.0.1:8080/status
```

Réponses attendues :

```json
{"status": "ok"}
```

```json
{"service": "dev-stage-noah", "status": "running"}
```

## Configuration

L’adresse d’écoute et le port peuvent être configurés avec des variables d’environnement :

```bash
WEB_HOST=0.0.0.0 WEB_PORT=9000 python -m server
```

## Tests

Installez les dépendances de développement puis lancez les tests :

```bash
python -m pip install -e '.[dev]'
make test
```

## Docker

```bash
docker build -t dev-stage-noah .
docker run --rm -p 8080:8080 dev-stage-noah
```
