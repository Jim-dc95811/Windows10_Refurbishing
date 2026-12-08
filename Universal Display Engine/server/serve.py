#!/usr/bin/env python3
"""Universal Display Engine - offline folder server.

Serves a folder over plain HTTP on the LAN with nothing installed beyond Python's
standard library. This is the box's content engine for the broadcaster: the travel
router is the antenna, this serves the switchboard page + the vendored viewers +
the content files to every phone that joins.

  python serve.py [--dir FOLDER] [--port 8080] [--host 0.0.0.0]

Defaults bind 0.0.0.0:8080 so the static-IP box (192.168.137.1) is reachable at
http://192.168.137.1:8080/ from any phone on the router. Fully offline; no deps.
"""
from __future__ import annotations

import argparse
import socket
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

# MIME types the stdlib map can miss or get wrong - the engine needs these exact.
EXTRA_MIME = {
    ".mjs": "text/javascript",
    ".js": "text/javascript",
    ".wasm": "application/wasm",
    ".json": "application/json",
    ".svg": "image/svg+xml",
    ".avif": "image/avif",
    ".webp": "image/webp",
    ".epub": "application/epub+zip",
    ".glb": "model/gltf-binary",
    ".gltf": "model/gltf+json",
    ".tpkx": "application/octet-stream",
    ".mbtiles": "application/octet-stream",
}


class Handler(SimpleHTTPRequestHandler):
    extensions_map = {**SimpleHTTPRequestHandler.extensions_map, **EXTRA_MIME}

    def end_headers(self):
        # Dev/appliance: never let a phone cache a stale file between content swaps.
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def log_message(self, fmt, *args):
        pass  # quiet; the appliance has no console watcher


def lan_ip() -> str:
    """Best-guess LAN IP for the 'open me' line (no traffic actually sent)."""
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("192.168.137.2", 1))  # the router; dummy, just to pick the iface
        return s.getsockname()[0]
    except Exception:
        return "127.0.0.1"
    finally:
        s.close()


def main():
    ap = argparse.ArgumentParser(description="Universal Display Engine offline folder server")
    ap.add_argument("--dir", default=".", help="folder to serve (default: current)")
    ap.add_argument("--port", type=int, default=8080)
    ap.add_argument("--host", default="0.0.0.0")
    a = ap.parse_args()
    handler = partial(Handler, directory=a.dir)
    httpd = ThreadingHTTPServer((a.host, a.port), handler)
    ip = lan_ip() if a.host == "0.0.0.0" else a.host
    print(f"Universal Display Engine serving '{a.dir}'")
    print(f"  open:  http://{ip}:{a.port}/")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        httpd.server_close()


if __name__ == "__main__":
    main()
