# Universal Display Engine — the toolbox

**One offline engine that shows, runs, and broadcasts almost anything — "one ring to rule them all,
that isn't afraid of the darkness."** This folder is *the bag*: the vendored, version-pinned, fully
offline pieces, assembled **before** any demo (the box has no internet at deploy — there is no CDN,
so every viewer must already be local). The full vision and the proven methods are in
`../Universal Display Engine.md`; the capability map is in `../Win 10 App Ideas.md`.

## What's here

```
Universal Display Engine/
  index.html      THE SWITCHBOARD — the page you open: sniffs a file, lazy-loads the
                  right viewer, renders it. 14 in-page handlers + the two box lanes below.
  viewers/        the vendored viewer libraries (offline, pinned)   — the Tier-2 engines
  types/tpkx/     box lane: tpkx_server.py + tpkx_core.py + viewer.html — serve a .tpkx/
                  .mbtiles map's tiles to Leaflet (pan/zoom, offline)
  giant-image/    box lane: giant_server.py (+ photo_tiler.py, mbtiles_to_tpkx.py) — tile
                  a gigapixel picture once and deep-zoom it in Leaflet
  server/         serve.py — the offline folder server (0.0.0.0)
  samples/        one real file per in-page format, used to prove each handler
  format-map.json a GENERATED routing reference (doc only — the switchboard hardcodes its
                  own HANDLERS table; this file is not read at runtime)
```

## The viewer set (complete, 2026-12-07)

Format coverage is two tiers. **Tier 1 = native, no library** — the browser engine renders JPEG, PNG,
GIF, WebP, AVIF, SVG, BMP, ICO; **PDF** (PDFium); MP4/WebM video; MP3/AAC/WAV/Ogg audio; HTML/text.
**Tier 2 = one vendored library each**, below. Load any `needs` globals *before* the library (UMD
builds fall back to globals in a plain `<script>` world).

| File (in `viewers/`) | Version | Renders | Global | Needs first | License* |
|---|---|---|---|---|---|
| `sheetjs/xlsx.full.min.js` | 0.20.3 | Excel/CSV (xlsx, xls, xlsm, ods) | `XLSX` | — | Apache-2.0 |
| `docx-preview/docx-preview.min.js` | 0.4.1 | Word (.docx) | `docx` | `JSZip` | Apache-2.0 |
| `pptxviewjs/PptxViewJS.min.js` | 1.2.0 | PowerPoint (.pptx) | `PptxViewJS` | `JSZip`, `Chart` | MIT |
| `markdown-it/markdown-it.min.js` | 14.1.0 | Markdown | `markdownit` | — | MIT |
| `highlightjs/highlight.min.js` | 11.x | code/logs (syntax) | `hljs` | — | BSD-3 |
| `epubjs/epub.min.js` | 0.3.93 | e-books (.epub) | `ePub` | `JSZip` | BSD-2 |
| `utif/UTIF.js` | 3.1.0 | TIFF (multi-page) | `UTIF` | — | MIT |
| `online-3d-viewer/o3dv.min.js` | 0.16.x | **3D meshes, offline:** obj, stl, ply, gltf, glb, 3ds, fbx, off, 3mf | `OV` | — (bundles three.js) | MIT |
| `chartjs/chart.umd.min.js` | 4.4.6 | charts/dashboards (+ pptx dep) | `Chart` | — | MIT |
| `jszip/jszip.min.js` | 3.10.2 | unzip (dep for docx/pptx/epub; .cbz) | `JSZip` | — | MIT |
| `leaflet/leaflet.{js,css}` | 1.9.x | tiled/deep-zoom map viewer (both box lanes) | `L` | — | BSD-2 |
| `papaparse/papaparse.min.js` | 5.7.1 | *vendored, RESERVED — no handler uses it yet (CSV currently shows as text)* | `Papa` | — | MIT |
| `fast-xml-parser/fxp.min.js` | 5.12.1 | *vendored, RESERVED — no handler uses it yet* | *(per build)* | — | MIT |

> **3D is mesh-only offline.** online-3d-viewer fetches its CAD decoders (OpenCascade for STEP/IGES,
> web-ifc for IFC, rhino3dm for 3DM, draco3d for compressed glTF) from a CDN, which an offline box
> can't reach — so the engine routes those exchange formats to an honest "not vendored for offline
> yet" card instead of letting the library silently phone home and blank. Vendoring those WASM
> decoders (+ `OV.SetExternalLibLocation` to a local path) is a planned round.

\* Each file carries its own license header; treat the column as a reminder, not a substitute. All are
permissive (MIT / Apache-2.0 / BSD) — fine to redistribute inside the box.

**Load-order rule that bites:** `pptxviewjs` needs `Chart` **and** `JSZip` globals already present;
`docx-preview` and `epubjs` need `JSZip`. Always load `jszip.min.js` (and `chart.umd.min.js` for
pptx) before them.

**Provenance:** the npm/CDN-only builds (SheetJS, markdown-it, epub.js, Chart.js, online-3d-viewer,
pptxviewjs) were fetched past the sandbox wall by Jim; the rest came from each project's GitHub
`dist`; Leaflet is the offline build from Jim's Lookout. (mammoth was dropped — docx-preview covers
Word at higher fidelity. deck-ir was dropped — ESM-only, no clean drop-in; pptxviewjs replaced it.)

