<p align="center">
  <img src="assets/hero.webp" width="100%" alt="Visual Story: your coding agent turns a complex idea into a motion film, a deck or a live map">
</p>

<p align="center">
  <a href="#install"><img alt="Claude Code skill" src="https://img.shields.io/badge/Claude_Code-skill-FF1E9A?style=for-the-badge&labelColor=0B0A0F"></a>
  <a href="#install"><img alt="Codex ready" src="https://img.shields.io/badge/Codex-ready-C6FF33?style=for-the-badge&labelColor=0B0A0F"></a>
  <a href="https://memory.iva-agent.com"><img alt="Live demo" src="https://img.shields.io/badge/live_demo-memory.iva--agent.com-7D39EB?style=for-the-badge&labelColor=0B0A0F"></a>
  <a href="LICENSE"><img alt="CC BY 4.0 license" src="https://img.shields.io/badge/license-CC_BY_4.0-00E5FF?style=for-the-badge&labelColor=0B0A0F"></a>
</p>

<h3 align="center">Your coding agent turns a complex idea into a motion film, a deck or a live map.<br>Checked frame by frame. Shipped as a link.</h3>

<p align="center">
  <a href="#gallery"><b>Gallery</b></a> ·
  <a href="#three-skills-one-pipeline"><b>Three skills</b></a> ·
  <a href="#how-the-agent-works"><b>How it works</b></a> ·
  <a href="#install"><b>Install</b></a> ·
  <a href="#whats-inside"><b>Runbooks</b></a> ·
  <a href="README.ru.md"><b>Русский</b></a>
</p>

## Gallery

Real outputs, not mockups. Every one was built by an agent following this skill.

<table>
<tr>
<td colspan="2" valign="top"><a href="https://cgrowth.majento.ai"><img src="assets/gallery-07-world-flight.webp" width="100%" alt="3D world flight: the camera travels through one drawn world and rests where the speaker talks"></a></td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://memory.iva-agent.com"><img src="assets/gallery-01-motion-film.webp" width="100%" alt="Motion film: one canvas, a flying camera, one caption per beat"></a></td>
<td width="50%" valign="top"><img src="assets/gallery-02-process-film.webp" width="100%" alt="Process film: swimlanes and tokens running through a real pipeline"></td>
</tr>
<tr>
<td width="50%" valign="top"><img src="assets/gallery-03-pitch-deck.webp" width="100%" alt="Pitch deck: slides that assemble themselves, plus a PDF export"></td>
<td width="50%" valign="top"><a href="https://visual.majento.ai"><img src="assets/gallery-04-live-keynote.webp" width="100%" alt="Live keynote: a 13-slide webinar deck in live HTML"></a></td>
</tr>
<tr>
<td width="50%" valign="top"><img src="assets/gallery-05-system-map.webp" width="100%" alt="System map: the whole picture from afar, details on zoom, guided tours"></td>
<td width="50%" valign="top"><img src="assets/gallery-06-phones.webp" width="100%" alt="The same film on phones, portrait and landscape"></td>
</tr>
</table>

<p align="center">
  <b>Open them live:</b> <a href="https://cgrowth.majento.ai">3D world flight</a> · <a href="https://memory.iva-agent.com">motion film</a> · <a href="https://visual.majento.ai">keynote deck</a><br>
  <sub>Scroll stories, the sixth format, follow <a href="visual-story/references/scroll-story.md"><code>scroll-story.md</code></a>.</sub>
</p>

## Three skills, one pipeline

<p align="center">
  <img src="assets/three-skills.webp" width="100%" alt="Three skills, one pipeline: creative-director finds the idea, visual-skills directs the shots, visual-story builds the film">
</p>

Each skill works on its own. Chained, they take a brief all the way to a finished film.

