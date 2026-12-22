# Mobile, Tablet & Safari GPU Safety

A visual story designed for a `1600×900` or `1920×1080` widescreen shrinks 4× on a portrait phone and loses vertical clearance in landscape. Never squeeze a desktop canvas with ad-hoc media queries — implement three deliberate layouts and protect mobile Safari from 3× DPR GPU memory crashes.

## 1. Three Layouts (Decided by Window Dimensions)

Select layout using `window.innerWidth` and `window.innerHeight` — never the canvas container's size (which is already shrunk by chrome bars and would misclassify narrow desktop windows as "phone landscape").

| Layout | Condition | Behavior |
|---|---|---|
| **Desktop** | Everything else | Top/bottom bars, lower-third captions, full keyboard & mouse navigation |
| **Phone portrait** | `width <= 760` and `height > width` | Full-width framed viewport window; scene title above, caption below; thumb-friendly bottom bar |
| **Phone landscape** | `height <= 520` and `width > height` | Full-screen canvas, floating translucent controls, thin bottom scrubber |

Mirror the exact predicates in CSS (`@media (max-width: 760px) and (orientation: portrait)` and `@media (max-height: 520px) and (orientation: landscape)`) and stamp `body[data-lay]` from JS for camera math.

## 2. Phone Portrait & Landscape Specifics

### Phone Portrait
- **Frame window:** Set window height to `(width - 24) / 2.1`, not `16:9` — shots composed on wide desktop viewports (`~2.4:1`) get cropped on the sides at `16:9`. Compute engine `TOP` and `BOT` margins so the title, window, and caption sit together slightly above vertical center.
- **Veil:** Mask overflow outside the window using a `.win` overlay with `box-shadow: 0 0 0 1px <line-color>, 0 0 0 100vmax <canvas-color>` and `18px` radius. Fade the veil while the user drags the canvas or opens the full-scheme map; keep it solid during scene flights.
- **Scene title:** Permanent light header anchored upward from the window top (`bottom: calc(100% - var(--ft) + 16px)`) so a two-line title grows upward instead of colliding with the frame.
- **Caption:** Directly below the window (`top: calc(var(--fb) + 14px)`), `16px`, full width with `12px` side margins.
- **Bottom controls:** Logo left, `Prev — Play (58px circle) — Next` center, `Scene List` right. Remove speed, zoom, fullscreen, and timestamp clutter on phones.

### Phone Landscape
- `#app { display: block }`, canvas `position: absolute; inset: 0`, floating translucent bars.
- `38px` circular buttons (`backdrop-filter: blur(10px)`), accent pill for Play.
- `15px` scene title top-left (omit subtitle); single-line `14px` caption above scrubber (`TOP = 46`, `BOT = 70`).
- Respect screen notches with `viewport-fit=cover` and `env(safe-area-inset-*)`.

### Scene List Bottom Sheet & Tablet (`<= 1100px`)
- On phones, replace numbered strips with a bottom sheet (`380ms cubic-bezier(0.32, 0.72, 0, 1)`, `38%` backdrop dim, closes on backdrop/close/Esc) listing scene number, title, one-line summary, and a Full Scheme button.
- On tablets/narrow windows (`<= 1100px`), keep desktop layout but drop speed, zoom, restart, time, and logo text; show centered numbers only so the top bar never clips.

### Native Touch Polish
- `#app { height: 100dvh }` (or `100svh` for sticky scroll stages) so the iOS address bar never eats bottom controls.
- `touch-action: manipulation` + `-webkit-tap-highlight-color: transparent` on buttons; `touch-action: none` on interactive canvases.
- Zero gesture hints or "rotate your phone" banners in formats that have a portrait layout. The exception is a [world flight](world.md): its frame is wide by nature, so an upright phone shows one screen with a turning phone and the story waits. The exact condition is `(orientation: portrait) and (any-pointer: coarse)`, which leaves narrow desktop windows alone; show keyboard shortcut hints only when `matchMedia('(pointer: fine)').matches`.

---

## 3. iPhone Safari 3× DPR GPU Crash Protection (Critical)

### Why It Crashes
A `1920×1080` slide scaled down via `transform: scale()` still allocates GPU backing textures at the stage's logical size multiplied by the device pixel ratio (`3×` on modern iPhones). Each active or `will-change`-promoted `1920×1080` layer consumes:
```text
(1920 × 3) × (1080 × 3) × 4 bytes (RGBA) ≈ 74.6 MB per promoted layer
```
Even keeping 4–6 hidden slides mounted with `opacity: 0` or stacking multiple full-bleed `2K` RGBA parallax layers pushes WebKit past its ~12–16 MP decoded canvas/image surface and ~300–400 MB tab GPU memory ceiling — causing iOS Safari to reload the tab with **"A problem repeatedly occurred"**.

### Mandatory Mitigation Contract
1. **Unmount/hide inactive slides from layout & GPU:** After building slide timelines, set `display: none` on every non-active slide (`html.live .slide:not(.is-on) { display: none; }`). **Why:** Only one slide occupies layout and GPU texture memory at any instant.
2. **Touch `lite` mode (`pointer: coarse` or `?lite=1`):**
   - Run `gsap.config({ force3D: false })`.
   - Strip `will-change`, `mix-blend-mode`, heavy `backdrop-filter` blur layers, and continuous CSS keyframe loops.
   - Switch slides instantaneously (skip multi-layer wipe shutters, iris circles, and zoom transitions).
   - Hide the fullscreen button (iOS Safari does not support Fullscreen API on non-video elements).
3. **Touch navigation:** Advance/retreat via tap (left third = back, right two-thirds = forward) and horizontal swipe (`pointerdown` / `pointerup` on `window` with `touch-action: none`).
4. **Desktop test flag (`?lite=1`):** Wire `?lite=1` to activate the exact same touch `lite` path on desktop browsers, because Chrome DevTools mobile emulation does not always trigger `pointer: coarse` accurately.
5. **Decoded megapixel audit:** Run `python3 scripts/pack-assets.py` to verify that active-slide raster assets stay safely within mobile Safari's decoded RGBA budget.

## 4. Verification Viewports

Capture and inspect frames ([qa.md](qa.md)) at:
- **Phones:** `375×667`, `390×844`, `430×932` (portrait) and `667×375`, `844×390` (landscape) + `?lite=1` for scaled decks.
- **Tablets:** `768×1024`, `1024×768`.
- **Desktop:** `1280×800`, `1600×900`.
- Also verify opening the scene list, jumping to a scene, and toggling full-scheme mode in both orientations.

---

*Author: Serge Shima ([t.me/aimastersme](https://t.me/aimastersme) · [sergeshima.com](https://sergeshima.com) · [aimasters.me](https://aimasters.me)) · License: CC BY 4.0 — attribution required · Source: [smixs/visual-story](https://github.com/smixs/visual-story)*
