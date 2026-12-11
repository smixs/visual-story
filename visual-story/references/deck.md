# Animated Pitch Deck (Transitions + Static Raster PDF)

A browser-native commercial or investor pitch deck on a `1920×1080` stage: every slide assembles itself over `2–4s` using GSAP timelines, slides switch with branded wipe/drop/iris transitions, hybrid raster cutouts fuse with crisp vector typography, and a pixel-identical static raster PDF sits alongside the live link. For projector-focused conference talks without GSAP wipes, see [keynote.md](keynote.md).

## 1. Input & Script Gate

Ask unresolved questions in one batch (recommended option first): audience and venue (investor, jury, hall, link), slide language, verified metric source, brand palette/fonts, PDF requirement (note that raster PDFs make links non-clickable so URLs become crisp QR codes), hybrid image budget, and cover/closing composition (e.g., stylized founder portrait on cover, key metrics + QR on the final slide so the audience can read them during Q&A).

Build the script table first: slide number, **claim headline without a trailing period**, one core idea, one visual archetype ([taste.md](taste.md)). Cut any slide that adds no value to the decision-maker. After approval, build **1–2 pilot slides** completely and show them before scaling to the full deck.

## 2. File Skeleton

```text
deck/
├── index.html     # <section class="slide s-<name>" data-theme data-label data-tr="wipe|drop|iris">
├── deck.css       # 1920×1080 stage, slide themes, loops only on .is-on, .print mode, mobile lite mode
├── deck.js        # stage fitting, navigation, transitions, GSAP timelines, print mode
├── vendor/        # gsap.min.js, QR generator — local, zero CDN dependency
├── fonts/         # local woff2 split by unicode-range
├── img/           # final packed .webp; raw sources live in img/raw/ (never deployed)
└── prompts/       # color-locked prompt sidecars (→ hybrid-media.md)
```

- **Stage scaling:** Scale the `1920×1080` stage to fit any window via `scale(min(W/1920, H/1080))`. Author all coordinates in exact stage pixels.
- **Offline-first:** Bundle GSAP and fonts locally so live pitches never stall on conference Wi-Fi.
- **iPhone Safari 3× GPU safety:** Inactive slides MUST be `display: none` (`html.live .slide:not(.is-on)`) and touch devices MUST activate `lite` mode (`gsap.config({ force3D: false })`, no `will-change` / `mix-blend-mode` / wipe transitions) — see [responsive.md](responsive.md).

## 3. Slide Timelines & Hybrid Assets

```js
scenes['s-name'] = root => {
  const tl = gsap.timeline({ paused: true });
  tl.from(root.querySelectorAll('.ln > *'), { yPercent: 112, duration: 0.65, ease: 'power4.out', stagger: 0.12 });
  // Follow 5-tier reveal cascade with >= 0.3s rest hold before secondary beats
  return tl;
};
```

- **Lifecycle:** When a slide activates, call `tl.restart()`; pause all other slides at `pause(0)`. Store counter reset callbacks in `tl.data`.
- **Core helpers:**
  - `head`: headline lines reveal upward out of `.ln { overflow: hidden }` masks.
  - `rise`: `y: 140`, `back.out(1.7)`.
  - `slap`: sticker/cutout actor entrance `scale: 2.6 -> 1` with subtle settle.
  - `counter`: smooth rolling metric digits (always paired with 4-attribute metric nouns/units).
- **Ambient loops:** CSS keyframes (`bob`, `sway`, `squash`, sprite `steps(N)`) run **only** on `.slide.is-on` so hidden slides burn zero CPU/GPU. Use fixed-seed PRNG for any procedural scatter so every showing is deterministic.
- **Hybrid raster cutouts:** Follow [hybrid-media.md](hybrid-media.md) (3-tier resolver, CSS hex color lock, and `python3 scripts/pack-assets.py --expect-alpha`). Never send private user photos to third-party image APIs without explicit permission.

## 4. Branded Transitions (`data-tr`)

| Transition | Mechanism | Timing |
|---|---|---|
| `wipe` | Three vertical/angled brand-color shutters (`scaleX`); swap slide under closed shutters, then retract in reverse order | `0.3s`, `power3.inOut`, `0.055s` stagger |
| `drop` | Same three-shutter mechanic vertically (`scaleY`) | `0.3s`, `power3.inOut`, `0.055s` stagger |
| `iris` | `2300px` circle in incoming slide's surface color (`scale 0 -> 1`), swap, fade out | `0.5s` expand + `0.22s` fade |

