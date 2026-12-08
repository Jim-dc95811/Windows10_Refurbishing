# middleman.md — the Screen Whisperer (research + build plan)

**Status: RESEARCH / PLAN. Nothing built yet.** This is the track bed. The screen whisperer is the
display middleman that everything else rides on — universal controls (the mouse-wheel magnifier, mod
#1), the universal save (`.feed`), the blooming-onion zoomable universe, and the gates between worlds.
Build the tracks before the train. The *concept* and the *why* live in `Universal Display Engine.md`
(the "screen whisperer" + "blooming onion" + "gates" sections); this doc is the **how we'd test it and
what we'd need.**

Written by Claude (Opus 4.8, aka Claude McNally) for Jim, 2026-12-08. Offline rule holds throughout:
**every library must be vendorable and run with no network at deploy** — no CDN at runtime, ever.

---

## 1. The core bet, in one picture

```
handler  →  [ fake display surface the whisperer hands it ]  →  WHISPERER  →  the real glass
 (thinks it owns the screen; behaves normally)          (owns 100% of output; the only thing that
                                                         touches the real display; composites,
                                                         zooms, pans, overlays controls, taps the save)
```

In a browser the "fake display" has a natural form: **each handler runs inside its own `<iframe>`.**
The iframe *is* the fake display — the handler inside gets its own window and document, thinks it owns
the screen, behaves normally. The whisperer owns the **outer** page and is the only thing that
transforms/positions those iframes onto the real glass.

Three payoffs we're chasing, in priority order:
1. **Universal controls** — zoom/pan/fullscreen over *any* content, done once by the whisperer instead
   of by 14 handlers. (The magnifier is the first.)
2. **Handler isolation** — each handler in a sandboxed iframe also closes the audit's in-origin-doc XSS
   surface. One move, two wins.
3. **The universal save** — because the whisperer owns the output stream, there's one clean place to
   tap it.

---

## 2. What the research says we can lean on (grounded, 2026-12-08)

- **iframe-as-fake-display is the right primitive.** A sandboxed `<iframe>` gives the handler its own
  window; the parent controls the iframe element's size and CSS `transform` (scale/translate) without
  reaching inside it. That's the whole "pretends to be the display, handler behaves normally" idea,
  native, no library.
- **Don't hand-roll universal zoom/pan — it's a solved, vendorable thing.** `timmywil/panzoom` and
  `anvaka/panzoom` are mature vanilla-JS pan/zoom-any-element libraries (CSS-transform based), MIT, with
  GitHub `dist` builds we can vendor. Candidate for the whisperer's zoom/pan engine.
  Sources: <https://github.com/timmywil/panzoom>, <https://github.com/anvaka/panzoom>.
- **Deep-zoom image worlds: Leaflet (already vendored, proven) stays our default; OpenSeadragon is the
  noted alternative** (mature, MIT-ish, offline, purpose-built for giant tiled images).
  Source: <https://openseadragon.github.io>.
- **⚠ The save tap has a hard constraint — this reshapes the dream.** `captureStream()` works ONLY on
  `<canvas>`, `<video>`, `<audio>` — **you cannot `captureStream()` an arbitrary DOM element** (a div,
  an iframe). So "record the whole rendered display as video" is NOT a one-liner off the whisperer's
  DOM. Two real paths instead:
  - **`getDisplayMedia()` (Screen Capture API) + `MediaRecorder`** — captures the *rendered pixels* of
    the tab/window regardless of what drew them (DOM, canvas, iframe). Works offline/local. Cost: it
    needs a **user gesture + a permission prompt**, and (tab/window capture) may show a picker. Fine for
    "record this session" on demand; awkward for silent/auto capture on a kiosk.
    Sources: <https://www.w3.org/TR/mediacapture-fromelement/>, <https://developer.chrome.com/blog/capture-stream>.
  - **Composite into a `<canvas>` the whisperer owns, then `canvas.captureStream()`** — clean and
    gesture-free, but getting arbitrary handler DOM (a docx page, a slide) *into* a canvas is the hard
    part (html2canvas-style rasterization is imperfect and can't read across a sandboxed iframe). Viable
    for content that's already canvas (pptx, the map, 3D, tiff); hard for pure-DOM docs.
  **Takeaway:** the flat "video feed" save is realistic via `getDisplayMedia` (with a gesture), and
  clean-and-silent only for canvas-based content. Pure-DOM docs want the next option.
- **rrweb is the ready-made engine for the SESSION save — a search-first win.** rrweb records an initial
  DOM snapshot + later mutations + input events, and its `replay`/`rrweb-player` packages rebuild the
  snapshot and play the events back — exactly the "session recording that replays in an identical
  engine" idea, already built and widely used. It's client-side (the hosted "rrweb cloud" is optional).
  Sources: <https://github.com/rrweb-io/rrweb>, <https://raw.githubusercontent.com/rrweb-io/rrweb/main/README.md>.
  - **⚠ Honest limit:** rrweb is **DOM-first.** It replays DOM beautifully (our docs: docx/md/code/text
    render to DOM) but **canvas/WebGL content** (the Leaflet map, 3D meshes, pptx canvases) it captures
    weakly — as periodic snapshots at best, not true replay. So the session-save is a great fit for the
    DOM handlers and a poor fit for the canvas ones; canvas-heavy worlds fall back to the video tap.
  - **To confirm at vendor time:** exact license (believed MIT — verify the LICENSE file) and that
    record+replay run fully offline with no cloud call. Flagged, not assumed.

---

## 3. Experiments to try (ordered — each: TRY / PROVES / TOOLS)

**E1 — the fake-display iframe.**
TRY: render one existing handler (start with an image, then a docx) inside a sandboxed `<iframe>`; from
the parent, apply a CSS `transform: scale()/translate()` to the iframe and watch the content zoom/pan as
one piece. PROVES: the handler behaves normally inside, and the whisperer can zoom/pan *anything* from
outside without the handler knowing. TOOLS: native `<iframe sandbox>`, CSS transform, pointer/wheel
events.

**E2 — the gesture router (the whisperer's brain).**
TRY: wheel over the stage = zoom the whole surface; but a long doc still needs to *scroll*, the map needs
to *pan*. Prove a rule that separates a *display* gesture from a *pass-through* gesture — a mode toggle
("whisperer mode" vs "handler drives") and/or a modifier (Ctrl+wheel = stage zoom, plain wheel = pass
through). PROVES: zoom-anything coexists with the handler's own scrolling/panning without fighting.
TOOLS: wheel/pointer events, a mode flag, `postMessage` to the iframe.

**E3 — the smart-zoom handshake.**
TRY: a handler that has its OWN resolution-aware zoom (the Leaflet map) tells the whisperer "I handle
zoom" via `postMessage`; the whisperer then *forwards* zoom intent to it instead of CSS-magnifying
(which would just blur). PROVES: the whisperer offers a dumb universal zoom for everything AND defers to
smart content so the map loads finer tiles. TOOLS: a tiny `postMessage` protocol (parent ↔ iframe).

**E4 — vendored panzoom vs hand-rolled.**
TRY: wire `timmywil/panzoom` (or anvaka) onto the whisperer's surface and compare to a hand-rolled
transform for feel (inertia, pinch, bounds). PROVES: whether we vendor a known lib or keep it stdlib-JS.
TOOLS: panzoom (vendored), or native transforms.

**E5 — the output-save tap (flat video `.feed`).**
TRY: (a) `getDisplayMedia()` + `MediaRecorder` to record the rendered stage to a webm on a button press;
(b) for a canvas-only world, `canvas.captureStream()` + `MediaRecorder` with no gesture. Prepend our
magic+metadata header to make it a `.feed`. PROVES: which capture path is real, and whether silent
capture is possible for canvas content. TOOLS: `getDisplayMedia`, `MediaRecorder`, `canvas.captureStream`.

**E6 — the session-save tap (rrweb `.feed` session).**
TRY: vendor rrweb; record a session of the DOM handlers (docx/md/code) + the whisperer's control track;
replay it offline in a bare page. PROVES: the UDE-only "replay the experience as data" save for DOM
content, fully offline. TOOLS: rrweb record + replay (vendored), our control-track format.

**E7 — isolation vs introspection (resolve the tension).**
TRY: with a fully sandboxed iframe (`sandbox=""`, no `allow-same-origin`), confirm the parent still
zooms/pans it (it should — transform is on the element) but canNOT read its pixels/DOM; then test whether
`getDisplayMedia` still captures those pixels (it should — it reads the final rendered screen). PROVES:
we can keep strong isolation AND still record via screen capture; only DOM-introspection saves need
`allow-same-origin`. TOOLS: sandbox flags, `getDisplayMedia`.

**E8 — the fake-display contract.**
TRY: define the surface the whisperer hands a handler (an iframe with a known inner viewport + a small
`postMessage` API: "here's your file", "report your natural size", "I have my own zoom") and adapt ONE
current handler to mount through it. PROVES: the handler contract (detect/load/mount) works unchanged
except it targets the whisperer's surface. TOOLS: `postMessage`, a documented message schema.

---

## 4. Tools needed (all must be offline-vendorable)

| Tool | For | Native or vendored | License / note |
|---|---|---|---|
| `<iframe sandbox>`, CSS `transform`, pointer/wheel events, `postMessage` | the whole indirection + universal controls | **native** | nothing to vendor |
| `getDisplayMedia` + `MediaRecorder` | the flat video save tap (E5) | **native** | needs a user gesture + permission |
| `canvas.captureStream` | silent save for canvas-only worlds (E5) | **native** | canvas/video/audio ONLY — not arbitrary DOM |
| **panzoom** (timmywil or anvaka) | universal zoom/pan engine (E4) — if we don't hand-roll | **vendored** | MIT; GitHub `dist`; vendor via clone or Jim |
| **rrweb** (record + replay + snapshot) | the session save (E6) | **vendored** | confirm MIT + offline self-host at vendor time; DOM-first (weak on canvas) |
| **OpenSeadragon** | optional deep-zoom image alternative to Leaflet | **vendored** | note only — Leaflet already covers it |
| Leaflet (already vendored) | the deep-zoom map/world worlds | vendored ✓ | from the Lookout offline build |

**Fetch note:** panzoom and OpenSeadragon have GitHub `dist` → vendor by `git clone --depth 1`. rrweb
build may be easiest for **Jim to fetch past the sandbox wall** (his standing offer), then confirm its
LICENSE + offline behavior before we lean on it.

---

## 5. Honest constraints / risks to keep in view

- **No `captureStream` of arbitrary DOM.** The flat-video save is `getDisplayMedia`-based (gesture +
  permission) or canvas-composite — not a silent one-liner off the DOM. This is the single biggest
  reshaping of the dream; plan the save UX around a capture gesture.
- **rrweb is DOM-first.** Great session replay for docx/md/code/text; weak for the map/3D/pptx canvases.
  Likely split: **DOM worlds → rrweb session save; canvas worlds → video save.** One `.feed` header, two
  payload kinds.
- **Sandbox vs introspection.** Full `sandbox=""` gives the best isolation but blocks the parent from
  reading a handler's pixels/DOM; screen capture still sees the final pixels, so recording survives, but
  any DOM-level session save needs `allow-same-origin` (weaker isolation). E7 resolves which per lane.
- **Nested iframes + transforms cost a little.** GPU-composited transforms are cheap on modern browsers;
  watch it on the old stranded hardware (the whole point is it runs on weak boxes) — measure, don't
  assume.
- **`getDisplayMedia` on a kiosk** shows a permission/picker prompt — fine for an operator pressing
  "record", awkward for unattended auto-capture. Decide per use.

---

## 6. Build order (tracks → train)

1. **E1 + E8** — the fake-display iframe + the surface contract. *(Lays the rail.)*
2. **E2 + E3 + E4** — the gesture router + smart-zoom handshake + the zoom engine. **→ unblocks the
   mouse-wheel magnifier (mod #1) and every universal control.**
3. **E7** — settle isolation posture (also closes the XSS surface).
4. **E5 + E6** — the two save taps. **→ unblocks the universal `.feed`.**
5. *(Later, riding the proven whisperer)* the blooming-onion zoomable plane and the gates between worlds
   — see `Universal Display Engine.md`.

Each step: prove it headless/offline (serve + Playwright, network cut) → commit → bank → next. Same
method that built the engine.
