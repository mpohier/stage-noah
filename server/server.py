"""Flask HTTP server implementation."""

import socket
import sys

from flask import Flask, jsonify, request

from server.config import Config

app = Flask(__name__)

PYTHON_VERSION = f"{sys.version_info.major}.{sys.version_info.minor}"
RUNTIME_HOST = socket.gethostname()


@app.get("/ping")
def ping() -> tuple[object, int]:
    """Return the service health status."""
    return jsonify(status="ok"), 200


@app.get("/status")
def status() -> tuple[object, int]:
    """Return the current service status using configured metadata."""
    current_config = Config.from_env()
    return (
        jsonify(
            status="running",
            service=current_config.service_name,
            version=current_config.service_version,
        ),
        200,
    )


@app.get("/info")
def info() -> tuple[object, int]:
    """Return runtime metadata for the service."""
    current_config = Config.from_env()
    return (
        jsonify(
            service=current_config.service_name,
            version=current_config.service_version,
            python=PYTHON_VERSION,
            host=RUNTIME_HOST,
        ),
        200,
    )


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


def run_server(host: str | None = None, port: int | None = None) -> None:
    """Run the Flask development server.

    Args:
        host: Optional interface override on which the server listens.
        port: Optional TCP port override on which the server listens.
    """
    current_config = Config.from_env()
    listen_host = host if host is not None else current_config.web_host
    listen_port = port if port is not None else current_config.web_port
    app.run(host=listen_host, port=listen_port, threaded=True)
