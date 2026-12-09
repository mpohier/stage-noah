"""Flask HTTP server implementation."""

from flask import Flask, jsonify, request

app = Flask(__name__)


@app.get("/ping")
def ping() -> tuple[object, int]:
    """Return the service health status."""
    return jsonify(status="ok"), 200


@app.get("/status")
def status() -> tuple[object, int]:
    """Return the current service status."""
    return jsonify(status="running", service="dev-stage-noah"), 200


@app.get("/hello")
def hello() -> tuple[object, int]:
    """Return a greeting message, optionally personalized with name."""
    name = request.args.get("name")
    if name:
        return jsonify(message=f"Hello {name}"), 200
    return jsonify(message="Hello"), 200


@app.post("/echo")
def echo() -> tuple[object, int]:
    """Echo a JSON object body or return a 400 error if invalid."""
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify(error="invalid_json"), 400
    return jsonify(data), 200


@app.errorhandler(404)
def route_not_found(_error: Exception) -> tuple[object, int]:
    """Return a JSON response for unknown routes."""
    return jsonify(error="not_found"), 404


def run_server(host: str, port: int) -> None:
    """Run the Flask development server.

    Args:
        host: Interface on which the server listens.
        port: TCP port on which the server listens.
    """
    app.run(host=host, port=port, threaded=True)
