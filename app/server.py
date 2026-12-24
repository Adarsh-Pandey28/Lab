"""Minimal HTTP server for the Linux, Networking, Docker, and Cloud lab."""

from http.server import BaseHTTPRequestHandler, HTTPServer
import json
import os
import platform
import socket
from datetime import datetime, timezone


PORT = int(os.environ.get("PORT", "8080"))


class LabHandler(BaseHTTPRequestHandler):
    """Handles /, /health, and /info endpoints."""

    def _send_json(self, status_code: int, payload: dict) -> None:
        body = json.dumps(payload, indent=2).encode("utf-8")
        self.send_response(status_code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _send_html(self, status_code: int, html: str) -> None:
        body = html.encode("utf-8")
        self.send_response(status_code)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self) -> None:
        if self.path == "/health":
            self._send_json(200, {"status": "ok"})
            return

        info = {
            "service": "lab-web-app",
            "hostname": socket.gethostname(),
            "platform": platform.platform(),
            "architecture": platform.machine(),
            "python_version": platform.python_version(),
            "port": PORT,
            "client_ip": self.client_address[0],
            "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        }

        if self.path == "/info":
            self._send_json(200, info)
            return

        if self.path == "/":
            html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <title>Lab Web App</title>
  <style>
    body {{ font-family: system-ui, sans-serif; max-width: 680px; margin: 3rem auto; padding: 0 1rem; line-height: 1.6; }}
    code, pre {{ background: #f4f4f5; padding: 0.2rem 0.4rem; border-radius: 4px; }}
    pre {{ padding: 1rem; overflow-x: auto; }}
  </style>
</head>
<body>
  <h1>Lab Web App</h1>
  <p>Running inside <code>{info["hostname"]}</code> ({info["architecture"]}).</p>
  <ul>
    <li><a href="/info">/info</a> &mdash; JSON runtime &amp; network details</li>
    <li><a href="/health">/health</a> &mdash; Health check endpoint</li>
  </ul>
  <pre>{json.dumps(info, indent=2)}</pre>
</body>
</html>"""
            self._send_html(200, html)
            return

        self._send_json(404, {"error": "Not found", "path": self.path})


def main() -> None:
    server = HTTPServer(("0.0.0.0", PORT), LabHandler)
    print(f"Listening on http://0.0.0.0:{PORT}", flush=True)
    server.serve_forever()


if __name__ == "__main__":
    main()
