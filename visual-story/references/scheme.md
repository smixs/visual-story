# Interactive System Map (Scheme)

One cohesive, detailed whiteboard map in the browser: from afar the viewer sees the entire architecture at a glance, zooming in reveals technical detail via semantic zoom, and clicking any node opens a contextual popover. Numbered tour stops (`1–9`) guide viewers step by step through the system.

## 1. Input & Honesty Rules

- **Build from the real system:** Derive every zone, node, loop, and failure path from actual code, configs, or architecture specs. Borrow only interaction and motion craft from references, never their topology.
- **Central concept on the visible layer:** The core mechanism of the system must be legible on the top-level canvas without clicking a popover. **Why:** Most viewers scan the overview first; hiding the thesis inside popovers makes the map look like an unlabeled circuit board.
- **Public hygiene:** Strip internal hostnames, private project names, employee names, and local filesystem paths before publishing.

## 2. Data Model & Canvas

One self-contained HTML/JS file with zero heavy runtime dependencies. Separate data from rendering so edits never break geometry:

```js
const ZONES = [{ id, x, y, w, h, title, d }];               // swimlanes/regions with popover copy
const N = [{ id, x, y, icon, name, sub, chips, micro, d }]; // nodes: sub afar, micro up close, d in popover
const W = [{ pts: [[x,y], ...], color, dash, both, label }]; // wires: orthogonal polyline with rounded corners
const STEPS = [{ label, f: [x, y, w, h] }];                 // guided tour stops: caption + camera rect
```

- **Canvas:** `3200×1800` logical coordinate space.
- **Layers:** Wires live in an `<svg>` layer underneath absolutely positioned HTML node tiles; wire labels live in an `<svg>` layer *above* tiles with pill backgrounds auto-sized via `getBBox()`.
- **Routing:** Orthogonal polylines with `r = 12` rounded corners. Label every key wire with a **verb + quantified delta** (e.g., `routes 12k req/s`, `retries 3× in 400ms`), never bare generic words like `Data`.

## 3. Camera & Semantic Zoom

- **Transform:** CSS `translate + scale` on the stage container, transition `500ms cubic-bezier(0.16, 1, 0.3, 1)`.
- **Navigation functions:** `fit()` frames the full map; `frame(rect)` frames a tour stop clamped within canvas bounds; `zoomAt(x, y, k)` zooms around the pointer between `0.7 * k0` and `6 * k0`.
- **Gestures:** Wheel pans, `Ctrl/Cmd + wheel` and pinch zoom, pointer drag with a `5px` dead-zone threshold, double-click zooms `×1.8`.
- **Semantic zoom:** At `k / k0 >= 1.6`, toggle `.zin` on the stage to swap high-level `sub` labels for detailed `micro` annotations in light weight (`Manrope 300`).
  **Why:** Showing all technical detail at overview zoom creates visual soup; semantic zoom keeps overview calm while rewarding close inspection.

## 4. Focus, Popovers & Controls

- **Spotlight focus:** Selecting a tour stop or clicking a node highlights the active neighborhood and dims everything else (`opacity: 0.2` on nodes, `0.1` on wires).
- **Popover clamping:** Position the detail popover adjacent to the clicked tile and clamp coordinates inside the viewport so it never clips off-screen.
- **Keys:** `← →` and `Space` tour stops · `1–9` direct stop · `Esc` close popover or reset view · `+ −` zoom · `0` or `F` fit whole map.
- **Bottom bar:** Tour dots, active step caption, zoom buttons, and optional link to a clean high-res PNG export (`?shot=1` renders an uncluttered `3200×1800` frame).

## 5. Text, Color & Readability Margin

- **Whiteboard, not a wiki:** Keep visible node text to `<= 35` words per node (enforced by `scripts/story-lint.py --mode scheme`), using short fragments with zero hedging. Put deeper explanations in zoom micro-labels and popovers.
- **Grey context + semantic wire color:** Render structural boundaries in muted neutral tones; reserve color for wire semantics (primary flow, error/retry, repair, approval) documented in an on-canvas legend.
- **8% font-inflation safety test:** Expose `__check(1.08)` and `__zin(true, 1.08)` in the console to verify that inflating text size by `8%` causes zero tile overflow or unexpected wrapping.
  **Why:** Cross-platform font metrics vary by 4–7% between macOS, Windows, and Linux; tiles sized to `0.1px` tolerance wrap onto extra lines on another machine.

## 6. Embedding & Publishing

- **Inside a keynote or deck:** Embed via `<iframe src="scheme.html?embed=1">` and forward keyboard shortcuts through `postMessage`.
- **Mobile:** Collapse the bottom bar to a single line on narrow screens and follow touch rules in [responsive.md](responsive.md).
- **Hosting:** Publish via Cloudflare Pages ([publish.md](publish.md)) or Vercel with `noindex` headers when private. Add password protection only when explicitly requested.

## Pitfalls

| Symptom | Cause | Right Step |
|---|---|---|
| "Cognitive load 10/10" | Paragraphs pasted onto map nodes | Trim to short fragments; move detail to semantic zoom and popovers |
| Central concept invisible at overview | Core mechanism hidden inside popovers | Elevate the main concept onto the visible overview layer |
| Chips wrap onto two lines on Windows | Zero width safety margin | Pass `__check(1.08)` and `__zin(true, 1.08)` with zero errors |
| Attractive map rejected as inaccurate | Copied topology from a reference | Map the actual code/process; borrow only motion and styling |
| Internal hostnames leak publicly | Working labels left unredacted | Audit every string with `story-lint.py` and manual review before publish |

---

*Author: Serge Shima ([t.me/aimastersme](https://t.me/aimastersme) · [sergeshima.com](https://sergeshima.com) · [aimasters.me](https://aimasters.me)) · License: CC BY 4.0 — attribution required · Source: [smixs/visual-story](https://github.com/smixs/visual-story)*
