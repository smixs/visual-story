<p align="center">
  <img src="assets/hero.webp" width="100%" alt="visual-story: explain a complex system with motion">
</p>

<p align="center">
  <a href="https://memory.iva-agent.com"><img alt="Live demo" src="https://img.shields.io/badge/live_demo-memory.iva--agent.com-a4dc55?style=for-the-badge&labelColor=0e1611"></a>
  <a href="https://docs.claude.com/en/docs/agents/agent-skills"><img alt="Claude Code skill" src="https://img.shields.io/badge/Claude_Code-skill-D97757?style=for-the-badge&logo=claude&logoColor=white&labelColor=0e1611"></a>
  <a href="#install"><img alt="Codex ready" src="https://img.shields.io/badge/Codex-ready-f2f5ee?style=for-the-badge&labelColor=0e1611"></a>
  <a href="LICENSE"><img alt="CC BY 4.0 license" src="https://img.shields.io/badge/license-CC_BY_4.0-368ad2?style=for-the-badge&labelColor=0e1611"></a>
</p>

<p align="center">
  <b>Motion films · interactive system maps · pitch decks · live keynotes · scroll stories</b><br>
  A visual-storytelling skill that teaches your coding agent dramaturgy, hybrid raster+vector motion, deterministic linting, and frame-by-frame QA.
</p>

<p align="center">
  <a href="#what-it-builds">Formats</a> ·
  <a href="#key-capabilities">Capabilities</a> ·
  <a href="#install">Install</a> ·
  <a href="#whats-inside">Runbooks</a> ·
  <a href="README.ru.md">Русский</a>
</p>

<p align="center">
  <a href="https://memory.iva-agent.com"><img src="assets/scene-film.webp" width="100%" alt="A scene film built with the skill: days fold into weeks, weeks into months, months into a year"></a>
</p>

Works in Claude Code, Codex, and any agent that reads `SKILL.md`. Everything inside comes from real productions: dramaturgy before layout, how to structure a pure-function-of-time film, how to pair raster cutouts and parallax layers with crisp SVG/GSAP motion, how to keep mobile Safari from crashing at 3× DPR, how to lint copy and alpha channels automatically, and how to ship frame-exact MP4s or live pages.

## Key capabilities

- **Five deliverable formats:** `motion-film`, `scheme`, `deck`, `keynote` (projector-ready stage engine + starter template), and `scroll-story` (scrollytelling with 4+ alternating spatial pacing patterns).
- **Dramaturgy & Anti-Clone Gate (`dramaturgy.md`):** Bow & Arrow single-sentence thesis, Sinatra Test proof, Sparkline vs. Kishotenketsu arc selection, Horizontal Logic claim-headlines, 4-attribute metric discipline, Feeling Curve with one engineered peak, and a 6-axis Fingerprint Gate so no two outputs look like generic dark-slate AI templates.
- **Hybrid Raster + Vector + Procedural + Raster-Loop Pipeline (`hybrid-media.md`):** 3-tier raster auto-resolver, 5-slot color-locked prompt template, RGBA cutout actors over SVG/GSAP tracks, 3–6 layer parallax scenes, looping WebP/GIF/sprite nodes with mandatory static-frame print freeze, and full-slide illustrated poster infographics.
- **Style Roulette & Comp-Led Pipeline (`style-synthesis.md` + `scripts/style-roulette.py`):** Cryptographic 3-axis contemporary style bisociation (`Contemporary Craft Medium × Studio Grammar × Chromatic Energy`, historical archives behind `--vintage`) plus `--deep` 5-axis visual lock (zero typography axis), measured 1–3 reference Taste Extraction, and the `Master Style Image -> Carrier Layout Comp Image -> Live HTML/SVG/GSAP` pipeline.
- **Deterministic CLI gates (`visual-story/scripts/`):**
  - `style-roulette.py` — cryptographic visual-world generator (`3-axis` default, `--deep` 5-axis lock with WCAG-verified hex tokens, `--flat`, `--from-file`) to defeat LLM/image mode collapse.
  - `story-lint.py` — fast stdlib linter enforcing zero hedging, zero trailing headline periods, clean QR blocks, banned-font/CSS checks, metric nouns, and per-mode word-count ceilings.
  - `pack-assets.py` — pure-Python RGBA alpha verifier (catches fake checkerboard and solid-matte backgrounds), decoded megapixel budget checker for iPhone Safari 3× GPU safety, and WebP packer.

## What it builds

<table>
<tr>
<td width="50%" valign="top">
<a href="https://memory.iva-agent.com"><img src="assets/full-scheme.webp" width="100%" alt="Full-scheme map: twelve scenes in rows and a QR code"></a>
<h3>Motion explainer film</h3>
One big canvas, a camera that flies between scenes, one caption per beat, a full-scheme map with a QR code. <a href="https://memory.iva-agent.com">Watch live →</a>
</td>
<td width="50%" valign="top">
<img src="assets/process-film.webp" width="100%" alt="Process film: a draft moves through checks, a critic and a score gate">
<h3>Process film</h3>
Swimlanes, gateways, and tokens running through a real pipeline. Recorded frame by frame to MP4. Client names removed.
</td>
</tr>
<tr>
<td width="50%" valign="top">
<img src="assets/pitch-deck.webp" width="100%" alt="Pitch deck: animated slides with wipe transitions">
<h3>Pitch deck &amp; live keynote</h3>
Slides that assemble themselves, wipe/drop/iris transitions, static raster PDF export, plus a projector-grade keynote engine for live halls.
</td>
<td width="50%" valign="top">
<img src="assets/system-map.webp" width="100%" alt="Interactive system map">
<h3>Interactive system map &amp; scroll story</h3>
The whole picture from afar, details on semantic zoom, popovers on click, guided 1–9 tours — or a continuous scroll-driven visual narrative.
</td>
</tr>
</table>

