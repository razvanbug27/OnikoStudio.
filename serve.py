from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent
PAGES = {"/": "index.html", "/easy.html": "easy.html", "/advanced": "advanced.html", "/advanced.html": "advanced.html", "/index.html": "index.html"}

class Handler(BaseHTTPRequestHandler):
    def send_page(self, body=True):
        page = PAGES.get(urlsplit(self.path).path)
        if page is None:
            self.send_error(404)
            return
        data = (ROOT / page).read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Referrer-Policy", "no-referrer")
        self.send_header("X-Frame-Options", "DENY")
        self.end_headers()
        if body:
            self.wfile.write(data)

    def do_GET(self):
        self.send_page()

    def do_HEAD(self):
        self.send_page(False)

if __name__ == "__main__":
    ThreadingHTTPServer(("0.0.0.0", 8000), Handler).serve_forever()
