import signal
from unittest.mock import patch

import pytest

from compose_lab_backend.handlers import Handler
from compose_lab_backend.main import main


def test_main_starts_server_and_registers_sigterm() -> None:
    with (
        patch("compose_lab_backend.main.HTTPServer") as mock_http_server,
        patch("compose_lab_backend.main.signal.signal") as mock_signal,
    ):
        server = mock_http_server.return_value

        main()

        mock_http_server.assert_called_once_with(
            ("0.0.0.0", 8080),
            Handler,
        )
        mock_signal.assert_called_once()
        assert mock_signal.call_args.args[0] == signal.SIGTERM
        server.serve_forever.assert_called_once()
        server.server_close.assert_called_once()


def test_sigterm_triggers_graceful_shutdown() -> None:
    with (
        patch("compose_lab_backend.main.HTTPServer") as mock_http_server,
        patch("compose_lab_backend.main.signal.signal") as mock_signal,
        patch("compose_lab_backend.main.threading.Thread") as mock_thread,
    ):
        server = mock_http_server.return_value

        main()

        shutdown_handler = mock_signal.call_args.args[1]
        shutdown_handler(signal.SIGTERM, None)

        mock_thread.assert_called_once_with(target=server.shutdown)
        mock_thread.return_value.start.assert_called_once()


def test_main_closes_server_when_serve_forever_fails() -> None:
    with patch("compose_lab_backend.main.HTTPServer") as mock_http_server:
        server = mock_http_server.return_value
        server.serve_forever.side_effect = RuntimeError("Server failure")

        with pytest.raises(RuntimeError, match="Server failure"):
            main()

        server.server_close.assert_called_once()