**On phones too.** Three layouts instead of one squeezed by media queries, plus iPhone Safari 3× GPU memory protection (`display: none` on inactive slides and a touch `lite` mode).

<p align="center">
  <img src="assets/phones.webp" width="100%" alt="The same film on a phone, portrait and landscape">
</p>

## How the agent works with it

<p align="center">
  <img src="assets/steps.webp" width="100%" alt="Ask, script, proof, batches, ship">
</p>

1. **Pre-flight & Dramaturgy.** Verify runtime tools, lock the core thesis, arc, Feeling Curve, and 6-axis Fingerprint.
2. **Script.** Scenes, slides, or scroll beats as a claim-headline table; wait for approval.
3. **Early Pilot Frame.** Build 1 hero scene/slide completely and show it early for fast human feedback.
4. **Batches.** Build the rest in batches of 2–3, keeping hybrid raster+vector assets color-locked.
5. **Lint, Verify & Ship.** Run `story-lint.py`, `pack-assets.py`, and headless `agent-browser` frame QA across desktop, mobile, and `?print=1`, then publish or export MP4/PDF.

## What's inside

The skill lives in [`visual-story/`](visual-story/) with a thin, unskippable router in [`visual-story/SKILL.md`](visual-story/SKILL.md):

| Runbook / Script | What it covers |
|---|---|
| [`runtime-setup.md`](visual-story/references/runtime-setup.md) | pre-flight check for Python 3, `agent-browser`, `cwebp`/Pillow, `ffmpeg`, and image generator |
| [`dramaturgy.md`](visual-story/references/dramaturgy.md) | Bow & Arrow thesis, Sinatra Test, Sparkline vs. Kishotenketsu, Horizontal Logic, Feeling Curve, 6-axis Fingerprint Gate |
| [`taste.md`](visual-story/references/taste.md) | Early Pilot Frame rule, 80%×65% hero box, 8 frame archetypes, 6-row Motion Language Spec, hard bans with TWI Whys |
| [`hybrid-media.md`](visual-story/references/hybrid-media.md) | 3-tier raster auto-resolver, 5-slot color-locked prompt template, 4 hybrid raster+vector+loop composition patterns |
| [`style-synthesis.md`](visual-story/references/style-synthesis.md) | cryptographic Style Roulette, 1–3 reference DNA extraction, and `Style Image -> Layout Comp Image -> Code` pipeline |
| [`style-roulette.py`](visual-story/scripts/style-roulette.py) | cryptographic 3-axis & `--deep` 5-axis visual style synthesizer with WCAG hex tokens |
| [`motion-film.md`](visual-story/references/motion-film.md) | pure-function-of-time scenes, 2.2 wps speech timing, 20/15/45/20% budget, one stage object, camera, captions, full-scheme map |
| [`scheme.md`](visual-story/references/scheme.md) | interactive system map data model, camera, semantic zoom, popovers, legibility checks |
| [`deck.md`](visual-story/references/deck.md) | GSAP slide timelines, wipe/drop/iris transitions, auto-fit headlines, raster PDF export |
| [`keynote.md`](visual-story/references/keynote.md) | live hall projector decks + [`keynote/`](visual-story/keynote/) starter engine, scripts, and QA specs |
| [`scroll-story.md`](visual-story/references/scroll-story.md) | scroll-driven narrative pages, 4+ spatial pacing patterns, static-frame survivability, dense-GOP scrub video |
| [`responsive.md`](visual-story/references/responsive.md) | portrait, landscape, tablet layouts + iPhone Safari 3× DPR GPU crash protection |
| [`video-export.md`](visual-story/references/video-export.md) | frame-exact MP4 recording, dense-GOP scrub encoding, formats, sound, animated WebP previews |
| [`publish.md`](visual-story/references/publish.md) | Cloudflare Pages, custom subdomains, cache-busting, crisp scannable QR codes |
| [`qa.md`](visual-story/references/qa.md) | `story-lint.py`, `pack-assets.py`, headless `agent-browser` frame capture, contact sheets |
| [`examples.md`](visual-story/references/examples.md) | concrete reference skeletons and gold-standard recipes |
| [`story-lint.py`](visual-story/scripts/story-lint.py) | deterministic copy, typography, CSS, metric-noun, and word-budget linter |
| [`pack-assets.py`](visual-story/scripts/pack-assets.py) | RGBA true-alpha & fake-checkerboard detector, decoded megapixel budget guard, WebP packer |

## Install

```bash
npx skills add smixs/visual-story        # asks where to install
npx skills add smixs/visual-story -g     # globally, for every project
```

Claude Code plugin:

```bash
/plugin marketplace add smixs/visual-story
/plugin install visual-story@smixs
```

Or by hand:

```bash
git clone https://github.com/smixs/visual-story.git /tmp/visual-story
cp -R /tmp/visual-story/visual-story ~/.claude/skills/visual-story
```

## Ask for it

```text
Make an animated explainer of how our support bot routes a message. I'll click through it on a webinar.
Build a 10-slide pitch deck in our brand with transitions, hybrid raster cutouts, and a static PDF.
Create a scroll-driven visual story explaining how our edge cache cuts p99 latency from 420ms to 38ms.
Turn this animation into a dense-GOP scrubbable 1080p MP4 and make it safe on iPhone Safari.
```

## Related

[visual-skills](https://github.com/smixs/visual-skills): an AI film director for video and image prompts.

## License

Licensed under [CC BY 4.0](LICENSE) (attribution required — see [NOTICE](NOTICE)).

<p align="center">
  <sub><a href="LICENSE">CC BY 4.0</a> · made by <a href="https://github.com/smixs">Serge Shima</a></sub>
</p>
