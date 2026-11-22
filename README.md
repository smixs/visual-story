<div align="right"><strong>En</strong> | <a href="README.ru.md">Ru</a></div>

# visual-story

**Explain a complex system with motion.** A skill that teaches your coding agent to build scene films, interactive system maps and pitch decks, check every frame and ship them to a link.

![A scene film built with the skill: days fold into weeks, weeks into months, months into a year](assets/scene-film.gif)

[![skills.sh](https://skills.sh/b/smixs/visual-story)](https://skills.sh/smixs/visual-story)
[![Claude Skill](https://img.shields.io/badge/Claude-Skill-blueviolet?style=flat-square)](https://docs.claude.com/en/docs/agents/agent-skills)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue?style=flat-square)](LICENSE)

Works in Claude Code, Codex and any agent that reads `SKILL.md`. Everything in it came out of real productions: what to ask before the first line of code, how to structure a film so you can scrub it, which easing to use for what, how to record it to MP4, and every pitfall we hit on the way.

## What it builds

<table>
<tr>
<td width="50%" valign="top">

**Scene film**<br>
One big canvas, a camera that flies between scenes, one caption per beat, a full-scheme map with a QR code.
[Watch live →](https://memory.iva-agent.com)

<img src="assets/full-scheme.webp" alt="Full-scheme map: twelve scenes in rows and a QR code">

</td>
<td width="50%" valign="top">

**Process film**<br>
Swimlanes, gateways and tokens running through a real pipeline. Recorded frame by frame to MP4. Client work, names removed.

<img src="assets/process-film.gif" alt="Process film: a draft moves through checks, a critic and a score gate">

</td>
</tr>
<tr>
<td width="50%" valign="top">

**Pitch deck**<br>
Slides that assemble themselves, wipe, drop and iris transitions, plus a static PDF.
[Open the deck →](https://df.majento.ai/pitch/)

<img src="assets/pitch-deck.gif" alt="Pitch deck: animated slides with wipe transitions">

</td>
<td width="50%" valign="top">

**Interactive system map**<br>
The whole picture from afar, details on zoom, a popover on click, a 1–9 tour.
[Explore the map →](https://df.majento.ai/)

<img src="assets/system-map.webp" alt="Interactive map of an agent factory">

</td>
</tr>
</table>

**On phones too.** Three layouts instead of one squeezed by media queries: portrait gets a framed window with the caption under it, landscape gets the full canvas with floating controls.

![The same film on a phone, portrait and landscape](assets/phones.webp)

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

## How the agent works with it

1. Asks what it needs in one batch: how it will be shown, the brand, the language, the data.
2. Writes the script as a table and waits for your yes.
3. Builds one scene or slide to the end and shows you frames.
4. Builds the rest in batches of two or three, showing each.
5. Assembles navigation, the phone layouts, the link, the QR, the PDF or the video.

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

## License

[MIT](LICENSE) · [Serge Shima](https://github.com/smixs)
