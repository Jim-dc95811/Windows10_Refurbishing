# The Owned Canvas

*Architecture for the still-world pixel workbench and its dual-end viewer — the "sausage viewer"
grown teeth. GC blueprint, 2026-12-11.*

This is the framework for **owning the pixels**: capturing any still document down to pixels we
control, holding them in a surface we own 100%, and building edit tools on top. It is the
architecture layer; implementation phases are at the end. It extends the sausage / own-the-canvas
idea in `The Switchboard and the Sausage.md` and supersedes the "render anything with 13 vendored
libraries on the jewel" stance in `Universal Display Engine.md` for the edit-tools mission (see
§"How this sits with the UDE").

**Scope, fixed:** the **silent still world only** — pdf, docx, html, png, jpeg, and the rest of the
document/image families. **No motion.** Video/audio are too hard to recreate and are left to native
`<video>`/`<audio>` playback, framed but never owned (Jim, 2026-12-11). A still can be frozen to
pixels at the source; a video can't — that single fact is why the still world is ownable and the
motion world isn't.

**Why the closed loop is clean, not cynical (the framing):** this is a free, public tool for a real
mission — not a product. The "you-to-you" design below (our own format, our own viewer, no outside
standard) isn't about walling anyone out of a market; there's no market. It's about keeping a free
thing *simple*. Our hands are golden precisely because we're not selling anything.

