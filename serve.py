#!/usr/bin/env python3
"""Serve the van model locally, using the vendored three.js r128 so it works offline.

    python3 serve.py            # http://localhost:8000/
    python3 serve.py 8080       # another port
    python3 serve.py --lan      # also reachable from other devices on your network

The page itself is transit-bed.html, the same file that's published as the claude.ai artifact.
It's authored as an artifact body (no <!doctype>/<head>), so the server wraps it in a document
skeleton and points the two CDN script tags at vendor/three-r128/.
"""
import http.server
import os
import socketserver
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
PAGE = os.path.join(ROOT, "transit-bed.html")
CDN = {
    "https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js": "/vendor/three-r128/three.min.js",
    "https://cdn.jsdelivr.net/npm/three@0.128.0/examples/js/controls/OrbitControls.js": "/vendor/three-r128/OrbitControls.js",
}
HEAD = ('<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n')


def render_page():
    html = open(PAGE, encoding="utf-8").read()
    for cdn, local in CDN.items():
        html = html.replace(cdn, local)
    if not html.lstrip().lower().startswith("<!doctype"):
        # artifact bodies start with <title>/<style>; put those in <head>, the rest in <body>
        cut = html.find("<body")
        if cut < 0:
            cut = html.find("<div")
        html = HEAD + html[:cut] + "\n</head>\n<body>\n" + html[cut:] + "\n</body>\n</html>\n"
    return html.encode("utf-8")


class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **kw):
        super().__init__(*a, directory=ROOT, **kw)

    def do_GET(self):
        path = self.path.split("?")[0].split("#")[0]
        if path in ("/", "/index.html", "/transit-bed.html"):
            body = render_page()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(body)
            return
        return super().do_GET()

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    port = int(args[0]) if args else 8000
    host = "0.0.0.0" if "--lan" in sys.argv else "127.0.0.1"
    socketserver.TCPServer.allow_reuse_address = True
    with socketserver.ThreadingTCPServer((host, port), Handler) as httpd:
        print(f"Van model: http://localhost:{port}/   (Ctrl+C to stop)")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == "__main__":
    main()
