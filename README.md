<p align="center">
  <img src="assets/hero.webp" width="100%" alt="visual-story: explain a complex system with motion">
</p>

<p align="center">
  <a href="https://memory.iva-agent.com"><img alt="Live demo" src="https://img.shields.io/badge/live_demo-memory.iva--agent.com-a4dc55?style=for-the-badge&labelColor=0e1611"></a>
  <a href="https://docs.claude.com/en/docs/agents/agent-skills"><img alt="Claude Code skill" src="https://img.shields.io/badge/Claude_Code-skill-D97757?style=for-the-badge&logo=claude&logoColor=white&labelColor=0e1611"></a>
  <a href="#install"><img alt="Codex ready" src="https://img.shields.io/badge/Codex-ready-f2f5ee?style=for-the-badge&labelColor=0e1611"></a>
  <a href="LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-368ad2?style=for-the-badge&labelColor=0e1611"></a>
  <a href="https://github.com/smixs/visual-story/stargazers"><img alt="GitHub stars" src="https://img.shields.io/github/stars/smixs/visual-story?style=for-the-badge&logo=github&color=a4dc55&labelColor=0e1611"></a>
</p>

<p align="center">
  <b>Scene films · interactive system maps · pitch decks</b><br>
  A skill that teaches your coding agent to build them, check every frame and ship them to a link.
</p>

<p align="center">
  <a href="#what-it-builds">Examples</a> ·
  <a href="#install">Install</a> ·
  <a href="#whats-inside">Runbooks</a> ·
  <a href="README.ru.md">Русский</a>
</p>

<p align="center">
  <a href="https://memory.iva-agent.com"><img src="assets/scene-film.webp" width="100%" alt="A scene film built with the skill: days fold into weeks, weeks into months, months into a year"></a>
</p>

Works in Claude Code, Codex and any agent that reads `SKILL.md`. Everything in it came out of real productions: what to ask before the first line of code, how to structure a film so you can scrub it, which easing to use for what, how to record it to MP4, and every pitfall we hit on the way.

## What it builds

<table>
<tr>
<td width="50%" valign="top">
<a href="https://memory.iva-agent.com"><img src="assets/full-scheme.webp" width="100%" alt="Full-scheme map: twelve scenes in rows and a QR code"></a>
<h3>Scene film</h3>
One big canvas, a camera that flies between scenes, one caption per beat, a full-scheme map with a QR code. <a href="https://memory.iva-agent.com">Watch live →</a>
</td>
<td width="50%" valign="top">
<img src="assets/process-film.webp" width="100%" alt="Process film: a draft moves through checks, a critic and a score gate">
<h3>Process film</h3>
Swimlanes, gateways and tokens running through a real pipeline. Recorded frame by frame to MP4. Client work, names removed.
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://df.majento.ai/pitch/"><img src="assets/pitch-deck.webp" width="100%" alt="Pitch deck: animated slides with wipe transitions"></a>
<h3>Pitch deck</h3>
Slides that assemble themselves, wipe, drop and iris transitions, plus a static PDF. <a href="https://df.majento.ai/pitch/">Open the deck →</a>
</td>
<td width="50%" valign="top">
<a href="https://df.majento.ai/"><img src="assets/system-map.webp" width="100%" alt="Interactive map of an agent factory"></a>
<h3>Interactive system map</h3>
The whole picture from afar, details on zoom, a popover on click, a 1–9 tour. <a href="https://df.majento.ai/">Explore the map →</a>
</td>
</tr>
</table>

**On phones too.** Three layouts instead of one squeezed by media queries: portrait gets a framed window with the caption under it, landscape gets the full canvas with floating controls.

<p align="center">
  <img src="assets/phones.webp" width="100%" alt="The same film on a phone, portrait and landscape">
</p>

## How the agent works with it

<p align="center">
  <img src="assets/steps.webp" width="100%" alt="Ask, script, proof, batches, ship">
</p>

1. **Ask.** One batch of questions: how it will be shown, the brand, the language, the data.
2. **Script.** The scenes or slides as a table; the agent waits for your yes.
3. **Proof.** One scene or slide built to the end, shown as frames.
4. **Batches.** The rest in twos and threes, each one shown.
5. **Ship.** Navigation, phone layouts, the link, the QR, the PDF or the video.

## What's inside

| Runbook | What it covers |
|---|---|
| [`motion-film.md`](references/motion-film.md) | scenes as pure functions of time, the camera, easings and timings, captions, the full-scheme map, process films |
| [`scheme.md`](references/scheme.md) | data model of an interactive map, camera, semantic zoom, popovers, legibility checks |
| [`deck.md`](references/deck.md) | GSAP slide timelines, wipe/drop/iris transitions, auto-fit headlines, raster PDF export |
| [`video-export.md`](references/video-export.md) | frame-exact MP4 recording, formats, sound, preview loops |
| [`responsive.md`](references/responsive.md) | portrait, landscape and tablet layouts for a 16:9 canvas |
| [`publish.md`](references/publish.md) | Cloudflare Pages, a custom subdomain, QR codes that scan |
| [`qa.md`](references/qa.md) | any frame by URL, contact sheets, the frame checklist |
| [`taste.md`](references/taste.md) | taste rules: color, type, motion, text on the canvas |
| [`examples.md`](references/examples.md) | the reference works above and what to borrow from each |

Every runbook ends with a pitfall table: symptom, cause, the right step.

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
git clone https://github.com/smixs/visual-story.git ~/.claude/skills/visual-story
```

## Ask for it

```text
Make an animated explainer of how our support bot routes a message. I'll click through it on a webinar.
Turn this animation into a 1080p video for YouTube.
A 10-slide pitch deck in our brand, with strong transitions and a PDF to send around.
Make the film work on phones.
```

## A few rules it lives by

- The picture is big, the code is small.
- One caption per beat, one line long.
- Motion explains a change, or it isn't there.
- Every number has a noun: not "8 cards" but "up to 8 cards with new facts per model call".
- Nothing that is obvious without words. A QR code needs no "scan me".

## Related

[visual-skills](https://github.com/smixs/visual-skills): an AI film director for video and image prompts.

<p align="center">
  <sub><a href="LICENSE">MIT</a> · made by <a href="https://github.com/smixs">Serge Shima</a></sub>
</p>