**Honest scope — who actually uses this, and how little it takes (Jim, 2026-12-11).** Be clear-eyed
about the real user: for ~97% of people a reborn box is ordinary consumer web — video
(YouTube/TikTok), shopping Amazon, casual browsing — *not* a document workbench. That's by design,
not a miss: the everyday job is **safe browsing + native video** (motion played native, never owned),
and the Owned Canvas edit tools are a **bonus the few will love and the rest ignore at zero cost** —
so weight polish toward the browse path and keep the workbench lean. Deployment is nearly free too:
**most people already have a router**, so turning an ordinary-LAN Win10 into a royal takes **one
gateway intervention** — static IP, no (or dead-end) gateway, IPv6 off — and no new gear. Keep the
two halves distinct (don't conflate them): the gw-intervention is the **isolation** half (dead
simple); *getting back out there* still rides a **taster** (a Win11 on the same LAN, or, for a lone
box, the box's own browser-VM at VM-grade isolation). The real win was never power features — it's
**access restored**: the kid who gets his computer back.

---

## 1. The organizing idea (everything hangs on this one split)

> **The captured pixels are an immutable BASE. Every edit is a separate OVERLAY. A single
> COORDINATE SPACE is the bus between them.**

That one split is load-bearing, and it buys all four things we want at once:

- **Own anything** — capture collapses every input to the same primitive (pixels), so the base is
  format-blind.
- **Write every tool once** — tools speak *coordinates*, never *formats*, so a tool works on a jpeg
  and a 50,000-px map identically.
- **Safe by construction** — the jewel only ever holds *pixels + overlay data*; every hostile parser
  lives on the sacrificial box.
- **GIS tools for free** — put pixels in a coordinate space and measure / locate / layer / deep-zoom
  fall out of the GIS stack we already have.

The edit is never baked into the base. The base is never mutated. The overlay *is* the edit, and the
overlay *is* the save.

---

## 2. The stack (bottom to top)

```
6 · EXPORT        flatten → PNG/PDF  |  overlay-only (.json)  |  .feed (engine-locked package)
5 · TOOLS         plug-ins, all one shape: navigate · mark · measure · structure · find
4 · OVERLAY       the edit IS data — typed objects in doc-coords; command log = undo; this is the save
3 · OWNED CANVAS  BASE (immutable pixels) + OVERLAY, bound by ONE coordinate space; we composite 100%
2 · CANONICALIZE  the "format deciding": classify into a canvas class → Raster | Pyramid  (no Motion)
1 · CAPTURE       one rasterizer per input family → owned pixels   (the sausage is made here)
0 · INTAKE        pdf · docx · html · png · jpeg · … (the still world)
```

**Flow:** `capture → canonicalize → own → edit → export`. The layers are the parts that make each
arrow real.

### Layer 1 — Capture (the "ground level capture"; the sausage is made here)

One rasterizer per input family, all emitting the **same output primitive**: owned pixels + page
count + native resolution + source meta. Two kinds of input:

- **Already pixels** — png, jpeg, webp, gif, bmp, tiff, svg → decode, done. Capture is free.
- **Rendered, then captured** — pdf → page bitmaps; docx/xlsx/pptx/odf → office→PDF→raster; html/md/
  code/txt → headless render→raster.

**Where it runs: on the sacrificial box, once, cached.** The rasterizers are the only things that
touch a hostile file, and the recreation *is* the sanitization. The jewel receives nothing but owned
pixels — so there is no live DOM to scrape (the old middleman "can't `captureStream` arbitrary DOM"
wall simply doesn't apply) and no format parser on the jewel.

### Layer 2 — Canonicalize (the "format deciding")

The classifier turns a Capture into a **Document** = an ordered set of **Surfaces**, each one of
exactly **two canvas classes**:

- **Raster** — small/medium, held as one owned bitmap. (A photo, a single page.)
- **Pyramid** — big or multi-page → a tile pyramid, deep-zoomed on Leaflet. (A gigapixel scan, a
  40-page PDF, a map.)

Classified by pixel count / page count / file size. **Two classes, never more** — that cap is what
lets layers 3–6 be written once. No Motion class.

### Layer 3 — Owned Canvas (the "own the pixels" core)

The surface model: **BASE** (immutable captured pixels) + **OVERLAY** (mutable edit data), bound by
**one coordinate space**. Everything — a marker, a measurement, a crop box, a search hit — is
expressed in **document coordinates**, so it survives zoom/pan and renders identically on either
canvas class.

Renderer-agnostic by design, one model behind two renderers:
- **Raster surface** = base to a `<canvas>`/`<img>` + an overlay layer (SVG/canvas) on top.
- **Pyramid surface** = Leaflet tiles for the base + Leaflet layers for the overlay; the GIS stack
  hands us the coordinate space and deep-zoom for free.

The viewer **composites all of it** — base, overlay (z-ordered), and the live tool's handles. It owns
100% of the glass (the whisperer principle).

### Layer 4 — Overlay model (the data that IS the edit)

A typed set of objects, each a plain record in document coords: point, line/polyline, rect/crop,
text note, highlight/mask, measurement, freehand path, pin, layer group. Non-destructive always;
undo/redo is a **command log** over this model. **This model is also the save** (§Layer 6). It is
what makes the GIS tools fall out — measure is a polyline + a scale; coordinate readout reads the
coordinate space; layers are overlay groups toggled; crop is a rect that re-frames export; OCR search
is a text layer riding the surface whose hits are highlight objects.

### Layer 5 — Tools (a uniform plug-in system, not a pile)

Every tool is the **same plug-in shape**: activate, pointer handlers, the overlay objects it
creates/edits, its toolbar bit — registered against the Owned Canvas. Because a tool only ever
touches `(coordinate space + overlay model)`, it is written **once** and runs on both Raster and
Pyramid, on any input. Adding a tool never touches capture/canonicalize/canvas.

Five families (the GIS ones fall out of the coordinate space, not bolted on):
- **navigate** — pan / zoom / magnify (the whisperer's universal control; forwards zoom to a pyramid
  so it loads finer tiles instead of blurring)
- **mark** — arrow, box, freehand, text note, highlight
- **measure** — distance, area, coordinate readout ← *GIS, free*
- **structure** — crop/reframe, rotate/deskew, layer groups, redact-mask
- **find** — OCR text layer riding the surface → search → hits become highlights ← *GIS deep-zoom
  makes this usable on a huge page*

### Layer 6 — Export (close the loop; never needs the original)

Three honest outputs:
- **Flatten** → base+overlay composited to a new PNG/PDF (the "annotated copy" — identical anywhere,
  just pixels, safe). **This is the one door left open to the outside world.**
- **Overlay-only** (`.json`) → the edit data alone — tiny, re-openable over the same base; the
  non-destructive save.
- **`.feed`** → the engine-locked package: base pixels/tiles + overlay model + coordinate space + a
  magic header. Opens only in our viewer; carries provenance.

By export time the original file is already gone (sanitized away in capture).

---

## 3. The dual-end pair (producer ⇄ our format ⇄ consumer)

**The viewer is the consumer half of the pair, and it is deliberately dumb about formats.** It speaks
exactly **one input grammar** — our package (base pixels/tiles + coordinate space + overlay model) —
and it *is* the runtime that layers 3–6 live in. The box pre-digests every pdf/docx/html/jpeg into
that one package; the viewer never parses a real-world format in its life. It mounts the package and
runs the tools. That is *why* it is small.

```
PRODUCER (box)                        OUR FORMAT                    CONSUMER (viewer / jewel)
capture → canonicalize → package  ───────────────▶  mount → own → tools → export
   (all hostile parsing here,                         (no format parser; reads only our grammar;
    cached, sacrificial side)                          the lean runtime for the Owned Canvas)
```

### Why we hold both ends (co-optimization, not just lock-in)

Holding the producer **and** the consumer means the **boundary between them is ours to place wherever
it's cheapest**, and we move both to make each other best:

- **Push every hard thing to the box, once, cached** → the viewer stays trivial. The format ships
  *pre-tiled pyramids*, a *declared coordinate space*, a *page index*, a *poster thumbnail*, the *OCR
  text layer* — all computed on the sacrificial side. The viewer never computes; it reads.
- **Let the viewer's needs dictate the format** → the overlay schema is *exactly* the tool system's
  object types, nothing more. No "parse and hope," no standards committee, no version dance.
- **The boundary slides freely** → easier in the viewer, do it there; heavy, bake it into the format.
  Neither end is ever frozen, because we hold both.

### What "you-to-you" frees us from

A private contract between our own two halves: **no competitor on the wire to design around, no
license to clear, no spec to pass, no third-party format owner.** The format can be whatever serves
the viewer best and change whenever it wants, because the only two programs that read or write it
both ship from us, together. This is normally the one thing you *can't* have — producer and consumer
are usually different vendors conforming to a frozen standard, so every gain is negotiated and
backward-compatible. One pair holding both ends throws that whole tax out.

### The lock-in, named honestly (three wins)

- **A moat** — our package opens only in our viewer; a plain browser or PDF reader chokes on it.
  Engine-locked = ours, on purpose (same logic as the `.feed` header).
- **The simplifier** — one producer dialect, one consumer, **no format zoo on the jewel.**
- **A security win** — a viewer with exactly one known input grammar is the fortress's "ride herd on
  one format" ideal: the narrowest possible parser on the jewel.

### The two honest boundaries

- **The escape hatch** — because it's locked in, **flatten-export to PNG/PDF** is the deliberate door
  for anything that must open off our island. The owned package is the workbench; the flatten is what
  you hand the outside world.
- **The one internal contract** — producer version and viewer version stay in **lockstep**. Free,
  because they ship as a pair, never apart.

---

## 4. How this sits with the UDE

The UDE's beta stance was "render anything with ~13 vendored libraries, in the browser, on the
jewel." That worked (it's a proven beta, not scripture). The Owned Canvas **flips it**: instead of
the jewel carrying a library per format, **the box grinds everything to our ONE format and the viewer
consumes only that.** The UDE's machinery doesn't die — it *becomes the producer*: its viewers are
the grinder, its giant-image tiler already emits the Pyramid class. The jewel gets lean (one grammar,
no parsers); the hostile parsing moves to the sacrificial side where it belongs. Motion stays exactly
as the UDE already treats it — native playback, framed not owned.

---

## 5. The three decisions a GC pins before trades start

1. **Two canvas classes, never more** — Raster + Pyramid. Motion is out of the building. This is what
   lets layers 3–6 be written once.
2. **One overlay model, two renderers** — a tool targets `(coordinate space + overlay model)` and
   never knows which renderer it's on. The proof test is Phase 2.
3. **Capture runs on the sacrificial side, cached** — the jewel receives nothing but owned pixels.
   Security isn't a feature here; it's where a layer lives.

---

## 6. Build phases (framework first, then trades, in proving order)

- **P0 — the Owned Canvas core**: base + overlay + coordinate space, one renderer (Raster), on an
  image. The skeleton that holds pixels we own.
- **P1 — the tool plug-in system + 2–3 tools** (navigate/magnify + a mark tool). Proves a tool is
  write-once.
- **P2 — the Pyramid renderer** (Leaflet): run the *same P1 tools* on a gigapixel/multi-page surface.
  **The test that the architecture is real** — if a P1 tool runs here unchanged, the frame holds.
- **P3 — the capture lane**: png/jpeg (free) → pdf → docx/html rasterizers behind the canvas. Proves
  "own anything."
- **P4 — export** (flatten / overlay-json / .feed) + OCR-find.

Each step: prove it headless/offline (serve + Playwright, network cut) → commit → bank → next. Same
method that built the UDE.

---

## Open calls (settle at P-time, not now)

- Raster base: `<canvas>` vs `<img>`+SVG overlay — which composites cleaner and exports faster.
- Pyramid coord space: reuse the Mercator/TPKX map path (zero new viewer code) or `L.CRS.Simple`
  image-pixel tiles (cleaner for a pure picture). Decide per surface.
- Overlay schema v1 object set (start minimal: point/line/rect/text/highlight/measure).
- `.feed` header/extension (carry provenance; engine-locked by the signature).
- Where the viewer runs first — broadcaster (phone) or local WebView2 shell — noting handlers stay
  plain JS either way (the UDE rule).
