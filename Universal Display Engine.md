# Universal Display Engine

*Research hoard — turning a wiped, offline Windows 10 box into a device that can display (and
broadcast) any file type, using a browser engine as the renderer. Proven methods, documented by
others, gathered before the prototype.*

---

## The core idea

A browser engine (Chromium, via a thin **WebView2** shell on Windows) is already a near-universal
renderer. Point it at a small **local "switchboard" page** that looks at the file it's handed and
loads the right viewer. Nothing is "installed" in the Windows sense; everything — the shell page,
the per-format viewer libraries, the files — lives on the box and runs offline.

**Two deployment shapes (they change what has to render where):**
- **Local viewer** — the box renders on its *own* screen (lobby/signage/manual station). Here the
  **box's** browser engine does the rendering, so the WebView2 host + its runtime matter.
- **Broadcaster** — the box *serves* the file + the viewer page over its Wi-Fi/LAN, and the
  **visitor's phone browser renders it.** Here the box is just an HTTP server; the rendering engine
  is whatever phone shows up. The per-format JS libraries are served to the phone and run there.

Most of this repo's use-cases are broadcaster. The good news: a phone's Chrome/Safari covers the
same **Tier 1** native set below, and the **Tier 2** libraries are plain JS that run in the phone's
browser just as well as in WebView2. So the format coverage is largely the same either way — the
WebView2-runtime details only bind the *local-viewer* shape.

---

## The host — WebView2 (for the local-viewer shape)

WebView2 runs the **Microsoft Edge build of Chromium**. Practical facts for an offline box:

