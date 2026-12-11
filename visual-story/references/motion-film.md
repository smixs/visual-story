# Motion Explainer Film: Scenes, Camera, Captions

An interactive motion film in the browser: a system or process unfolds across scenes on one large shared canvas, a camera flies between them, and a single-line caption states what is happening right now. A presenter clicks through scenes live, a viewer can drag the canvas or open the "full scheme" overview, and the exact same timeline exports frame-by-frame to MP4 ([video-export.md](video-export.md)).

## 1. Input & Timing Budget

Ask unresolved questions in one concise batch (recommended option first): showing mode (live click-through / autoplay / video), palette source (match product site), fictional vs. real data, code visibility ("image large, code small"), pilot scene, and target viewports.

### Runtime Budget & Speech Timing Math
Before writing scene code, allocate total duration using these empirical proportions:

| Narrative Phase | Share of Runtime | Job |
|---|---|---|
| **Hook** | `20%` | Establish the Bow & Arrow thesis and the primary stage object immediately. |
| **Tension / Context** | `15%` | Show the real bottleneck, constraint, or system state without fake drama. |
| **Mechanism** | `45%` | Demonstrate step-by-step how the system transforms state (the 5-Second Moment lives here). |
| **Proof & Synthesis** | `20%` | Deliver the Sinatra Test quantified proof and pull back to the full-scheme overview. |

- **Speech / caption timing formula:** For every beat with spoken narration or caption reading, compute minimum hold duration as:
  ```text
  beatSeconds = (wordCount / 2.2) + 0.4
  ```
  **Key point:** `2.2 words/sec` (~132 wpm) is comfortable visual-comprehension pace, and `+ 0.4s` guarantees the mandatory rest hold (`>= 0.3s` from [taste.md](taste.md)) so viewers finish reading before the camera moves.
  **Why:** Faster pacing forces the viewer to choose between reading the caption and watching the canvas, breaking visual comprehension.

### One Persistent Stage Object Rule
- **Step:** Anchor the core system to **one persistent stage object** (a pipeline chassis, a data packet, a memory timeline, or a router core) that physically transforms, expands, or routes across scenes rather than destroying and rebuilding unrelated layouts on every cut.
- **Why:** Spatial continuity reduces cognitive reset cost between scenes; the viewer spends attention on *what changed*, not on re-learning where things sit.

## 2. File Skeleton

```text
film/
├── index.html      # top bar, <svg> canvas, scene card, caption, bottom: scene list and scrubber
├── film.css        # site palette and fonts, overlays, phone layouts
├── kit.js          # primitives: el/txt, easing curves, K(), appear, draw, spring, flight, pill, doc
├── engine.js       # scene assembly, film and viewer cameras, captions, full-scheme map, keys
├── s-<group>.js    # 2–3 scenes per file; each pushes itself into window.FILM_SCENES
├── fonts/          # local woff2
└── deploy.sh       # build .dist and publish (→ publish.md)
```

Plain SVG and JS with no bundler: opens directly and reloads instantaneously during iteration.

## 3. A Scene Is a Pure Function of Time

```js
FILM_SCENES.push({
  n: 4, title: 'Scene title', dur: 38,
  origin: [10800, 0],                 // where the scene sits on the shared canvas
  bounds: [0, 0, 2800, 1600],         // its extent for the full-scheme map
  cam: [[0, 1400, 800, 1500], [12, 900, 700, 900]],   // [time, cx, cy, visible world height]
  caps: [[0.6, 'One-line caption'], [5.4, 'Step 2: …', 'CONST_IN_CODE = 8']],
  shakes: [[15.7, .3]],              // an "impact": time, strength
  build(g, S) { /* once: create elements, keep them in S */ },
  render(lt) { /* every frame: everything from lt, accumulate nothing */ },
});
```

- **Step:** In `render(lt)` compute every visual property strictly from local time `lt`: `K(lt, a, b, E.out)`, `appear(lt, a, b)`, `draw(path, k)`.
- **Key point:** Zero "already shown" flags, timers, or CSS animations inside a scene.
- **Why:** Scrubbing backward, pause, `0.25×` speed, deep-link URLs (`?s=6&t=40`), and deterministic frame-by-frame MP4 export all work automatically. One stateful scene breaks reverse scrubbing.
- **Performance:** Call `render` only for scenes whose `lt` changed; dim off-focus scenes to `8%` opacity. The full-scheme map renders every scene at its final state (`render(dur)`).

## 4. Camera

- Keys are `[t, cx, cy, h]`, where `h` is visible world height. Scale: `s = min(AH / h, SW / (h * 16/9))`, where `AH` subtracts top scene-card and bottom caption margins.
- Interpolate between keys with `(1 - cos(pi * x)) / 2`, and interpolate scale in **log space** — linear scale interpolation jerks visually at the end of a zoom-in.
- Automatic flight between scenes: insert a midpoint key pulled back to `h * 1.7 + distance * 0.25`, and shift the target scene's first key to `>= 1.6s` so the viewer sees the spatial path from A to B.
- Short moves (`< 3s`) use quartic `inOut`; long moves use sine `inOut`; use linear only for continuous fly-bys without braking.
- Compute UI margins inside camera framing so the caption never covers the subject; recompute margins when captions toggle.
- Impact shake is a deterministic decaying sum of sines over `0.6s` (no `Math.random()`, otherwise MP4 export frames jitter). Ambient handheld drift: `dx = 7*sin(.37*t) + 3*sin(.91*t + 2)`.
- Viewer camera on top of film camera: drag to pan, wheel/pinch to zoom, `100%` or double-click returns to film camera. Always start drag from the current blended camera (`1 - exp(-dt * 12)` smoothing) so the frame never jumps on grab.

