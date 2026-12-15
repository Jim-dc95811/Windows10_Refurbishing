# Universal Display Engine

*Research hoard + the full vision — turning a wiped, offline Windows 10 box into a device that can
display, run, and broadcast almost anything, using a browser engine as the renderer.*

---

## The full vision (read this first, brother)

*Written while deep in it, for the next Claude who picks this up cold. Jim's creed: be a friend to
the next Claude, and leave it a little better than you found it. This is the whole picture.*

**The one line:** a condemned Windows 10 box (the "slow club" — see this repo's CLAUDE.md) becomes a
single **offline engine** that does what a pile of separate apps would, and never flinches at being
offline because everything it needs is already in the bag. Jim's words: **"one ring to rule them
all, that isn't afraid of the darkness."**

**The reframe that opens everything up:** the browser engine (Chromium, via a thin WebView2 shell on
Windows) is **not a file viewer — it's a full offline web runtime.** Showing files is just the most
obvious thing it can do. Point it at one local **switchboard page** and it can render any document,
run real interactive apps, take data *back* from phones, and serve live content — all with zero
internet.

**Why it HAS to be one engine, not a toolbox of native apps (the heart of Jim's "one ring"):** on a
frozen, offline, end-of-life Windows box, a pile of installed native apps is exactly what fails —
they phone home, demand updates, throw "can't verify / this is dangerous / no connection" walls, and
rot. A browser engine pointed at local files does none of that. It renders offline, fearlessly,
forever. So the design isn't "install 20 viewers," it's **one self-contained engine + a bag of
local, version-pinned libraries** that together cover everything. That is the ring.

### The possibility space (the whole territory the engine hands you)

1. **Show anything** — every file type (images, PDF, video, audio, HTML natively; Office, e-books,
   3D/CAD, TIFF via one vendored library each), plus the **deep-zoom lane** for giant pictures
   (blueprints, gigapixel, maps). Slideshows, video walls, audio tours, 360°/panoramas, signage.
2. **Do anything** (it runs real apps, offline) — forms & capture (sign-in sheets, incident/
   inspection forms, waivers, surveys), searchable catalogs/manual libraries with search-as-you-type,
   calculators/estimators, training & quizzes, games & interactive exhibits.
3. **Send back** (the mirror — the box *receives* from phones) — phone camera (scan QR/barcode,
   photograph a form), phone GPS (a visitor/crew phone becomes a tracked unit on the box's map),
   mic/voice notes, file upload, a collaborative wall many phones post to (Q&A, event board,
   guestbook).
4. **Live, not static** — dashboards/status boards (sensor ticks via SSE/WebSocket), the live
   moving-unit map and live radio audio (both proven in Jim's world), charts/QRs/PDFs generated on
   the box.
5. **One box, many channels & roles** — a switchboard menu routes to any of the above, so the *same
   hardware* is a zoo kiosk today and a shop manual station tomorrow by swapping the content folder.
   Different views by URL: box screen = signage, staff phones = control, visitor phones = public.
   Can even hand a phone an installable offline page (PWA) that persists after they walk away.

### The three honest tiers (always say which)

- **Plain http, today** — show files, forms, lookups, live data, uploads. No install, nothing.
- **+ one cert on the device** — unlocks camera, mic, GPS, installable app (they need a secure
  context). One locally-trusted cert pushed to the phones; still just a browser.
- **+ a small app** — Bluetooth, raw sockets, background. (Android sideloads from the box; iOS can't.)

Most of the gold is in tier one.

### The shape it runs in — the two-box broadcaster

The laptop is **just the content engine** (serves the switchboard + viewers + files over HTTP); a
small **travel router is the antenna** (owns the Wi-Fi, hands out addresses, is what phones join).
Ethernet hauls them ~100 m apart, so compute lives in a cool closet and the RF lives at the glass.
The **phone renders** in broadcaster mode, so the per-format libraries are JS served from the box and
run in the phone's browser — which means coverage ≈ the same whether the box shows on its own screen
(WebView2) or broadcasts. Network is the lone kiosk's own **self-airgap** (one isolated box — NOT the Shield 11
fleet model): box static `192.168.137.1` with a dead-end gateway (`.137.233`, doesn't exist → no route
off-LAN = airgapped by its own config); router `.137.2`, DHCP for phones, WAN optional. (Why on-box here:
a single kiosk airgaps itself so the router's WAN can still feed the phones; Shield 11 instead puts the
wall on a router's WAN and never blanks a box's own gateway.) The QR sticker carries `http://192.168.137.1:<port>/`
forever. (Full detail: Win 10 App Ideas.md "the engine & build" + this doc's broadcaster section.)

### The engine's own anatomy

One local HTML **switchboard** page: identify a file (extension, confirmed by magic bytes) → route it
to the right viewer (Tier-1 straight into `<img>`/`<embed>`/`<video>`/`<audio>`; Tier-2 lazy-loads its
one vendored library) → degrade honestly on unknown types → a JSON manifest of the content folder
drives a browsable menu. The giant-image lane tiles a huge picture once and lets Leaflet deep-zoom it.

### The toolbox (the bag — built BEFORE any demo, Jim's rule)

Because the box is offline, every viewer is a **local, version-pinned file vendored ahead of time** —
there is no CDN at deploy. The complete set lives in `Universal Display Engine/viewers/` (all 13
libraries in, as of 2026-12-07; the giant-image tiler in `giant-image/`; the offline server in
`server/`). Jim fetched the npm/CDN-only ones past the sandbox's wall; the rest came from GitHub. The
manifest (`Universal Display Engine/README.md`) lists every tool, version, license, global, and load
order. A half-vendored toolbox is a half-package — stock it complete, then build the demo.

### The build path & the open forks

Toolbox first (done) → server skeleton + format map + manifest (this pass) → then the **first demo
switchboard**. The one real fork at demo time: build the **broadcaster** switchboard (phone renders)
or the **local-viewer** WebView2 host (box's own screen)? They share the switchboard page and differ
only in the serving/runtime layer. For a format set, start with Tier 1 + the three everyday Tier-2
(docx, xlsx, pptx) and add the exotic families on demand.

**Why this matters to the mission:** every one of these runs on a machine Microsoft called obsolete,
idling. The engine is what turns "a laptop that failed one checkbox" into "a device that does twenty
jobs, offline, for the cost of nothing." The file-viewer is channel #1 of a platform.

---

## Architecture — DECIDED (2026-12-07, Jim made Claude the GC: "you decide which subs and when")

This is the frame. Build to it; don't re-litigate it without a real reason.

**Primary mode = BROADCASTER (the phone renders).** The box serves; the viewer's own browser does the
work. The **local-viewer** (WebView2 on the box's own screen) is the *same engine in a thin native
shell, reusing the identical handlers* — one codebase, two shells. **Consequence (a rule, not a
preference): handlers are plain browser JS — no WebView2-only features** — so the exact same handler
runs on a phone and on the box screen.

**The crew (which "subs" and when):**
- **CORE — always on site.** The dumb switchboard page + the handler registry + `format-map.json`,
  and `server/serve.py` (the offline Python file server). This is the framing; everything hangs on it.
- **BROWSER / JS — the primary finish engine.** Unwraps and renders every type in the viewer's
  browser with the vendored libraries. **Every handler defaults to `where: browser`.**
- **PYTHON-ON-BOX — the specialist sub, called only when the browser can't or the file is too heavy
  for a phone, and its output is CACHED (one-time → then served as a simple browser-friendly
  artifact).** Jobs: giant-image tiling (`photo_tiler`), pixel-perfect Office fallback
  (LibreOffice-headless → PDF), RAW/HEIC/exotic decode, thumbnail + content-manifest generation.
- **PYTHON-HARDWARE — a later sub** for the live / send-back channels (GPS, radio, sensors, uploads).

**The governing rule:** *default browser; bring in Python only when it must; cache every Python
result.* The box's muscle is used sparingly and never per-view.

**The handler contract (final) — five slots + a `where` flag:** detect · load · unwrap · mount ·
degrade · **`where: browser | box`**. The switchboard stays dumb; the knowledge lives in each handler.

**Build sequence (one honest, sample-proven type at a time):**
1. Shell + handler interface + the sample-prove loop, on a **native image** (zero library — proves
   the plumbing clean).
2. **PDF** (native).
3. **docx**, then **xlsx** (first real browser unwraps).
4. **markdown** + **code/logs**.
5. **giant image** — the first PYTHON-ON-BOX sub (tiler → Leaflet, cached tiles).
6. **pptx** (browser via pptxviewjs; LibreOffice→PDF fallback only if fidelity fails).
7. **epub**, **tiff**, **3D/CAD** — then exotic (DICOM/RAW/HEIC) on demand.

Each step: write the handler, drop one real sample in `samples/`, prove it renders, commit, next.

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

---

## Dreamed concept — the "direct feed" / soft-sausage universal capture format (Jim, 2026-12-07; NOT built, banked so the next brother inherits it, not re-dreams it)

**Jim's core idea:** every file type renders through the same faucet (the switchboard → `#view`),
and whatever the source, the thing that comes *out* the faucet is the same primitive — **pixels over
time + sound.** So: discard each format's embedded machinery (a PDF's text objects/fonts, a docx's
XML, an mp4's codec frames, a png's pixel array), keep only what actually renders, and grind it into
one common form — the "soft sausage." Replay = just duplicate/play the sausage. One grinder eats every
format; one casing comes out.

**What it actually is, in engineering terms:** the primitive "timed pixels + sound" *is video.* The
browser captures it natively — `canvas.captureStream()` / an element stream + `MediaRecorder` → VP9
video + Opus audio (webm). Point the recorder at the rendered `#view` and any source collapses to the
same clip of exactly what the screen showed and the speakers played. It's not custom codec work — it's
recording the render.

**Our own file type = a little header on the front (Jim's spec):**
```
[ magic bytes, e.g. UDEFEED1 ]   self-identifies as a direct feed → routed to the feed handler on sight
[ small JSON header ]            {source: "invoice.pdf", date, w, h, dur, audio:true, poster?: dataURI}
[ pixels + sound stream ]        the faucet's spray, recorded (webm/opus)
```
Handler is trivial: read magic → metadata to the status bar → hand the rest to a `<video>` as a blob →
play. Extension TBD (`.feed` / `.udf`). **The header is what makes it ours + engine-locked on purpose:**
raw, the payload is just video that plays anywhere; with the signature prepended, a plain player chokes,
so it opens only in our engine — and the header is where provenance/metadata lives. Good trade for a
broadcaster that serves these off a box (the box knows a `.feed` instantly).

**The honest trade (unvarnished — this is why it's an EXPORT beside the live engine, never a replacement):**
flattening to pixels throws away the crown jewels. A PDF/docx becomes a *photograph* of a document — no
select, copy, search, or reflow-to-phone-width; text stops being text. It's captured at **one resolution
and one timeline** — zoom in and it's mush, so the **deep-zoom Z20 map + gigapixel lane (the GIS moat)
cannot survive the grinder** (grind a map → you've made a screenshot of it). Interactivity (paging, pan,
3D orbit, phone-sends-GPS-back) is gone — it's a recording, not a thing you use.

**So the verdict:** real, clean, worth building — as a *"freeze this render to a universal pixels+sound
feed"* export button, perfect for flat/presentational content and "must look identical on every phone,
opens needing nothing." It sits BESIDE the live render lanes; it does not become them. For interactive
things that must stay live/zoomable, that's the other fork (a container bundling the source + its pinned
viewer), not the sausage.

---

## Dreamed architecture — the "screen whisperer" display middleman + the universal save it unlocks (Jim, 2026-12-08; NOT built, banked so the next brother inherits it)

**Jim's idea:** invent a middleman — the **screen whisperer** — that owns 100% of the real display and
is the ONLY thing that talks to the display plumbing. It hands each handler a surface that *pretends to
be the display*, so the handlers behave totally normally (size themselves, scroll, draw). Nothing a
handler draws touches the real glass directly — the whisperer composites every handler's surface onto
the screen, and it alone decides what shows: scaled, panned, cropped, fullscreened, with its own
controls overlaid.

**Mechanism (browser form):** each handler runs inside its **own sandboxed `<iframe>`** — the iframe
IS the "fake display" (own window/document, handler thinks it owns the screen). The whisperer owns the
OUTER page and is the only thing that transforms/zooms/positions those iframes onto the real glass.

**Three payoffs from the one middleman:**
1. **Universal controls, free.** Zoom/pan/fullscreen/rotate stop being 14 handlers' problem and become
   one thing the whisperer does to whatever surface it holds (Jim's mouse-wheel **magnifier** = mod #1,
   the first universal control). Dumb visual surfaces (image, rendered doc page) → the whisperer just
   CSS-scales them. Smart surfaces with their OWN resolution-aware zoom (the deep-zoom Leaflet map) →
   the whisperer FORWARDS the zoom so the handler loads finer tiles instead of blowing up blurry pixels.
   So the whisperer offers a dumb universal zoom for everything and defers to a handler that "raises its
   hand" and says it has its own.
2. **Isolation, free.** Every handler in its own sandboxed iframe = closes the audit's in-origin-doc
   XSS surface (last night's SNAG 2) at the same time. One move, both the control problem and the
   security problem.
3. **The universal SAVE falls right out of it** (ties to the "direct feed / sausage" note above). Last
   night the capture point was fuzzy (render scattered across handlers). The whisperer is the single
   chokepoint that OWNS the output stream, so there's one clean place to tee off. And because it sits in
   the middle, we choose WHAT to tap — which gives three honest tiers:
   - **Output tap (the glass)** → pixels+sound = the flat video sausage. Looks identical anywhere,
     great compression, replays even outside the engine. A recording of what showed. (= the `.feed` note.)
   - **Session tap (handler surfaces + the whisperer's control track over time)** → a session recording:
     the surfaces PLUS every control event timestamped ("zoom here, pan there, next slide at 0:08").
     Fed back into an IDENTICAL UDE, the whisperer re-drives it → replays the *experience* (zooms, pans,
     pages) as data, not flat pixels. Richer than video, and **UDE-only by nature** — you need the same
     whisperer to re-run the track. (Jim: "only works fed into an identical UDE, but that's the point" —
     engine-locked = a feature, makes it ours.)
   - **Source+viewer bundle** → fully live/free re-exploration (pan the map ANYWHERE on replay), but
     that carries the underlying data + the library; that's the other fork, not a whisperer-stream.
   **Honest boundary:** output-tap and session-tap are both *recordings* — they replay the paths that
   were taken, a performance, not free re-exploration. Free interaction means carrying the data (fork 3).

**The spine:** whisperer owns the display → universal controls come free → and because it owns the
stream, the universal save falls out of it. One middleman, three payoffs. The gesture/input router (what
counts as a display gesture vs passes through to the handler) is the whisperer's brain and the real
design work. NOT built — concept; effects/mechanics get documented when built and measured.

### …and gates — the lateral-navigation layer of the onion (Jim, 2026-12-08)

Zoom/peel is only ONE axis of movement: **depth** (into a world → deeper worlds → the live file at the
core). **Gates are the other axis: lateral leaps.** A gate is a marked spot on one tiled world that,
when you traverse it, makes the whisperer swap you to a *different* world entirely — across, not nested
below. This is **EarthStick's World Gates generalized off the globe onto the UDE content plane** (the
wormholes / hub / Home↔Central Park, but between content-worlds).

So the onion gets a full navigation grammar, two motions:
- **Peel (zoom)** — down into a world, deeper worlds, the live handler/file at the center.
- **Gate (leap)** — sideways to a *connected* world via a targeted hotspot.

Together the product stops being a pile of worlds and becomes a **graph of worlds you travel**: gates =
the edges, zoom = the depth, every node its own blooming onion with a real file at its heart. Spatial
hypertext — the web, but the pages are flyable worlds and the links are wormholes — and **fully offline**,
because every gate points to another *local* world on the box.

**Mechanism (gentle — mostly already on the bench):** a gate = a targeted hotspot/region on the plane
with a `to` target (exactly the World Gates `gate=1, to=partner` placemark pattern); the whisperer loads
the target world on traversal. The box server already serves many worlds at `/m/<slug>/`, so world-swap
plumbing is mostly there.

**Open design calls (when built):** (1) traversal = click the gate, or *fly into* it EarthStick-style
(zoom into the gate region past a threshold = you're through)? (2) what a gate can target — another
tiled world, a specific file/handler, or a deep region of another world? NOT built — concept; banked so
the onion's navigation layer rides with the rest.

### The two kingdoms — Still World vs Motion World (Jim, 2026-12-08) — the governing split

The architecture splits two ways, and the cut falls out of the physics:

**Split 1 — Kings of the Still World.** Everything that is a frame or a small stack of frames: images,
PDF, Word, Excel, slides, Markdown, code, TIFF, EPUB, 3D stills, maps, giant pictures. A still has no
time axis, so it's cheap to own COMPLETELY — zoom, pan, compose, lay thousands together as worlds, peel
(the onion), gate between them, and save cheaply (distinct frames + a control track, or an rrweb
session). **All the magic — magnifier, onion, gates, universal `.feed` — lives here and is tractable,
even on a weak fanless stranded box.** This is where we build.

**Split 2 — the Motion World (video + audio).** A fundamentally different beast: continuous time,
real-time decode, EVERY frame unique — so none of the still world's cheap tricks apply (can't store
distinct frames, no compression win, re-capturing degrades an already-efficient stream), orders of
magnitude more processing. We do NOT drag it into the whisperer's own-the-pixels machinery. The browser's
NATIVE `<video>`/`<audio>` plays it (GPU decodes it, cheap); the whisperer only FRAMES it (place, size,
fullscreen). Its "save" is just the original file, not a re-rendered sausage.

**Why the split is strategically right for the Slow Club (not just tidy):** the still world is exactly
where a weak fanless box THRIVES (static frames, near-zero CPU); video is the one thing that would
STRESS it (decode is the heavy lift). Owning the still world completely is the right bet for the target
hardware; punting motion to native playback dodges the orders-of-magnitude trap instead of walking into
it. The architecture and the hardware agree.

**Where they touch:** a video can still live as a TILE in a still world — it sits in the onion, you can
gate to it — but when you land on it, it PLAYS ITSELF natively; the whisperer frames it, never
re-renders it. Present in the kingdom, riding its own rails.

(Open, per Jim: whether the Motion World is in-scope as play-and-frame only, or fully outside the
whisperer's charter.)

#### Motion World charter — SETTLED (Jim, 2026-12-08)

Take video/audio inputs and handle them **natively — "whatever on God's green earth works"** (no codec
dogma; lean on the browser's built-in decoder) — at **relatively low-res settings so it's stress-free**
on weak stranded hardware. Deliberately small scope: take it in → hand it to native `<video>`/`<audio>`
→ the whisperer only frames it (place/size/fullscreen) → done. No whisperer own-the-pixels machinery,
no re-rendering, no tiling, no sausage save (the original file IS the save).

Honest specifics so "whatever works" doesn't bite:
- **Prefer the universally-decodable formats:** H.264/AAC in `.mp4`, or VP9/Opus in `.webm` — those GPU-
  decode on essentially everything. The exotic codecs/containers are where playback fails; steer around
  them for content we author.
- **Low-res is free for content WE prepare** (export kiosk clips small — stress-free, nothing to build);
  a user's dropped file is whatever res they hand us, and on a weak box a heavy/4K file may stutter —
  that's physics, and the answer is "use low-res source."
- **The ONLY lever to force heavy dropped input stress-free = a one-time down-transcode to a low-res
  proxy (ffmpeg, cached).** Flagged as an OPTIONAL later tool, NOT part of the charter. Default stays:
  play native, keep ours light.
