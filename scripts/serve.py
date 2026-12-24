#!/usr/bin/env python3
"""Local static server that mimics Vercel cleanUrls and the legacy redirects."""

import argparse
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path("/workspace")
REDIRECTS = {
    "/installation": "/services/installation",
    "/services/installations": "/services/installation",
    "/repairs": "/services/repairs",
    "/repairs.html": "/services/repairs",
    "/real-estate-assessments": "/services/real-estate-assessments",
    "/site-evaluation-design": "/services/site-evaluation-design",
    "/cranbrook-septic": "/locations/cranbrook-septic",
    "/fernie-sparwood-septic": "/locations/fernie-sparwood-septic",
    "/golden-radium-invermere-septic": "/locations/golden-radium-invermere-septic",
}


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)

    def do_GET(self):
        parsed = urlparse(self.path)
        path = parsed.path
        if path in REDIRECTS:
            self.send_response(301)
            self.send_header("Location", REDIRECTS[path])
            self.end_headers()
            return
        rel = path.lstrip("/")
        target = ROOT / rel
        query = f"?{parsed.query}" if parsed.query else ""
        if path != "/" and not target.exists():
            html_target = ROOT / f"{rel}.html"
            if html_target.is_file():
                self.path = f"/{rel}.html{query}"
            else:
                data = (ROOT / "404.html").read_bytes()
                self.send_response(404)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Content-Length", str(len(data)))
                self.end_headers()
                self.wfile.write(data)
                return
        super().do_GET()

    def log_message(self, fmt, *args):
        if args and str(args[1]).startswith("404"):
            super().log_message(fmt, *args)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--port", type=int, default=4173)
    args = parser.parse_args()
    server = ThreadingHTTPServer(("127.0.0.1", args.port), Handler)
    print(f"serving http://127.0.0.1:{args.port}", flush=True)
    server.serve_forever()
