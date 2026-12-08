# Universal Display Engine — the toolbox

**One offline engine that shows, runs, and broadcasts almost anything — "one ring to rule them all,
that isn't afraid of the darkness."** This folder is *the bag*: the vendored, version-pinned, fully
offline pieces, assembled **before** any demo (the box has no internet at deploy — there is no CDN,
so every viewer must already be local). The full vision and the proven methods are in
`../Universal Display Engine.md`; the capability map is in `../Win 10 App Ideas.md`.

## What's here

```
Universal Display Engine/
  viewers/        the vendored viewer libraries (offline, pinned)   — the Tier-2 engines
  giant-image/    the deep-zoom lane (tile a huge picture -> Leaflet)
  server/         serve.py — the offline folder server (0.0.0.0)
  samples/        one file per format to prove each viewer (TODO)
  format-map.json extension -> viewer routing data (the switchboard reads this)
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
| `online-3d-viewer/o3dv.min.js` | 0.16.x | 3D/CAD (obj, stl, gltf, step, ifc, …) | `OV` | — (bundles three.js) | MIT |
| `chartjs/chart.umd.min.js` | 4.4.6 | charts/dashboards (+ pptx dep) | `Chart` | — | MIT |
| `papaparse/papaparse.min.js` | 5.7.1 | CSV/TSV parsing | `Papa` | — | MIT |
| `jszip/jszip.min.js` | 3.10.2 | unzip (dep for docx/pptx/epub; .cbz) | `JSZip` | — | MIT |
| `fast-xml-parser/fxp.min.js` | 5.12.1 | XML parsing (OOXML helper) | *(per build)* | — | MIT |
| `leaflet/leaflet.{js,css}` | 1.9.x | tiled/deep-zoom map viewer | `L` | — | BSD-2 |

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
uses). Both tools are offline and Pillow/stdlib only:
- `photo_tiler.py` — flat picture → MBTiles tile pyramid (per-zoom LANCZOS, memory-released,
  mixed JPEG/PNG; + `prepare_picture` hardening: EXIF-upright, 16-bit stretch, transparency→white).
- `mbtiles_to_tpkx.py` — MBTiles → proven Compact Cache V2 `.tpkx` (stdlib; tiles never recompressed).

## The server (`server/serve.py`)

`python serve.py [--dir FOLDER] [--port 8080]` — a stdlib-only folder server bound `0.0.0.0` so the
static-IP box (`192.168.137.1`) is reachable at `http://192.168.137.1:8080/` from any phone on the
router. Offline, no deps, correct MIME types for the viewers, no-store caching.

## Still TODO (to go from toolbox → first demo)

1. `samples/` — one real file per format, to prove each viewer end to end.
2. The **switchboard page** — reads `format-map.json`, sniffs the file, lazy-loads the right viewer.
   (This is the demo; the fork is broadcaster-vs-local-viewer — see `../Universal Display Engine.md`.)

## Exotic, add on demand (not vendored yet)

cornerstone.js (DICOM), libraw-wasm (camera RAW), heic2any/libde265 (HEIC). Pull these only when a
use-case needs camera-native or medical files.