| Step | Skill | What it does | Ask your agent |
|---|---|---|---|
| **01 Idea** | [creative-director](https://github.com/smixs/creative-director-skill) | Finds the angle nobody tried: 20 methods, 571 award cases, honest scoring | *"Find three ideas for a film about our onboarding"* |
| **02 Shots** | [visual-skills](https://github.com/smixs/visual-skills) | Writes image and video prompts like an art director and a film director | *"Write image prompts for the key frames of idea #2"* |
| **03 Story** | **visual-story** (you are here) | Builds the motion film, deck or live map, checks it frame by frame, ships a link | *"Turn it into a 60-second motion film and send me the link"* |

Install all three:

```bash
npx skills add smixs/creative-director-skill
npx skills add smixs/visual-skills
npx skills add smixs/visual-story
```

Then give the agent one brief and let it pass the work along:

> Use **creative-director** to find the idea for a 60-second film about how our memory works. Take the strongest one to **visual-skills** and write image prompts for the key frames. Then use **visual-story** to assemble a motion film, check every frame and send me the link.

## How the agent works

<p align="center">
  <img src="assets/steps.webp" width="100%" alt="Ask, script, proof, batches, ship">
</p>

1. **Ask.** The agent checks its tools, then locks the core thesis, the arc, the feeling curve and a visual fingerprint.
2. **Script.** Scenes, slides or scroll beats as a table of claim headlines. It waits for your approval.
3. **Proof.** One hero scene or slide built completely and shown early, so feedback is cheap.
4. **Batches.** The rest in batches of two or three, raster and vector assets locked to one palette.
5. **Ship.** `story-lint.py`, `pack-assets.py` and headless `agent-browser` frame checks on desktop, mobile and `?print=1`. Then a live link, an MP4 or a PDF.

## Why it looks different

- **Six formats, one router.** `world` (one 3D world instead of slides, with a ready engine), `motion-film`, `scheme`, `deck`, `keynote` (a projector-ready stage engine with a starter template) and `scroll-story` (four or more alternating spatial patterns).
- **Dramaturgy before layout** ([`dramaturgy.md`](visual-story/references/dramaturgy.md)). Bow & Arrow thesis, Sinatra Test, Sparkline or Kishotenketsu arc, claim headlines, one engineered peak on the feeling curve, and a 6-axis Fingerprint Gate so no two outputs look like the same dark AI template.
- **Hybrid raster and vector** ([`hybrid-media.md`](visual-story/references/hybrid-media.md)). RGBA cutout actors over SVG and GSAP tracks, 3 to 6 layer parallax, looping WebP nodes with a static print frame, and a 5-slot prompt template locked to your hex palette.
- **Style Roulette** ([`style-synthesis.md`](visual-story/references/style-synthesis.md) + [`style-roulette.py`](visual-story/scripts/style-roulette.py)). A cryptographic pick of medium, studio grammar and color energy, so the agent escapes its default look. Then `style image → layout comp → live HTML`.
- **Deterministic gates** ([`visual-story/scripts/`](visual-story/scripts/)). `story-lint.py` catches hedging, trailing periods in headlines, banned fonts and CSS, bare numbers and word overload. `pack-assets.py` catches fake transparency and GPU-heavy images before iPhone Safari crashes.

## What's inside

The skill lives in [`visual-story/`](visual-story/). The entry point is a thin router, [`visual-story/SKILL.md`](visual-story/SKILL.md), that sends the agent to the right runbook:

| Runbook / Script | What it covers |
|---|---|
| [`runtime-setup.md`](visual-story/references/runtime-setup.md) | pre-flight check for Python 3, `agent-browser`, `cwebp`/Pillow, `ffmpeg`, and an image generator |
| [`dramaturgy.md`](visual-story/references/dramaturgy.md) | Bow & Arrow thesis, Sinatra Test, Sparkline vs. Kishotenketsu, Horizontal Logic, Feeling Curve, 6-axis Fingerprint Gate |
| [`taste.md`](visual-story/references/taste.md) | Early Pilot Frame rule, 80%×65% hero box, 8 frame archetypes, 6-row Motion Language Spec, hard bans with TWI Whys |
| [`hybrid-media.md`](visual-story/references/hybrid-media.md) | 3-tier raster auto-resolver, 5-slot color-locked prompt template, 4 hybrid raster+vector+loop composition patterns |
| [`style-synthesis.md`](visual-story/references/style-synthesis.md) | cryptographic Style Roulette, 1 to 3 reference DNA extraction, and the `Style Image -> Layout Comp Image -> Code` pipeline |
| [`style-roulette.py`](visual-story/scripts/style-roulette.py) | cryptographic 3-axis and `--deep` 5-axis visual style synthesizer with WCAG hex tokens |
| [`motion-film.md`](visual-story/references/motion-film.md) | pure-function-of-time scenes, 2.2 wps speech timing, 20/15/45/20% budget, one stage object, camera, captions, full-scheme map |
| [`scheme.md`](visual-story/references/scheme.md) | interactive system map data model, camera, semantic zoom, popovers, legibility checks |
| [`deck.md`](visual-story/references/deck.md) | GSAP slide timelines, wipe/drop/iris transitions, auto-fit headlines, raster PDF export |
| [`keynote.md`](visual-story/references/keynote.md) | live hall projector decks + [`keynote/`](visual-story/keynote/) starter engine, scripts, and QA specs |
| [`world.md`](visual-story/references/world.md) + [`world/`](visual-story/world/) | camera flight through one 3D world with stops for the speaker: engine on three.js, chapters that load on the way, characters on joints, checks for jumps, slow networks and touch |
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
/plugin install visual-story@visual-story
```

Or by hand:

```bash
git clone https://github.com/smixs/visual-story.git /tmp/visual-story
cp -R /tmp/visual-story/visual-story ~/.claude/skills/visual-story
```

Works in Claude Code, Codex and any agent that reads `SKILL.md`.

## Ask for it

```text
Make an animated explainer of how our support bot routes a message. I'll click through it on a webinar.
Build a 10-slide pitch deck in our brand with transitions, hybrid raster cutouts, and a static PDF.
Create a scroll-driven visual story explaining how our edge cache cuts p99 latency from 420ms to 38ms.
Turn this animation into a dense-GOP scrubbable 1080p MP4 and make it safe on iPhone Safari.
```

## License

[CC BY 4.0](LICENSE). Attribution required, see [NOTICE](NOTICE).

<p align="center">
  <sub>Made by <a href="https://github.com/smixs">Serge Shima</a> · <a href="https://github.com/smixs/creative-director-skill">creative-director</a> · <a href="https://github.com/smixs/visual-skills">visual-skills</a> · visual-story</sub>
</p>
