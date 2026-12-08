#!/usr/bin/env python3
"""TPKX / MBTiles reader - the sealed kernel (proven in the appliance's live map).

Reads map tiles straight out of:
  * an Esri .tpkx  (Compact Cache V2 - exactly what mb2tpkx / Picture World Maker / ArcGIS Earth write)
    by DIRECT BYTE-SEEK (no unzip to disk, thread-safe), and
  * an .mbtiles    (SQLite) read-only.

This is the byte-exact reader bolted in from the appliance work (don't re-derive the seek math).
Stdlib only. Esri tiles are top-left origin = XYZ, so .tpkx needs no row flip; MBTiles is TMS, so
its rows are flipped to XYZ. Extent is reported as [xmin,ymin,xmax,ymax]; family-made packages carry
it in lon/lat degrees (a general ArcGIS-Pro .tpkx may be in Web Mercator metres - a later edge).
"""
from __future__ import annotations

import json
import os
import sqlite3
import struct
import threading
import zipfile
from pathlib import Path

_readers = {}            # realpath -> _Tpkx
_meta_cache = {}         # realpath -> meta
_lock = threading.Lock()


class _Tpkx:
    """Read tiles straight out of an Esri Compact Cache V2 .tpkx by direct seek (thread-safe)."""
    def __init__(self, path):
        self.path = path
        self._tl = threading.local()
        self._dataoff = {}
        z = zipfile.ZipFile(path)
        self._hdroff = {zi.filename: zi.header_offset
                        for zi in z.infolist() if zi.filename.endswith(".bundle")}
        root = json.loads(z.read("root.json"))
        item = json.loads(z.read("iteminfo.json"))
        lods = root["tileInfo"]["lods"]
        self.minzoom = int(root.get("minLOD", lods[0]["level"]))
        self.maxzoom = int(root.get("maxLOD", lods[-1]["level"]))
        e = item["extent"]
        self.bounds = [e["xmin"], e["ymin"], e["xmax"], e["ymax"]]
        z.close()

    def _fh(self):
        f = getattr(self._tl, "f", None)
        if f is None:
            f = self._tl.f = open(self.path, "rb")
        return f

    def _base(self, name):
        off = self._dataoff.get(name)
        if off is None:
            f = self._fh(); ho = self._hdroff[name]
            f.seek(ho + 26); n, m = struct.unpack("<HH", f.read(4))   # local header: name + extra len
            off = self._dataoff[name] = ho + 30 + n + m
        return off

    def tile(self, z, x, y):
        rb = (y // 128) * 128; cb = (x // 128) * 128
        name = "tile/L%02d/R%04xC%04x.bundle" % (z, rb, cb)
        if name not in self._hdroff:
            return None
        base = self._base(name); f = self._fh()
        f.seek(base + 64 + ((y - rb) * 128 + (x - cb)) * 8)
        v = int.from_bytes(f.read(8), "little"); off = v & ((1 << 40) - 1); sz = v >> 40
        if sz == 0:
            return None
        f.seek(base + off); return f.read(sz)

    def meta(self):
        return {"has_tiles": True, "minzoom": self.minzoom, "maxzoom": self.maxzoom, "bounds": self.bounds}


def _is_tpkx(p):
    return str(p).lower().endswith(".tpkx")


def _reader_for(path):
    if not _is_tpkx(path):
        return "mbtiles"
    key = os.path.realpath(path)
    r = _readers.get(key)
    if r is not None:
        return r
    with _lock:
        r = _readers.get(key)
        if r is None:
            try:
                r = _readers[key] = _Tpkx(path)
            except Exception:
                return None
    return r


def meta_for(path):
    """Bounds + zoom range, cached per file on a good read only."""
    key = os.path.realpath(path)
    if key in _meta_cache:
        return _meta_cache[key]
    blank = {"has_tiles": False, "minzoom": 0, "maxzoom": 20, "bounds": [-180.0, -85.0, 180.0, 85.0]}
    if _is_tpkx(path):
        r = _reader_for(path)
        if r and r != "mbtiles":
            m = r.meta(); _meta_cache[key] = m; return m
        return blank
    m = dict(blank)
    try:
        c = sqlite3.connect("file:%s?mode=ro" % path, uri=True, timeout=5)
        md = dict(c.execute("select name, value from metadata").fetchall())
        if md.get("bounds"):
            m["bounds"] = [float(x) for x in md["bounds"].split(",")][:4]
        if md.get("minzoom"): m["minzoom"] = int(float(md["minzoom"]))
        if md.get("maxzoom"): m["maxzoom"] = int(float(md["maxzoom"]))
        m["has_tiles"] = True
        c.close()
    except Exception:
        pass
    if m["has_tiles"]:
        _meta_cache[key] = m
    return m


def tile_for(path, z, x, y):
    """Raw tile bytes (PNG/JPEG) for z/x/y in XYZ, or None. Never raises."""
    if _is_tpkx(path):
        r = _reader_for(path)
        if not r or r == "mbtiles":
            return None
        try:
            return r.tile(z, x, y)
        except Exception:
            with _lock:
                _readers.pop(os.path.realpath(path), None)   # drive vanished mid-read -> rebuild later
            return None
    try:
        c = sqlite3.connect("file:%s?mode=ro" % path, uri=True, timeout=5)
        row = c.execute("select tile_data from tiles where zoom_level=? and tile_column=? and tile_row=?",
                        (z, x, (1 << z) - 1 - y)).fetchone()   # MBTiles TMS -> XYZ flip
        c.close()
        return row[0] if row else None
    except Exception:
        return None


def tile_content_type(data: bytes) -> str:
    if data[:3] == b"\xff\xd8\xff":
        return "image/jpeg"
    if data[:8] == b"\x89PNG\r\n\x1a\n":
        return "image/png"
    return "application/octet-stream"