**Loading local content — four ways** (Microsoft's own guidance):
| Method | Good for | Key limits |
|---|---|---|
| **`SetVirtualHostNameToFolderMapping`** → navigate to `https://<host>/…` | A static local folder that needs a real secure origin (storage APIs, secure-context APIs, sibling resources all work) | static content; media can load a bit slowly; CORS controlled via `CoreWebView2HostResourceAccessKind` |
| **Navigate to a `file://` URL** | Simplest for a basic HTML or PDF file | per-file unique origin (no shared storage); no secure-context APIs; sibling files need `--allow-file-access-from-files`; no XHR |
| **`NavigateToString`** | Small, in-memory generated HTML | 2 MB cap; `about:blank`/null origin; must inline all CSS/JS/images |
| **`WebResourceRequested` event** | Per-request dynamic control | most code, slowest (each request crosses processes on the UI thread) |

→ **Use `SetVirtualHostNameToFolderMapping`.** It gives the switchboard page a real origin so the
viewer libraries, `fetch()` of local files, and storage all behave like a normal web app, with the
files sitting in a plain folder. (Example from MS: map `"demo"` → a folder, then
`Navigate("https://demo/index.html")`.)

**The runtime — Evergreen vs Fixed Version (matters for a *frozen* box):**
- **Fixed Version** = a specific runtime you download once and **bundle in the app package**; it is
  **not auto-updated** and isn't installed by an installer — it just ships as files beside the app.
  This is the right fit for a frozen offline machine (you pin the version, it never changes). Cost:
  disk footprint (roughly ~150–200 MB on disk — **confirm for the pinned version**).
- **Evergreen** = the shared system runtime; **Windows 11 has it preinstalled**, Windows 10 does
  not. The **Evergreen Standalone Installer** is "primarily for offline users" — but Evergreen
  *auto-updates*, which fights the "frozen" goal. For a slow-club Win10 box, either (a) install the
  Evergreen runtime **in the one-time online window before the freeze** (the refurb build order), or
  (b) ship **Fixed Version** so there's nothing to install at all. Fixed Version is the cleaner
  match to a never-online box.
- **Codecs:** because WebView2 is the *Edge* build (not open-source Chromium), it includes the
  **proprietary media codecs** open-source Chromium omits — so **H.264/AAC/MP4 play natively.**
  (General knowledge; verify on the pinned runtime. A raw open-source Chromium build would need
  WebM/VP9/Opus instead.)

---

## Tier 1 — native, zero libraries (the free universal set)

Rendered by the engine itself with nothing added. Covers most of what people actually hand around.

| Family | Formats | Notes |
|---|---|---|
| **Images** | JPEG, PNG, GIF (animated), APNG, WebP, **AVIF**, SVG, BMP, ICO | AVIF: Chrome 85+/Edge 121+. **TIFF is NOT native** (Safari only) → Tier 2. HEIC/RAW not native → Tier 2. |
| **PDF** | `.pdf` | Chromium's built-in viewer (**PDFium**) — full pan/zoom/print-to-page. A big freebie. |
| **Video** | MP4/H.264, WebM/VP9 | H.264/MP4 native in the Edge/WebView2 build (codec note above). |
| **Audio** | MP3, AAC, WAV, Ogg/Opus, FLAC | `<audio>` element. |
| **Web/text** | HTML, plain text, JSON (shown raw) | HTML is the native tongue. |

---

## Tier 2 — one small offline library per family (unlocks the rest)

Each is a self-contained JS library that **ships inside the box** and runs client-side (works in
WebView2 *and* in a phone browser). No internet, no server-side converter.

| Format family | Proven library (others) | How it works / notes |
|---|---|---|
| **Word `.docx`** | **docx-preview** (high fidelity) · **mammoth.js** (clean semantic HTML) | docx is zipped OOXML; the lib parses the XML → HTML/CSS. mammoth = simpler/semantic; docx-preview = closer to Word layout. |
| **Excel/CSV `.xlsx/.xls/.csv`** | **SheetJS (xlsx)** | Reads nearly every spreadsheet format; emit an HTML table (or a grid lib like jspreadsheet for a spreadsheet look). |
| **PowerPoint `.pptx`** | **deck-ir** (pure JS, 2026: jszip + fast-xml-parser, one HTML/SVG fragment per slide) · pptxviewjs · pptx-browser | Hardest family. deck-ir handles shapes, fills, text, images, theme colors, groups/SmartArt. Static: animations/transitions/video ignored; charts/tables w/o a cached drawing = placeholder; fonts not embedded (CJK needs fonts present). For pixel-perfect, the heavy path is a **LibreOffice headless** convert to PDF, then Tier-1 PDF. |
| **Markdown `.md`** | **markdown-it** · marked | Parse → HTML; pair with a highlighter for code fences. |
| **Code / logs** | **highlight.js** · Prism | Syntax-highlight any source file as text. |
| **E-books `.epub`** | **epub.js** | epub is zipped XHTML; the lib paginates/reflows it. **`.cbz/.cbr` comics** = a zip of images → unzip + show. |
| **3D / CAD** | **Online3DViewer** (bundles three.js + loaders) · model-viewer (glTF only) | Online3DViewer is the universal one: OBJ, STL, PLY, glTF/GLB, 3DS, FBX, DAE, OFF, 3MF, and CAD — STEP/IGES, BREP, IFC, FCStd, 3DM. three.js alone covers glTF/OBJ/STL/FBX with per-format loaders. |
| **TIFF (multi-page)** | **UTIF.js** (Photopea) | Decodes TIFF to a canvas; handles multi-page. |
| **DICOM (medical)** | **cornerstone.js** · dicom.ts | Windowing/zoom; overkill for most kiosks but proves "any format." |
| **RAW / HEIC** | **libraw-wasm** (RAW) · **heic2any** / libde265 (HEIC) | Heaviest; WASM decoders. Only if a use-case needs camera-native files. |

---

## The giant-image lane — deep zoom (the Picture World Maker method)

The one image case Tier 1 can't do: a **huge** picture. A browser — especially a phone — can't load
a 50,000-px panorama, a gigapixel scan, or a giant blueprint into an `<img>`; it runs out of memory
or crawls. The family's **Picture World Maker** already solved this, and the pieces drop straight in
because the box's map viewer is already **Leaflet over tiled imagery**.

**The method:** turn the flat picture into a **tile pyramid** once, then let the slippy-map viewer
pan/zoom it — same as a map, no reprojection needed (a flat picture is just placed at 1 px = N
metres, axis-aligned, so every 256×256 tile at every zoom is a scaled patch of the picture).

**Proven engines (both reusable as-is, offline):**
- **The photo tiler** (`PWM_PHOTO_TILER.py`) — **Pillow + stdlib sqlite only.** Builds the pyramid
  top-down, keeping **reduced copies per zoom and releasing the big ones** as it descends (so a
  gigapixel source doesn't blow memory); tiles fully inside the picture are **JPEG q85**, edge tiles
  are **PNG with transparency** (TPKX "MIXED"); LANCZOS resample. Measured ~**35k tiles from a
  50,000-px panorama in ~50 s**. Emits progress; cancellable.
- **The converter** (`MBTiles_to_TPKX_v0_3_0.py`) — **stdlib only**, turns that MBTiles into a
  proven **Compact Cache V2 `.tpkx`** (bundle bytes identical to the accepted mb2tpkx output; tiles
  never recompressed, TMS rows flipped to Esri rows). Optional — Leaflet can read the MBTiles tiles
  directly too; TPKX is the path if you want the exact single-file package the map already serves.
- **The serving side is already built** — the appliance's map server reads a `.tpkx` (Compact Cache
  V2) by direct byte-seek and hands tiles to Leaflet. A tiled picture is just another tile source at
  `/m/<slug>/tiles/{z}/{x}/{y}`.

**Two coordinate choices (fork at prototype time):**
- **Reuse the Mercator/TPKX map path** (what PWM does) — zero new viewer code, the picture rides the
  exact pipeline the map uses. Proven.
- **`L.CRS.Simple`** — Leaflet's non-geographic mode using plain image pixel coordinates. Cleaner for
  a *pure image* (no fake lat/lon), same pyramid, less Mercator math. The simplification if the
  picture is never meant to be a "world."

**Carry over the upload-hardening** (`prepare_picture`): EXIF-**upright** (phone portraits stored
sideways), **16-bit/float stretched** to normal brightness (else they render white), **transparency
→ white** (else black). It matters wherever Pillow does the decode (the tiled path), and makes the
engine robust to whatever file a user actually drops in.

**What this unlocks for the kiosk:** deep-zoomable **blueprints, floor plans, site maps, large
scanned documents, posters, gigapixel photos, exhibit art, offline area maps** — pan and zoom
smoothly on any phone, nothing installed, built on the box in about a minute.

## The switchboard architecture

One local HTML page is the whole engine:
1. **Identify the file** — by extension first, confirmed by **magic bytes** (file signature) when it
   matters (e.g. a `.dat` that's really a JPEG; OOXML/zip all start `PK`).
2. **Route to a viewer** — Tier-1 formats go straight into an `<img>` / `<embed>`(PDF) / `<video>` /
   `<audio>` / iframe; Tier-2 formats lazy-load their one library and render into a container.
3. **Lazy-load libraries** — only pull the library a given file needs, so the page stays light and a
   box that only ever shows PDFs never loads the 3D stack.
4. **Degrade honestly** — unknown/unsupported type → offer the raw file + a plain "can't preview
   this type" rather than a broken frame.

A manifest (a small JSON the box generates from its content folder) can drive a gallery/menu:
title, thumbnail, type, path — so the kiosk has a browsable index, not just direct links.

---

## Proven precedents (don't reinvent the frame)

- **ViewerJS** (cozy/ViewerJS, kogmbh) — self-contained, **offline** viewer bundling PDF.js +
  ODF support into one drop-in. The clearest "universal-ish offline viewer in a page" precedent.
- **Online3DViewer** (OpenDataBIM/Online3DViewer) — the universal 3D/CAD viewer, fully client-side.
- **dbrant/fileviewer, boothy91/FileViewer, anyview** — community "view many formats in the browser"
  projects to mine for the dispatcher pattern and format lists.
- Commercial full-suite viewers (Apryse/WebViewer, Nutrient/PSPDFKit, Syncfusion) prove the ceiling
  (near-perfect Office rendering) but are licensed — noted as the "if fidelity must be perfect"
  fallback, not the open path.

---

## The broadcaster fit (ties to the proven network)

In broadcaster mode the box is just the content engine on static **192.168.137.1** (dead-end
gateway = airgapped), the travel router is the antenna, phones join and hit the switchboard page.
The phone renders; the box serves the page, the per-format libraries, and the files. So:
- The **WebView2 runtime question disappears** for pure broadcasting (no local screen needed) — the
  box only needs to serve files. WebView2 matters when the box *also* shows on its own screen.
- Tier-1 coverage ≈ the same on phones (their browsers render images/PDF/video/audio/HTML).
- Tier-2 libraries run in the phone's browser, served from the box — no install on the phone.

---

## Open questions to settle at prototype time

- **Target shape first:** prototype the **broadcaster** switchboard (phone renders) or the
  **local-viewer** WebView2 host (box screen)? They share the switchboard page; they differ in the
  runtime/serving layer.
- **Format set for v1:** start with Tier 1 + the three everyday Tier-2 (docx, xlsx, pptx) — that
  covers ~everything an office/kiosk hands around — and add exotic families on demand.
- **Serving layer:** reuse the same tiny Python HTTP server pattern already proven for the map
  (serve a folder on `0.0.0.0:<port>`), with the switchboard as its index.
- **Content manifest:** auto-scan a drop-folder → JSON index (title/type/thumb/path) for the menu.
- **Fidelity line:** where "good enough" (mammoth/deck-ir) is accepted vs where a LibreOffice-headless
  → PDF step is worth it for exact Office layout.
- **Giant-image coordinates:** reuse the Mercator/TPKX map path (zero new viewer code) or
  `L.CRS.Simple` image-pixel tiles (cleaner for a pure image). Decide per the picture's purpose.

---

## Sources

- [WebView2 — working with local content](https://learn.microsoft.com/microsoft-edge/webview2/concepts/working-with-local-content) · [SetVirtualHostNameToFolderMapping](https://learn.microsoft.com/en-us/dotnet/api/microsoft.web.webview2.core.corewebview2.setvirtualhostnametofoldermapping) · [Evergreen vs Fixed Version](https://learn.microsoft.com/microsoft-edge/webview2/concepts/evergreen-vs-fixed-version) · [distribution](https://learn.microsoft.com/microsoft-edge/webview2/concepts/distribution)
- [MDN — Image file type and format guide](https://developer.mozilla.org/docs/Web/Media/Guides/Formats/Image_types)
- [SheetJS (xlsx)](https://sheetjs.com/) · [mammoth.js](https://github.com/mwilliamson/mammoth.js) · [docx-preview](https://github.com/VolodymyrBaydalka/docxjs)
- [deck-ir (pure-JS pptx→HTML)](https://dev.to/darksun113/render-powerpoint-pptx-to-html-in-pure-javascript-no-libreoffice-no-headless-browser-2921) · [pptxviewjs](https://github.com/gptsci/pptxviewjs) · [pptx-browser](https://www.jsdelivr.com/package/npm/pptx-browser)
- [epub.js](https://github.com/futurepress/epub.js) · [markdown-it](https://github.com/markdown-it/markdown-it) · [highlight.js](https://highlightjs.org/)
- [Online3DViewer](https://github.com/OpenDataBIM/Online3DViewer) · [model-viewer](https://modelviewer.dev/)
- [UTIF.js (TIFF)](https://github.com/photopea/UTIF.js) · [cornerstone.js (DICOM)](https://github.com/cornerstonejs/cornerstone) · [dicom.ts](https://www.npmjs.com/package/dicom.ts)
- [ViewerJS (offline PDF+ODF)](https://github.com/cozy/ViewerJS) · [dbrant/fileviewer](https://github.com/dbrant/fileviewer) · [a survey of HTML office/PDF viewers](https://odys-z.github.io/notes/topics/doc-viewer.html)
