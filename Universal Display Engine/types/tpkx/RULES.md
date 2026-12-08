# Type: tpkx / mbtiles — tiled map & deep-zoom packages

**The brain for this type.** How the UDE unwraps an Esri `.tpkx` (Compact Cache V2) or an `.mbtiles`
(SQLite) tile package — the deep-zoom lane for maps and giant pictures.

- **What it is** — a pre-tiled pyramid: thousands of 256×256 tiles at many zooms. The one image case
  a browser can't put in an `<img>` (gigapixel maps, blueprints, big scans). `.tpkx` is exactly what
  mb2tpkx / Picture World Maker / ArcGIS Earth write; `.mbtiles` is the SQLite cousin.
- **detect** — `.tpkx` = a ZIP (`PK` magic) containing `root.json` + `iteminfo.json`; `.mbtiles` =
  SQLite with a `tiles` table.
- **where** — **box.** The browser can't random-seek a multi-GB package; Python on the box seeks the
  tile and serves it. Proven to serve a 46 GB Z20 `.tpkx` off an SSD in the appliance.
- **load** — `tpkx_core.py` (the sealed Compact Cache V2 byte-seek reader + the MBTiles sqlite
  reader); `tpkx_server.py` serves it; the browser loads `viewers/leaflet/`.
- **unwrap** — serve `/meta.json` (minzoom, maxzoom, bounds) and `/tiles/{z}/{x}/{y}`.
  **Esri tiles are top-left origin = XYZ → no row flip. MBTiles is TMS → flip row (`2^z-1-y`).**
  Tile bytes are PNG or JPEG, passed through untouched (content-type sniffed from the magic bytes).
- **mount** — Leaflet `L.tileLayer('/tiles/{z}/{x}/{y}', {minZoom, maxZoom:22,
  maxNativeZoom:meta.maxzoom, bounds:[[s,w],[n,e]], tms:false})`, then `fitBounds`.
- **degrade** — a file/drive that vanishes mid-read drops its reader, serves a blank (HTTP 204), and
  rebuilds on remount — never crashes the server. No tiles found → the bar says "no tiles."

**Edge case (known):** `meta.bounds` is read as **lon/lat degrees** — true for family-made packages
(Picture World Maker / mb2tpkx write a degree extent). A general ArcGIS-Pro `.tpkx` may carry its
extent in **Web Mercator metres**; that would need a metres→lon/lat conversion before `fitBounds`
(a later add; the tiles themselves still serve correctly either way).

**Ties to the giant-image lane:** `../../giant-image/photo_tiler.py` turns any flat picture into the
MBTiles, and `../../giant-image/mbtiles_to_tpkx.py` turns that into a `.tpkx` this serves — so "open a
gigapixel photo" and "open a map package" are the same handler.

**PROVEN end to end (2026-12-07, headless):** test picture → `photo_tiler` → MBTiles (40 tiles) →
`mbtiles_to_tpkx` → `pic.tpkx` → `tpkx_server` → Leaflet rendered the pan/zoomable map at native z10,
24/27 tile requests `200` (3 empty edges = 204), zero console errors. Reader is byte-exact with the
appliance's live map.

**Run it:** `python tpkx_server.py <map.tpkx | folder> [--port 8787]` → open `http://<box>:<port>/`.
