import os
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlsplit


class ChaoHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        path = urlsplit(self.path).path
        if path == "/chao":
            body = b"chao"
        elif path == "/live":
            body = b"ok"
        else:
            self.send_error(404)
            return

        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8000"))
    with HTTPServer(("0.0.0.0", port), ChaoHandler) as server:
        server.serve_forever()
