import json
from urllib.request import urlopen

import pytest

BASE_URL = "http://127.0.0.1:18080"


@pytest.mark.integration
def test_health_endpoint_with_real_database() -> None:
    with urlopen(f"{BASE_URL}/health", timeout=5) as response:
        assert response.status == 200

        result = json.loads(response.read().decode())

    assert result["status"] == "healthy"
    assert result["database"] == "connected"


@pytest.mark.integration
def test_employees_endpoint_returns_database_records() -> None:
    with urlopen(f"{BASE_URL}/employees", timeout=5) as response:
        assert response.status == 200

        employees = json.loads(response.read().decode())

    assert len(employees) == 2

    assert employees[0] == {
        "id": 1,
        "name": "Integration Test User",
        "role": "DevOps Engineer",
    }

    assert employees[1] == {
        "id": 2,
        "name": "Integration Test Admin",
        "role": "Platform Engineer",
    }
