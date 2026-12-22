# Gold-Standard Skeletons & Recipes

Start from a proven, dependency-free skeleton instead of reinventing camera math, keyboard handlers, or print modes from scratch. Borrow architecture, timing curves, and QA plumbing — never another project's branding, copy, or private content.

## 1. Available Reference Skeletons

| Format | Source / Skeleton | What to Reuse |
|---|---|---|
| **Motion Explainer Film** | Live public reference: `https://memory.iva-agent.com` | `engine.js` (pure-time scene runner, log-space camera flight, viewer pan/zoom, full-scheme map, 3 responsive layouts), `kit.js` (easing curves, `appear`, `draw`, `spring`, `flight`), `s-*.js` (modular scene files), `film.css` (`.win` portrait veil, overlays) |
| **Live Hall Keynote Deck** | Bundled starter template: [`../keynote/assets/deck-template/`](../keynote/assets/deck-template/) | `index.html`, `deck.js` (data-driven `SLIDES` renderer, pre-decode image pipeline, interruptible navigation, speaker notes, `?print=1`), `deck.css` + `extra.css` (Swiss poster grid, `whole-word` protection, full-slide `info` layout), `motion.css`/`motion.js`/`hud.js` (60 fps compositor transitions, live terminal strip) |
| **Animated Pitch Deck** | Build from [deck.md](deck.md) + local `gsap.min.js` | `1920×1080` stage scaling, `data-fit` headline fitter, `wipe`/`drop`/`iris` shutters, `html.live .slide:not(.is-on)` Safari 3× GPU protection, `?print=1` raster PDF pipeline |
| **Interactive System Map** | Build from [scheme.md](scheme.md) | `3200×1800` data-driven `ZONES`/`N`/`W`/`STEPS` renderer, semantic zoom `.zin` at `k/k0 >= 1.6`, `__check(1.08)` font-inflation validator, `?shot=1` export |
| **Scroll-Driven Story** | Build from [scroll-story.md](scroll-story.md) | Batched `chapterProgress(el)` `--p` CSS variable driver, 4+ rotating pacing patterns (Pinned Stage, Horizontal Track, Parallax Cutaway, Full-Bleed Monument, Sticky Split), static-frame CSS-first survivability |
| **World Flight (3D)** | Bundled engine: [`../world/assets/world-template/`](../world/assets/world-template/), scripts in [`../world/scripts/`](../world/scripts/). Live public reference: `https://cgrowth.majento.ai` | Camera route with stops, chapters that load on the way, puppets on joints, change of worlds without a cut, rewind, phone, video, checks. The scene inside is grey on purpose: bring your own look |
| **Process Film (Swimlanes)** | Pattern in [motion-film.md](motion-film.md) §7 & [video-export.md](video-export.md) | Event-table `stateOf(events, t)` engine, actor swimlanes, gateway decisions, token routing along wires, `OfflineAudioContext` event-sound score, frame-exact MP4 capture |

## 2. How to Adapt a Skeleton Cleanly

1. **Copy the engine files** into your new project directory (`site/` or `film/`). Delete all previous project images, `.scratch/` captures, and rejected drafts.
2. **Strip prior identity completely:** Replace palette CSS variables, fonts, logos, slide/scene copy, and QR URLs with the new project's locked tokens from [style-synthesis.md](style-synthesis.md) and [dramaturgy.md](dramaturgy.md).
3. **Reset cache-busters:** Reset `?v=1` on all assets and verify zero broken asset references.
4. **Build 1 pilot frame first:** Finish scene 1 or slide 1 end-to-end (including hybrid raster+vector art if used), run `story-lint.py` + `agent-browser` capture, and show it to the user before scaling to the rest of the story.

---

*Author: Serge Shima ([t.me/aimastersme](https://t.me/aimastersme) · [sergeshima.com](https://sergeshima.com) · [aimasters.me](https://aimasters.me)) · License: CC BY 4.0 — attribution required · Source: [smixs/visual-story](https://github.com/smixs/visual-story)*
