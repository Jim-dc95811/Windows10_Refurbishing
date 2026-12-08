#!/usr/bin/env python3
"""UDE Giant Image Viewer - the box-side handler for the 'giant-image' (deep-zoom) lane.

A gigapixel photo can't go in an <img> (browsers choke past ~a few thousand px a side and
~256 MP of canvas). This tiles it once on the box (the proven Picture World Maker photo tiler),
caches the result, and serves it to Leaflet as a pan-and-zoom deep-zoom map - the same browser
viewer the TPKX map uses, so any phone just shows the Leaflet map, nothing installed on it.

  python giant_server.py <image.jpg|png|tif|...> [--port 8788] [--host 0.0.0.0] [--zmax 18]

The first run tiles (slower, ~1 m/picture-pixel); every run after is instant from the cache
(cache/<fingerprint>.mbtiles). Open http://<box-ip>:<port>/ .  Stdlib + Pillow only.
"""
import argparse
import hashlib
import sys
import time
from pathlib import Path
from http.server import ThreadingHTTPServer

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))                       # photo_tiler lives beside us
sys.path.insert(0, str(HERE.parent / "types" / "tpkx"))  # reuse the proven serving path

import photo_tiler as PT
import tpkx_server as TS


def _upright_size(src: Path):
    from PIL import Image
    Image.MAX_IMAGE_PIXELS = None
    with Image.open(src) as im:
        return PT.upright_size(im)


def _bounds(w: int, h: int):
    # Place the picture at 1 metre / pixel, centred on the Web Mercator origin.
    # Square pixels (the tiler requires it); geographic position is irrelevant for a flat picture.
    return (-w / 2.0, w / 2.0, -h / 2.0, h / 2.0)


def _fingerprint(src: Path) -> str:
    st = src.stat()
    raw = f"{src.resolve()}|{st.st_size}|{int(st.st_mtime)}".encode()
    return hashlib.sha1(raw).hexdigest()[:16]


def tile_to_cache(src: Path, cache: Path, zmin: int, zmax: int) -> Path:
    cache.mkdir(parents=True, exist_ok=True)
    out = cache / (_fingerprint(src) + ".mbtiles")
    if out.exists() and out.stat().st_size > 0:
        print("cache hit: %s" % out.name, flush=True)
        return out
    w, h = _upright_size(src)
    bounds = _bounds(w, h)
    total = PT.count_tiles(bounds, zmin, zmax)
    print("tiling %s  (%d x %d px -> %d tiles, zoom %d..%d)" % (src.name, w, h, total, zmin, zmax), flush=True)
    t0 = time.monotonic()
    tmp = out.with_suffix(".partial")
    n = PT.build_photo_mbtiles(src, tmp, bounds, zmin, zmax, name=src.stem,
                               jpeg=True, quality=85,
                               emit=lambda s, m, f: print("  " + m, flush=True)
                               if f and int(f * 100) % 20 == 0 else None)
    tmp.replace(out)
    print("done: %d tiles in %.0f s -> %s" % (n, time.monotonic() - t0, out.name), flush=True)
    return out


def main():
    ap = argparse.ArgumentParser(description="UDE Giant Image Viewer (deep-zoom)")
    ap.add_argument("image", help="a big picture: jpg/png/tif/webp/...")
    ap.add_argument("--port", type=int, default=8788)
    ap.add_argument("--host", default="0.0.0.0")
    ap.add_argument("--zmin", type=int, default=0)
    ap.add_argument("--zmax", type=int, default=18)
    ap.add_argument("--cache", default=str(HERE / "cache"))
    a = ap.parse_args()

    src = Path(a.image)
    if not src.exists():
        print("no such image:", src); sys.exit(1)
    mbtiles = tile_to_cache(src, Path(a.cache), a.zmin, a.zmax)

    TS.discover(mbtiles)                 # fills TS.MAPS / TS.ACTIVE, reuses its Leaflet viewer
    if not TS.MAPS:
        print("tiling produced no map"); sys.exit(1)
    httpd = ThreadingHTTPServer((a.host, a.port), TS.H)
    ip = TS.lan_ip() if a.host == "0.0.0.0" else a.host
    print("UDE Giant Image Viewer — %s" % src.name)
    print("  open:  http://%s:%d/" % (ip, a.port))
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        httpd.server_close()


if __name__ == "__main__":
    main()
