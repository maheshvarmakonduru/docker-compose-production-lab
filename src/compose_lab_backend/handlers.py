import json
from http.server import BaseHTTPRequestHandler

import psycopg

from compose_lab_backend.database import check_database, get_employees


class Handler(BaseHTTPRequestHandler):
    def do_GET(self) -> None:

        # Database-aware health check
        if self.path == "/health":
            try:
                healthy = check_database()
            except psycopg.Error:
                healthy = False

            if healthy:
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.end_headers()
                self.wfile.write(
                    json.dumps({"status": "healthy", "database": "connected"}).encode()
                )
            else:
                self.send_response(503)
                self.send_header("Content-Type", "application/json")
                self.end_headers()
                self.wfile.write(
                    json.dumps(
                        {"status": "unhealthy", "database": "unavailable"}
                    ).encode()
                )

        # Employee API
        elif self.path == "/employees":
            try:
                employees = get_employees()

                result = [
                    {"id": row[0], "name": row[1], "role": row[2]} for row in employees
                ]

                response = json.dumps(result).encode()

                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.end_headers()
                self.wfile.write(response)

            except psycopg.Error:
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
