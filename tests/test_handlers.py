import json
import threading
from http.server import HTTPServer
from unittest.mock import patch
from urllib.error import HTTPError
from urllib.request import urlopen

import pytest

from compose_lab_backend.handlers import Handler


@pytest.fixture
def server():
    httpd = HTTPServer(("127.0.0.1", 0), Handler)
    thread = threading.Thread(target=httpd.serve_forever)
    thread.start()

    yield f"http://127.0.0.1:{httpd.server_port}"

    httpd.shutdown()
    thread.join()
    httpd.server_close()


def test_health_healthy(server):
    with (
        patch("compose_lab_backend.handlers.check_database", return_value=True),
        urlopen(f"{server}/health") as response,
    ):
        assert response.status == 200
        assert json.loads(response.read()) == {
            "status": "healthy",
            "database": "connected",
        }


def test_health_unhealthy(server):
    with patch("compose_lab_backend.handlers.check_database", return_value=False):
        with pytest.raises(HTTPError) as error:
            urlopen(f"{server}/health")

        with error.value:
            assert error.value.code == 503


def test_employees(server):
    employees = [(1, "Mahesh", "DevOps Engineer")]

    with (
        patch("compose_lab_backend.handlers.get_employees", return_value=employees),
        urlopen(f"{server}/employees") as response,
    ):
        assert response.status == 200
        assert json.loads(response.read()) == [
            {"id": 1, "name": "Mahesh", "role": "DevOps Engineer"}
        ]


def test_unknown_endpoint(server):
    with urlopen(f"{server}/unknown") as response:
        assert response.status == 200
        assert response.read() == b"Python backend is running!"


def test_health_database_error(server):
    import psycopg

    with patch(
        "compose_lab_backend.handlers.check_database",
        side_effect=psycopg.OperationalError("Database unavailable"),
    ):
        with pytest.raises(HTTPError) as error:
            urlopen(f"{server}/health")

        with error.value:
            assert error.value.code == 503


def test_employees_database_error(server):
    import psycopg

    with patch(
        "compose_lab_backend.handlers.get_employees",
        side_effect=psycopg.OperationalError("Database unavailable"),
    ):
        with pytest.raises(HTTPError) as error:
            urlopen(f"{server}/employees")

        with error.value:
            assert error.value.code == 500
