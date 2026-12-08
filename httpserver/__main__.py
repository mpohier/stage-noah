"""Application entry point."""

import os

from httpserver.server import run_server


def main() -> None:
    """Start the development HTTP server."""
    host = os.environ.get("WEB_HOST", "127.0.0.1")
    port = int(os.environ.get("WEB_PORT", "8080"))
    run_server(host, port)


if __name__ == "__main__":
    main()
