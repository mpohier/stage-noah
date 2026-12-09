"""Tests for the Flask HTTP server."""

from flask.testing import FlaskClient


def test_ping_returns_ok(client: FlaskClient) -> None:
    """The ping route returns a successful JSON response."""
    response = client.get("/ping")

    assert response.status_code == 200, "Ping should return HTTP 200"
    assert response.get_json() == {"status": "ok"}, "Ping should identify the server as healthy"


def test_status_returns_running(client: FlaskClient) -> None:
    """The status route identifies the running service."""
    response = client.get("/status")

    assert response.status_code == 200, "Status should return HTTP 200"
    assert response.get_json() == {"service": "dev-stage-noah", "status": "running"}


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