- **Queue inputs:** Never drop key presses during a transition; queue the latest target index cleanly.
- **Accessibility:** Under `prefers-reduced-motion: reduce`, skip transitions and snap timelines to `tl.progress(1)`.

## 5. Typography & Controls

- **Scale:** Display headlines `132–310px` on the `1920` stage; captions/labels `>= 29px`. Keep copy `<= 28` words/slide (`scripts/story-lint.py --mode deck`). Zero trailing periods on headlines.
- **Auto-fit (`data-fit="1808"`):** After `await document.fonts.ready` (with `font-display: block`), step font size down in `2px` increments until the longest line fits without wrapping (`white-space: nowrap`), floored at `60px`.
- **Chrome:** Optional small top-right link button to the related product/map (opens in new tab); fullscreen button on title slide only (hidden in `:fullscreen`, `?print=1`, and touch `lite` mode). Clicking links/buttons must not advance slides (`e.stopPropagation()`).
- **Keys:** `→` / `Space` forward · `←` back · `F` fullscreen · `R` replay slide · `<number> + Enter` jump · click left quarter to go back. Duplicate `F`/`R` for non-Latin keyboard layouts. Note that browsers require a real user click for fullscreen; report that fullscreen was not verified headlessly.

## 6. Raster PDF Export (`?print=1`)

1. **`?print=1` mode:** Stack slides vertically at exact `1920×1080` without `scale()`, fast-forward every GSAP timeline to `tl.progress(1)`, freeze SMIL (`svg.pauseAnimations(); svg.setCurrentTime(end)`), freeze raster animation loops on frame 0 ([hybrid-media.md](hybrid-media.md)), disable CSS animations (`animation: none !important`), and stamp the shared header/slide-number bar onto every slide.
2. **Capture full stack with `agent-browser`:**
   ```bash
   agent-browser --session $S set viewport 1920 1080
   agent-browser --session $S open "http://127.0.0.1:<port>/index.html?print=1&t=$(date +%s)"
   agent-browser --session $S wait 2500
   agent-browser --session $S screenshot --full all.png
   ```
3. **Slice & assemble with ImageMagick:**
   ```bash
   magick all.png -crop 1920x1080 +repage s%02d.png
   magick s??.png -units PixelsPerInch -density 144 -compress jpeg -quality 92 deck.pdf
   ```
   **Why:** Browser `pdf` printing injects Letter margins and ignores `@page` bleed. Keep email PDFs `<= 10 MB` (drop `-quality` to `85` if heavier) and inspect every sliced `sNN.png` visually.

## 7. QA & Publishing

- Run `python3 scripts/story-lint.py --mode deck <dir>` and `python3 scripts/pack-assets.py`.
- Inspect every slide in `?print=1` plus live mid-animation (`+1.5s`) and settled (`+5.0s`) captures on `3×2` contact sheets, and verify zero `agent-browser errors`.
- Deploy clean `dist/` via Cloudflare Pages ([publish.md](publish.md)) excluding `prompts/`, `img/raw/`, and rejected variants. If deploying into a subpath (e.g., `/pitch/`), add a trailing-slash redirect in `<head>` so relative assets never break, and verify deployed assets with `curl -sI`.

## Pitfalls

| Symptom | Cause | Right Step |
|---|---|---|
| Blank gaps in PDF where animated items sit | Print mode did not settle timelines | Run `tl.progress(1)`, freeze SMIL/sprites, force visible state |
| PDF has white Letter borders | Used browser PDF export | Use `screenshot --full` + ImageMagick crop/assemble |
| Headline clips right edge | Auto-fit measured fallback font | Wait for `document.fonts.ready` with `font-display: block` |
| Stale image after replacement | Immutable browser cache | Bump `?v=N` on every updated asset |
| iPhone Safari crashes ("A problem repeatedly occurred") | Scaled 1920×1080 slides exceed 3× GPU memory | Hide inactive slides (`display: none`) + touch `lite` mode ([responsive.md](responsive.md)) |

---

*Author: Serge Shima ([t.me/aimastersme](https://t.me/aimastersme) · [sergeshima.com](https://sergeshima.com) · [aimasters.me](https://aimasters.me)) · License: CC BY 4.0 — attribution required · Source: [smixs/visual-story](https://github.com/smixs/visual-story)*
