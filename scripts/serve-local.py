#!/usr/bin/env python3
"""Static server with extensionless URLs (matches Cloudflare Pages local behavior)."""

from __future__ import annotations

import os
import sys
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_PORT = 9877


class ExtensionlessHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=ROOT, **kwargs)

    def do_GET(self):
        path, _, query = self.path.partition("?")
        if path == "/":
            self.path = "/index.html" + ("?" + query if query else "")
        elif path.startswith("/") and "." not in os.path.basename(path):
            html_path = os.path.join(ROOT, path.lstrip("/") + ".html")
            if os.path.isfile(html_path):
                self.path = path + ".html" + ("?" + query if query else "")
        return super().do_GET()


def main() -> None:
    port = int(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_PORT
    server = ThreadingHTTPServer(("127.0.0.1", port), ExtensionlessHandler)
    print(f"Serving {ROOT} at http://127.0.0.1:{port}/")
    print("Extensionless routes enabled (/about → about.html, /map → map.html, …)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")
        server.server_close()


if __name__ == "__main__":
    main()
