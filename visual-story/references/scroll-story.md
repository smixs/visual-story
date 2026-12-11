# Scroll-Driven Narrative Page (Scrollytelling)

A continuous vertical web story where scroll progress (`0 -> 1`) drives a synchronized visual narrative: sticky graphic stages morph across chapters, parallax cutaways open up, horizontal tracks glide past, and dense-GOP video clips scrub smoothly under the reader's thumb or wheel.

## 1. Core Architecture: Scroll Progress as Pure Time

Map each chapter's scroll intersection to a normalized local progress `p` in `[0, 1]` and render visual state as a pure function `renderBeat(p)` — the exact same deterministic discipline as [motion-film.md](motion-film.md).

```js
// Pure progress mapping per chapter (rAF-throttled, zero layout thrash)
function chapterProgress(el) {
  const rect = el.getBoundingClientRect();
  const span = el.offsetHeight - window.innerHeight;
  if (span <= 0) return rect.top <= 0 ? 1 : 0;
  return Math.max(0, Math.min(1, -rect.top / span));
}
```

- **Key point:** Read geometry (`getBoundingClientRect`) in one batched phase before writing CSS custom properties (`el.style.setProperty('--p', p.toFixed(4))`) or GPU `transform`s. Never read `offsetTop` inside a write loop.
- **Why:** Interleaving DOM reads and writes forces synchronous layout recalculations on every scroll tick, dropping mobile scroll from 60/120 fps to visible stutter.
- **Word ceiling:** Keep each narrative scroll step `<= 65` words (enforced by `scripts/story-lint.py --mode scroll`). Short, punchy editorial beats keep the reader's eye bouncing between copy and visual proof.

## 2. Rotate Across 4+ Spatial Pacing Patterns

Never stack six identical sticky-left/text-right sections in a row. Monotonous geometry numbs the reader by chapter 2 and violates the Feeling Curve ([dramaturgy.md](dramaturgy.md)). Rotate deliberately across **at least four** distinct spatial pacing patterns:

| # | Pacing Pattern | Spatial Mechanics | Best Narrative Role |
|---|---|---|---|
| 1 | **Pinned Stage (Sticky Graphic + Scrolling Beats)** | `position: sticky; top: 0; height: 100svh` visual stage with 3–5 concise copy cards scrolling beside or over a quiet corner | Step-by-step mechanism walkthrough (one persistent stage object morphing as `p` advances) |
| 2 | **Horizontal Track** | Tall vertical scroll container (`height: 260svh`) translating an inner horizontal flex strip (`translate3d(calc(var(--p) * -66%), 0, 0)`) | Chronological timelines, pipeline stages, side-by-side comparisons |
| 3 | **Layered Parallax Cutaway** | 3–6 registered RGBA raster layers ([hybrid-media.md](hybrid-media.md)) separating in depth along `translate3d` with anchored SVG callouts | Architectural stacks, hardware/system anatomy, spatial metaphors |
| 4 | **Full-Bleed Monument** | Unpinned, generous full-viewport typographic or metric centerpiece (`420ms -> 38ms`) that breathes at 1:1 natural scroll speed | Feeling Curve peak (score 9–10) or quiet compression beat (score 3) before the climax |
| 5 | **Sticky Split Comparison** | Two synced columns (Before vs. After) with a scroll-driven wipe divider (`clip-path: inset(0 calc((1 - var(--p)) * 100%) 0 0)`) | Sparkline contrast, latency/cost diffs, architecture migration |

**Key point:** Alternate high-motion pinned chapters with calm unpinned Monument or Editorial beats so the reader never feels trapped in scroll-jacking.
**Why:** Continuous sticky lock without natural scroll release feels claustrophobic; alternating pinned and free-flowing sections gives the story physical rhythm.

## 3. Static-Frame Survivability (Zero Blank-Screen Failure)

Every chapter MUST remain 100% legible and complete even if JavaScript fails, pauses, is printed (`?print=1`), or runs under `prefers-reduced-motion: reduce`:

