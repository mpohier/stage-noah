"""Tests for the Flask HTTP server."""

import socket
import sys

from flask.testing import FlaskClient
import pytest

from server.config import Config


def test_ping_returns_ok(client: FlaskClient) -> None:
    """The ping route returns a successful JSON response."""
    response = client.get("/ping")

    assert response.status_code == 200, "Ping should return HTTP 200"
    assert response.get_json() == {"status": "ok"}, "Ping should identify the server as healthy"


def test_status_returns_running(client: FlaskClient) -> None:
    """The status route identifies the running service and its version."""
    response = client.get("/status")

    assert response.status_code == 200, "Status should return HTTP 200"
    assert response.get_json() == {
        "service": "dev-stage-noah",
        "status": "running",
        "version": "0.1.0",
    }


def test_status_uses_environment_variables(
    client: FlaskClient, monkeypatch: pytest.MonkeyPatch
) -> None:
    """The status route reflects configured environment variables."""
    monkeypatch.setenv("SERVICE_NAME", "mon-service")
    monkeypatch.setenv("SERVICE_VERSION", "0.2.0")

    response = client.get("/status")

    assert response.status_code == 200
    assert response.get_json() == {
        "service": "mon-service",
        "status": "running",
        "version": "0.2.0",
    }


def test_info_returns_runtime_metadata(client: FlaskClient) -> None:
    """The info route returns service metadata, Python version, and host."""
    response = client.get("/info")
    expected_python = f"{sys.version_info.major}.{sys.version_info.minor}"

    assert response.status_code == 200
    payload = response.get_json()
    assert payload["service"] == "dev-stage-noah"
    assert payload["version"] == "0.1.0"
    assert payload["python"] == expected_python
    assert payload["host"] == socket.gethostname()


def test_info_uses_environment_variables(
    client: FlaskClient, monkeypatch: pytest.MonkeyPatch
) -> None:
    """The info route reflects custom service name and version from env."""
    monkeypatch.setenv("SERVICE_NAME", "mon-service")
    monkeypatch.setenv("SERVICE_VERSION", "0.2.0")

    response = client.get("/info")

    assert response.status_code == 200
    payload = response.get_json()
    assert payload["service"] == "mon-service"
    assert payload["version"] == "0.2.0"


def test_config_from_env_overrides(monkeypatch: pytest.MonkeyPatch) -> None:
    """Config.from_env reads host and port overrides from the environment."""
    monkeypatch.setenv("WEB_HOST", "0.0.0.0")
    monkeypatch.setenv("WEB_PORT", "9000")

    cfg = Config.from_env()

    assert cfg.web_host == "0.0.0.0"
    assert cfg.web_port == 9000


def test_hello_default(client: FlaskClient) -> None:
    """The hello route returns a default greeting without a name parameter."""
    response = client.get("/hello")

    assert response.status_code == 200, "Hello without name should return HTTP 200"
    assert response.content_type == "application/json"
    assert response.get_json() == {"message": "Hello"}


def test_hello_with_name(client: FlaskClient) -> None:
    """The hello route personalizes the greeting when name is provided."""
    response = client.get("/hello?name=Noah")

    assert response.status_code == 200, "Hello with name should return HTTP 200"
    assert response.content_type == "application/json"
    assert response.get_json() == {"message": "Hello Noah"}


def test_echo_valid_json(client: FlaskClient) -> None:
    """The echo route returns the exact JSON object with HTTP 200."""
    payload = {"message": "test"}
    response = client.post("/echo", json=payload)

    assert response.status_code == 200
    assert response.get_json() == payload


def test_echo_invalid_json(client: FlaskClient) -> None:
    """The echo route returns HTTP 400 and invalid_json when body is not a JSON object."""
    response = client.post(
        "/echo",
        data="not-json",
        content_type="application/json",
    )

    assert response.status_code == 400
    assert response.get_json() == {"error": "invalid_json"}


def test_unknown_route_returns_not_found(client: FlaskClient) -> None:
    """Unknown routes return a JSON not-found response."""
    response = client.get("/unknown")

    assert response.status_code == 404, "Unknown routes should return HTTP 404"
    assert response.get_json() == {"error": "not_found"}
