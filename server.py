import os
from http.server import BaseHTTPRequestHandler, HTTPServer


def load_page():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "index.html"), "rb") as f:
        return f.read()


class H(BaseHTTPRequestHandler):
    def do_GET(self):
        body = load_page()
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *a):
        pass


HTTPServer(("0.0.0.0", int(os.environ.get("PORT", "10000"))), H).serve_forever()
