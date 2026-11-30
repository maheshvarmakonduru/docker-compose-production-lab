
import os
import signal
import threading
import json
import psycopg

from http.server import BaseHTTPRequestHandler, HTTPServer

DB_CONFIG = {
    "host": "db",
    "port": 5432,
    "dbname": os.getenv("POSTGRES_DB"),
    "user": os.getenv("POSTGRES_USER"),
    "password": os.getenv("POSTGRES_PASSWORD"),
}


def get_employees():
    with psycopg.connect(**DB_CONFIG, connect_timeout=3) as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT id, name, role FROM employees ORDER BY id")
            return cur.fetchall()


def check_database():
    with psycopg.connect(**DB_CONFIG, connect_timeout=3) as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT 1")
            return cur.fetchone()[0] == 1


class Handler(BaseHTTPRequestHandler):

    def do_GET(self):

        # Database-aware health check
        if self.path == "/health":
            try:
                if check_database():
                    self.send_response(200)
                    self.send_header("Content-Type", "application/json")
                    self.end_headers()
                    self.wfile.write(
                        json.dumps({
                            "status": "healthy",
                            "database": "connected"
                        }).encode()
                    )
                else:
                    raise Exception("Database health check failed")

            except Exception:
                self.send_response(503)
                self.send_header("Content-Type", "application/json")
                self.end_headers()
                self.wfile.write(
                    json.dumps({
                        "status": "unhealthy",
                        "database": "unavailable"
                    }).encode()
                )

        # Employee API
        elif self.path == "/employees":
            try:
                employees = get_employees()

                result = [
                    {"id": row[0], "name": row[1], "role": row[2]}
                    for row in employees
                ]

                response = json.dumps(result).encode()

                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.end_headers()
                self.wfile.write(response)

            except Exception:
                self.send_response(500)
                self.send_header("Content-Type", "text/plain")
                self.end_headers()
                self.wfile.write(b"Database query failed")

        # Default endpoint
        else:
            self.send_response(200)
            self.send_header("Content-Type", "text/plain")
            self.end_headers()
            self.wfile.write(b"Python backend is running!")


server = HTTPServer(("0.0.0.0", 8080), Handler)


def graceful_shutdown(signum, frame):
    print("SIGTERM received. Shutting down gracefully...", flush=True)
    threading.Thread(target=server.shutdown).start()


signal.signal(signal.SIGTERM, graceful_shutdown)

print("Application listening on port 8080", flush=True)

try:
    server.serve_forever()
finally:
    server.server_close()
    print("HTTP server closed cleanly.", flush=True)