- **CSS-first visible defaults:** Never initialize essential headlines, diagrams, or cards at `opacity: 0` in base CSS. Add a `js-scroll` class from script only after the scroll engine initializes cleanly, and immediately bypass all scroll hiding under `@media (prefers-reduced-motion: reduce)` and `body.is-print`.
- **Natural vertical flow fallback:** Under `prefers-reduced-motion: reduce` or `?print=1`, unpin sticky tracks (`position: static; height: auto`), show the settled final state of each stage, and freeze raster loops on frame 0.
- **Why:** Readers on locked-down corporate browsers, screen readers, print-to-PDF viewers, and search crawlers should see a crisp editorial essay rather than an empty white void.

## 4. Dense-GOP Scroll-Scrubbed Video

When a scroll chapter scrubs a pre-rendered `<video>` (`video.currentTime = p * video.duration`) instead of SVG/canvas:

- **Mandatory dense-GOP encoding:** Standard H.264 videos place keyframes every 250 frames (~8 seconds), causing reverse or incremental scrubbing to stall while the decoder replays 200+ P-frames. Encode scrubbable video with **all-intra (`-g 1`) or dense keyframes (`-g 6 -keyint_min 1 -bf 0`)** — exact `ffmpeg` command in [video-export.md](video-export.md).
- **Preload & decode:** Use `muted playsinline preload="auto"` and a crisp `poster` frame matching `t = 0`. Throttle `currentTime` updates to `requestAnimationFrame` and skip seeks smaller than `1 / 60` s (`0.016s`) to avoid decoder queue buildup.
- **Mobile fallback:** On touch devices (`pointer: coarse`) or slow connections (`navigator.connection?.saveData`), replace heavy scrub video with either a 3-layer CSS parallax stack or a clean high-res keyframe sequence so iPhone Safari never drops frames or stalls playback.

## 5. Mobile & Safari Safety

- Use `100svh` (small viewport height) for sticky stages, never `100vh` (which jumps whenever the iOS Safari URL bar expands/collapses).
- Keep `overflow-x: clip` (not `overflow-x: hidden`, which breaks `position: sticky` in Safari!) on outer wrappers.
- Audit total decoded RGBA megapixels across all visible parallax layers via `python3 scripts/pack-assets.py` ([responsive.md](responsive.md)).

## 6. Inline Verification Checklist

Before delivery, verify:
- [ ] `python3 scripts/story-lint.py --mode scroll <dir>` passes with 0 violations (`<= 65` words/step, zero hedging, zero trailing headline periods).
- [ ] At least 4 distinct spatial pacing patterns rotate across the page.
- [ ] `?print=1` and `prefers-reduced-motion: reduce` render every section cleanly with zero invisible `opacity: 0` elements.
- [ ] Scroll captures at `0%`, `25%`, `50%`, `75%`, and `100%` checked on both `1440×900` desktop and `390×844` mobile in `agent-browser`.
- [ ] Zero `overflow: hidden` ancestors breaking `position: sticky`.

## Pitfalls

| Symptom | Cause | Right Step |
|---|---|---|
| `position: sticky` stops sticking | Ancestor has `overflow: hidden` or `overflow-x: hidden` | Replace with `overflow-x: clip` |
| Sticky stage jumps on iOS Safari | Used `height: 100vh` instead of `100svh` | Use `height: 100svh` (or `100dvh` for full-app shells) |
| Video scrubbing freezes or jumps backwards | Default long-GOP H.264 with B-frames | Re-encode with `-g 1` or `-g 6 -keyint_min 1 -bf 0` ([video-export.md](video-export.md)) |
| Page is blank when JS is disabled or printed | Base CSS hides elements at `opacity: 0` | Default to visible in base CSS; animate only when `.js-scroll` is active |
| Every chapter feels identical | Repeated sticky-left/text-right layout | Rotate across 4+ pacing patterns from Section 2 |

---

*Author: Serge Shima ([t.me/aimastersme](https://t.me/aimastersme) · [sergeshima.com](https://sergeshima.com) · [aimasters.me](https://aimasters.me)) · License: CC BY 4.0 — attribution required · Source: [smixs/visual-story](https://github.com/smixs/visual-story)*
