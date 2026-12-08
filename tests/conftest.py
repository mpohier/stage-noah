"""Shared test fixtures."""

from flask.testing import FlaskClient
import pytest

from server.server import app


@pytest.fixture
def client() -> FlaskClient:
    """Return a client for the Flask application."""
    return app.test_client()