## The giant-image lane (`giant-image/`)

A huge picture can't go in an `<img>` — tile it once, deep-zoom it in Leaflet (same path the map
uses). `giant_server.py <image>` tiles to a cached `.mbtiles` (instant on re-view) and serves it.
- `photo_tiler.py` — flat picture → MBTiles tile pyramid (per-zoom LANCZOS, memory-released,
  mixed JPEG/PNG; + `prepare_picture` hardening: EXIF-upright, 16-bit stretch, transparency→white).
- `mbtiles_to_tpkx.py` — MBTiles → proven Compact Cache V2 `.tpkx` (stdlib; tiles never recompressed).

> **⚠ Pillow is the one extra dependency, and it needs the internet to install.** `photo_tiler.py`
> and `giant_server.py` need `pip install pillow` — do it while the box is still online, **before the
> freeze** (a frozen offline box can't fetch it later). `serve.py`, `tpkx_server.py` and every in-page
> handler are stdlib/vendored-only and need no Pillow.

## The server (`server/serve.py`)

`python serve.py [--dir FOLDER] [--port 8080]` — a stdlib-only folder server bound `0.0.0.0` so the
static-IP box (`192.168.137.1`) is reachable at `http://192.168.137.1:8080/` from any phone on the
router. Offline, no deps, correct MIME types for the viewers, no-store caching.

## How you actually run it (today, by command — a one-click `.bat` is the next step)

- **The switchboard:** `python server/serve.py` → open `http://<box>:8080/index.html`, drop a file.
  (Opening `index.html` straight from disk works for native types; the library/document handlers need
  it **served** so they can load from `viewers/` by relative path.)
- **A map:** `python types/tpkx/tpkx_server.py <map.tpkx | map.mbtiles | folder>` → open `http://<box>:8787/`.
- **A gigapixel image:** `python giant-image/giant_server.py <image>` → open `http://<box>:8788/`.

All three bind `0.0.0.0`, so any phone on the box's Wi-Fi opens the printed address — nothing installed
on the phone.

## Security posture (cold-audited 2026-12-07)

The engine opens **untrusted files** and serves over a LAN, so it was audited as such. The deployment
that makes this safe: a **secret-less, fully offline** box on a **friendly Wi-Fi** — no accounts, no
cookies, no credentials, nothing to steal, and no internet to exfiltrate to.

**Defended (verified):** a hostile **HTML** file renders in a locked `<iframe sandbox="">` and a hostile
**SVG** goes through `<img>` — neither runs its script (proven headless). The box tile servers can't be
path-traversed to arbitrary files (routes only serve a fixed asset set + pre-discovered maps; tile
coords are ints). Nothing writes to disk on an HTTP request. Nothing phones home (`grep`-clean: no
`urlopen`/`requests`/`subprocess`/`eval`; the one socket is `lan_ip()`'s send-nothing trick).

**Fixed:** untrusted **filenames/extensions** are now HTML-escaped before any `innerHTML` (was a
low-impact DOM-XSS in the giant-image and degrade cards).

**Known, accepted on this deployment — do NOT forget if the box ever gets networked:**
- Document/media handlers (docx/xlsx/pptx/epub/tiff/3D) parse untrusted bytes with third-party libs
  **in the page origin** (only the HTML handler is iframe-sandboxed). On a secret-less offline origin the
  blast radius is "deface the current view / read the already-public served folder." **But** some of
  those formats can embed **external resource URLs** (a glTF/epub with a remote `uri`), which become
  **outbound beacons the instant the box touches a network.** The "offline ⇒ can't leak" guarantee holds
  *only while the box stays offline.*
- `serve.py` is a plain static server (directory listing on, serves its own source, no connection cap).
  Fine for a kiosk whose content is meant to be public; don't point `--dir` at a folder with private
  files.
- The tiler sets `Image.MAX_IMAGE_PIXELS = None` — a crafted gigapixel image can OOM the box during
  tiling, but the image is **operator-placed (a CLI arg), never an HTTP upload**, so it's self-inflicted,
  not a LAN attack.

Hardening still open (see below): sandbox the document handlers in an iframe; disable the `serve.py`
directory index + add a connection cap; a sane pixel cap in the tiler.

## Still TODO

1. **One-obvious-`.bat` + `System Files/` packaging** so a non-coder runs it without a terminal
   (Jim's package standard) — the engine currently starts by the `python …` commands above.
2. **Vendor the CAD/Draco WASM decoders** (OpenCascade / web-ifc / rhino3dm / draco3d) + point o3dv at
   them with `OV.SetExternalLibLocation`, to turn the "offline: not yet" card into real STEP/IGES/IFC/
   3DM/compressed-glTF support offline.
3. **Exotic, add on demand (not vendored yet):** cornerstone.js (DICOM), libraw-wasm (camera RAW),
   heic2any/libde265 (HEIC) — each a vendored lib + one handler, same pattern.
4. **Security hardening** (from the cold audit, low-priority on an offline secret-less box): sandbox the document handlers in an iframe like the HTML handler; disable `serve.py`'s directory index + add a connection cap; a sane `MAX_IMAGE_PIXELS` cap in the tiler.

The switchboard page (`index.html`, 14 handlers) and the `samples/` proof files are **done** and proven
offline; the fork (broadcaster-vs-local-viewer) is in `../Universal Display Engine.md`.