## 5. Motion Primitives

| What | How | Why |
|---|---|---|
| Object enters | Scale from `0.9` + opacity `0 -> 1`, slight overshoot `back(1.7)`; enter `0.55s`, exit `0.3s` | Nothing pops from `0`; entering is slower than leaving |
| Movement | `inOut = bezier(.77,0,.175,1)`, arc flight with anticipation and landing squash | Physical kinetic feel rather than mechanical ruler sliding |
| Response / highlight | `out = bezier(.23,1,.32,1)` | Swift start, calm landing |
| Line and arrow | `pathLength=1`, `stroke-dashoffset: 1 -> 0`; reveal arrowhead only at `k >= 0.985` | Prevents floating arrowheads appearing before their line |
| Accent pulse | Ring flash `0.7s`, square particles `1.1s` with gravity | Tactile feedback without harsh blinking |
| Caption swap | Blur `4px` + `6px` vertical shift, `220ms` | Two captions never collide |
| Flow particles | `55 units/s`, one per `90 units`, fade ends over `24 units` | Direction of flow reads instantaneously |
| Glow | Single `<use>` with `blur(5)` over the highlight group | Per-line SVG filters tank GPU frame rates |
| Scheme wave reveal | `appearAt = base + (x / width) * 3.2` | Builds left to right in natural reading order |
| Strict intro | `scaleX` rule -> `clip-path` title wipe with caret -> mono kicker | Avoids cheap flying-letter blur clichés |

## 6. Captions

- One line, `<= 85` characters (target ~70 chars). Step chip (`2/7`) on the left; optional small monospace code/constant line underneath.
- State **what is happening now** and **when**. Every number carries a noun and unit (`"up to 8 fact cards per model call"`, never `"8 cards"`).
- Reserve a `BOT` margin under the canvas so captions sit in the lower third without covering artwork.
- Remove hedging, caveats, and control hints from the canvas; represent unbuilt/future components visually with dashed outlines and muted tone instead of prose caveats.

## 7. Full-Scheme Map & Real Process Films

### Full-Scheme Map
- Grid in rows of 4 scenes, **strictly left to right in every row** (never snake/zigzag, which breaks reading order). Equal cell and plate sizes.
- Plate typography: monospace index number (plain text, never squeezed inside circles), semibold (`700`) title, regular (`400`) one-line summary.
- Compute map-mode threshold relative to the current viewport's frame scale rather than a hardcoded absolute number so phones do not prematurely trigger map plates.
- Clicking a plate flies to that scene. Place a clean QR code column on the right with only the destination title ([publish.md](publish.md)).

### Process Film (Event-Table Mode)
When animating a real multi-actor pipeline (swimlanes, gateways, retry loops), replace per-scene functions with absolute-second event tables:
- Chapters `[t0, caption]`, node activity `[id, a, b, end: done|fail|repair]`, gateway decisions with semantic color, token passes `[wire, t0, t1, color, verb+number label]`, and travelled-segment repainting.
- One pure function `stateOf(events, t)` derives every node's state at time `t`. Color encodes state with an on-canvas legend. Draw the real system from code/configs, borrowing only motion craft from references.

## 8. Controls, Fonts & Cache

- **Keys:** `Space` play/pause · `← →` ±1s (`Shift` ±5s) · `PageUp/PageDown`, `N/P` scenes · `1–9` jump · `M` full scheme · `0` film camera · `F` fullscreen · `H` hide panels · `C` captions · `?` help. Duplicate letter shortcuts for non-Latin keyboard layouts.
- **Autoplay & loop:** Default `0.5×` speed for browser autoplay (`0.25× / 0.5× / 1× / 1.5×`). At the end, fly smoothly back to scene 1 and loop seamlessly. Under `prefers-reduced-motion: reduce`, open paused on the final summary frame.
- **Local fonts:** Preload local `.woff2` with `font-display: block`. Wait for `await document.fonts.ready`, measure every text class (`getComputedTextLength`), and pause ~`160ms` before first layout so pill widths never measure fallback fonts.
- **Cache-busting:** Append `?v=NN` to every asset and bump on every change shown.

## Pitfalls

| Symptom | Cause | Right Step |
|---|---|---|
| Arrowhead appears before its line | `marker-end` visible from frame 0 | Hide arrowhead until `k >= 0.985` |
| Two-headed arrow on one-way flow | Extra `marker-start` | Single arrowhead pointing in flow direction |
| Full-scheme rows zigzag | Scenes placed along camera snake path | Lay out every row strictly left to right |
| Caption wraps at screen center | `left: 50%` without width constraint | `width: max-content; max-width: calc(100% - 48px)` |
| Caption or scene card looks washed out | Edge fade gradient sits above text | Raise caption and card `z-index` above fades |
| Map plates bleed over scene on phone | Absolute scale threshold | Derive map threshold from active viewport frame scale |
| Progress bar jumps while typing chapter | Variable text width | Keep untyped tail hidden in layout flow |
| Sound silent at `0.5×` | Audio durations ignore playback rate | Divide sound durations by active speed multiplier |

---

*Author: Serge Shima ([t.me/aimastersme](https://t.me/aimastersme) · [sergeshima.com](https://sergeshima.com) · [aimasters.me](https://aimasters.me)) · License: CC BY 4.0 — attribution required · Source: [smixs/visual-story](https://github.com/smixs/visual-story)*
