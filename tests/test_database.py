
from unittest.mock import MagicMock, patch

import pytest

from compose_lab_backend.database import check_database, get_employees


def create_mock_cursor(mock_connect: MagicMock) -> MagicMock:
    connection = MagicMock()
    cursor = MagicMock()

    mock_connect.return_value.__enter__.return_value = connection
    connection.cursor.return_value.__enter__.return_value = cursor

    return cursor


@patch("compose_lab_backend.database.psycopg.connect")
def test_get_employees_returns_employee_records(
    mock_connect: MagicMock,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("POSTGRES_DB", "test_db")
    monkeypatch.setenv("POSTGRES_USER", "test_user")
    monkeypatch.setenv("POSTGRES_PASSWORD", "test_password")

    cursor = create_mock_cursor(mock_connect)

    expected_employees = [
        (1, "Mahesh", "DevOps Engineer"),
        (2, "Alex", "Software Engineer"),
    ]
    cursor.fetchall.return_value = expected_employees

    result = get_employees()

    assert result == expected_employees
    cursor.execute.assert_called_once_with(
        "SELECT id, name, role FROM employees ORDER BY id"
    )


@pytest.mark.parametrize(
    ("database_response", "expected_result"),
    [
        ((1,), True),
        ((0,), False),
        (None, False),
    ],
)
@patch("compose_lab_backend.database.psycopg.connect")
def test_check_database(
    mock_connect: MagicMock,
    database_response: tuple[int] | None,
    expected_result: bool,
) -> None:
    cursor = create_mock_cursor(mock_connect)
    cursor.fetchone.return_value = database_response

    result = check_database()

    assert result is expected_result
    cursor.execute.assert_called_once_with("SELECT 1")
