import signal
import threading
from http.server import HTTPServer
from signal import Signals
from types import FrameType

from compose_lab_backend.handlers import Handler


def main() -> None:
    server = HTTPServer(("0.0.0.0", 8080), Handler)

    def graceful_shutdown(signum: int, frame: FrameType | None) -> None:
        print(
            f"{Signals(signum).name} received. Shutting down gracefully...",
            flush=True,
        )
        threading.Thread(target=server.shutdown).start()

    signal.signal(signal.SIGTERM, graceful_shutdown)

    print("Application listening on port 8080", flush=True)

    try:
        server.serve_forever()
    finally:
        server.server_close()
        print("HTTP server closed cleanly.", flush=True)


if __name__ == "__main__":
    main()
