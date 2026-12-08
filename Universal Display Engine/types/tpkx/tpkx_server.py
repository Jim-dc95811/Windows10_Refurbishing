#!/usr/bin/env python3
"""UDE TPKX / MBTiles map server - the box-side handler for the 'tpkx' type.

A whole-image/map package can't go in an <img>; this serves its tiles to Leaflet, pan-and-zoom,
fully offline. The reader is the sealed Compact Cache V2 kernel (tpkx_core). This is a 'where:box'
handler: it runs on the box (Python) and the browser (any phone) just shows the Leaflet map it serves.

  python tpkx_server.py <map.tpkx | map.mbtiles | folder> [--port 8787] [--host 0.0.0.0]

Point it at one .tpkx/.mbtiles, or a folder (it serves the first by name and lists the rest).
Open http://<box-ip>:<port>/ . Serves: / (Leaflet viewer), /meta.json, /tiles/{z}/{x}/{y},
/leaflet.js, /leaflet.css, and /maps.json when a folder. Stdlib only, binds 0.0.0.0 for the LAN.
"""
from __future__ import annotations

import argparse
import json
import re
import socket
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import tpkx_core as core  # noqa: E402


def _find(name, candidates):
    """Locate an asset next to this file (flat bundle) or in the repo layout."""
    for d in candidates:
        p = d / name
        if p.exists():
            return p
    return candidates[0] / name   # best guess; a 404 will tell the truth

# leaflet.js/.css + viewer.html: next to this file (bundle) OR the repo's viewers/leaflet
_ASSET_DIRS = [HERE, HERE.parent.parent / "viewers" / "leaflet"]
LEAFLET_JS  = _find("leaflet.js", _ASSET_DIRS)
LEAFLET_CSS = _find("leaflet.css", _ASSET_DIRS)
VIEWER_HTML = _find("viewer.html", [HERE])
TILE_RE = re.compile(r"^/tiles/(\d+)/(\d+)/(\d+)(?:\.(?:png|jpg|jpeg))?$")

MAPS = {}      # slug -> Path   (filled at startup)
ACTIVE = {}    # {"path": Path}  the map the bare viewer shows


def _slug(stem):
    s = re.sub(r"[^a-z0-9]+", "-", stem.lower()).strip("-")
    return s or "map"


def discover(target: Path):
    files = []
    if target.is_dir():
        files = sorted(target.glob("*.tpkx")) + sorted(target.glob("*.mbtiles"))
        files.sort(key=lambda p: p.name.lower())
    elif target.exists():
        files = [target]
    for p in files:
        base = _slug(p.stem); slug = base; n = 2
        while slug in MAPS:
            slug = "%s-%d" % (base, n); n += 1
        MAPS[slug] = p
    if files:
        ACTIVE["path"] = files[0]


def lan_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("192.168.137.2", 1)); return s.getsockname()[0]
    except Exception:
        return "127.0.0.1"
    finally:
        s.close()


class H(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def _send(self, code, body, ctype):
        if isinstance(body, str):
            body = body.encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(body)

    def _map_for(self, path):
        # /m/<slug>/... selects a specific map; otherwise the active (first) one
        m = re.match(r"^/m/([^/]+)(/.*)?$", path)
        if m and m.group(1) in MAPS:
            return MAPS[m.group(1)], (m.group(2) or "/")
        return ACTIVE.get("path"), path

    def do_GET(self):
        mapfile, rest = self._map_for(self.path.split("?")[0])

        if rest in ("/", "/index.html"):
            try:
                self._send(200, VIEWER_HTML.read_bytes(), "text/html; charset=utf-8")
            except OSError:
                self._send(404, "no viewer", "text/plain")
            return
        if rest == "/leaflet.js":
            self._send(200, LEAFLET_JS.read_bytes(), "text/javascript"); return
        if rest == "/leaflet.css":
            self._send(200, LEAFLET_CSS.read_bytes(), "text/css"); return
        if rest == "/maps.json":
            out = [{"slug": s, "name": p.stem, "base": "/m/%s/" % s} for s, p in MAPS.items()]
            self._send(200, json.dumps(out), "application/json"); return
        if rest == "/meta.json":
            if not mapfile:
                self._send(200, json.dumps({"has_tiles": False, "name": "no map"}), "application/json"); return
            m = dict(core.meta_for(str(mapfile))); m["name"] = mapfile.stem
            self._send(200, json.dumps(m), "application/json"); return
        tm = TILE_RE.match(rest)
        if tm and mapfile:
            z, x, y = int(tm.group(1)), int(tm.group(2)), int(tm.group(3))
            data = core.tile_for(str(mapfile), z, x, y)
            if data:
                self._send(200, data, core.tile_content_type(data))
            else:
                self.send_response(204); self.send_header("Content-Length", "0"); self.end_headers()
            return
        self._send(404, "not found", "text/plain")

    do_HEAD = do_GET


def main():
    ap = argparse.ArgumentParser(description="UDE TPKX/MBTiles map server")
    ap.add_argument("target", help="a .tpkx/.mbtiles file, or a folder of them")
    ap.add_argument("--port", type=int, default=8787)
    ap.add_argument("--host", default="0.0.0.0")
    a = ap.parse_args()
    discover(Path(a.target))
    if not MAPS:
        print("No .tpkx or .mbtiles found at:", a.target); sys.exit(1)
    httpd = ThreadingHTTPServer((a.host, a.port), H)
    ip = lan_ip() if a.host == "0.0.0.0" else a.host
    print("UDE map server — %d map(s):" % len(MAPS))
    for s, p in MAPS.items():
        print("   %-24s %s" % (s, p.name))
    print("  open:  http://%s:%d/" % (ip, a.port))
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        httpd.server_close()


if __name__ == "__main__":
    main()
