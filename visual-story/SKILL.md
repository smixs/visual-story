---
name: visual-story
license: CC-BY-4.0 (attribution required — Serge Shima, github.com/smixs/visual-story)
description: >
  Visual storytelling skill for interactive and animated web narratives in six formats: motion
  explainer films on a shared canvas, interactive system maps with semantic zoom, animated pitch decks,
  live keynote decks, scroll-driven pages (scrollytelling), and 3D world flights where a camera travels
  through one illustrated world and rests at stops for the speaker.
  Use when the user asks for a pitch deck, keynote or webinar slides, an animated walkthrough of a system
  or process, a visual explainer, an interactive architecture story, a scrollytelling page, a journey
  "not like slides", a camera flying through a world, a character that moves, or frame-exact MP4 export,
  even if they do not explicitly say "visual story" or "motion".
  Do NOT use for standalone static image prompts (use image), AI video model text prompts (use video),
  raw ad campaign ideation without a visual deliverable (use creative-director), or a single utilitarian
  diagram without narrative (use diagram-design).
---

# Visual Story

This skill builds visual narratives in the browser — large, calm, proof-driven, and verified frame by frame. The caption or headline states the claim; the canvas proves it visually.

The body of this `SKILL.md` is intentionally thin so you cannot improvise a deliverable by reading it alone. The actual rules — dramaturgy, anti-clone visual direction, hybrid raster+vector compositing, format architectures, Safari GPU safety, and deterministic QA — live in the runbooks below.

## Route first — is this actually a visual-story task?

- **Standalone static image prompt** (poster, product shot, UI mockup, cutout prompt without a web narrative): use `image`.
- **AI video generator prompt** (Seedance, Kling, Veo, Sora text-to-video / image-to-video): use `video`.
- **Raw campaign ideation or ad script without a visual web artifact**: use `creative-director`.
- **Single static utilitarian diagram without story pacing or interaction**: use `diagram-design`.
- **Any visual narrative in the browser** (motion film, interactive system map, animated pitch deck, live stage keynote, scroll-driven story, or 3D world flight): continue below.

---

# Mandatory reading order — DO NOT WRITE HTML/CSS/JS WITHOUT THIS

Read the runbooks in this exact order before authoring code or assets:

### Step 0 — Pre-flight runtime & browser check → [runtime-setup.md](references/runtime-setup.md)

Verify Python 3, `agent-browser`, `cwebp` / Pillow, `ffmpeg` (when video export or scrub video is needed), and raster image generator availability before starting. Missing tools must be surfaced immediately rather than silently worked around.

### Step 1 — Always read first: Dramaturgy & Anti-Clone Gate → [dramaturgy.md](references/dramaturgy.md)

Lock the Bow & Arrow single-sentence core thesis, the Sinatra Test proof, the 5-Second Moment, the arc (`Sparkline` vs. `Kishotenketsu` with anti-fake-drama refusals), Horizontal Logic claim-headlines, 4-attribute metric discipline, Feeling Curve with one engineered peak, and the 6-axis Fingerprint Gate + one bespoke signature move.

### Step 2 — Always read second: Universal Visual & Motion Craft → [taste.md](references/taste.md)

Apply the Early Pilot Frame rule (render 1 hero frame/slide early for fast human iteration unless autonomous end-to-end delivery was requested), the `80% × 65%` hero focal bounding box, code font-size formula, grey-context + single-accent hierarchy, 8 clean frame archetypes, 6-row Motion Language Spec with `>= 0.3s` rest holds, static-frame-first 5-tier reveal cascade, and hard bans.

### Step 3 — Read ONE format runbook matching the deliverable

Pick the runbook that matches how the audience experiences the story:

- **Procedural motion film / animated explainer scene** (shared canvas, camera flight, captions, full-scheme map, process lanes) → [motion-film.md](references/motion-film.md)
- **Interactive / animated system scheme or visual explainer** (whiteboard map, semantic zoom, popovers, 1–9 guided tour) → [scheme.md](references/scheme.md)
- **Animated pitch deck / commercial story deck** (1920×1080 stage, GSAP timelines, wipe/drop/iris transitions, static raster PDF) → [deck.md](references/deck.md)
- **Live stage / webinar projector deck** (high-contrast hall typography, vertical 3:4 art, full-slide infographics, starter engine in `keynote/`) → [keynote.md](references/keynote.md)
- **Scroll-driven narrative page (scrollytelling)** (scroll-linked timeline, 4+ alternating spatial pacing patterns, static-frame survivability, dense-GOP scrub video) → [scroll-story.md](references/scroll-story.md)
- **3D world flight** (one world instead of slides, camera route with stops for the speaker, puppets on joints, loading on the way, engine and checks in `world/`) → [world.md](references/world.md)

### Step 4 — Task-shaped runbooks (load every file that applies)

- **Visual direction, Style Roulette & Comp-Led Pipeline** (cryptographic `scripts/style-roulette.py` 3-axis default + `--deep` 5-axis lock, 1–3 reference DNA extraction, and `Style Image -> Layout Comp Image -> Code` workflow; mandatory whenever no existing brand style is supplied) → [style-synthesis.md](references/style-synthesis.md)
- **Hybrid raster + vector + procedural motion + raster loops** (3-tier raster auto-resolver, 5-slot color-locked prompt template, RGBA cutout actors, 3–6 layer parallax, looping WebP/GIF/sprite nodes, full-slide poster infographics, characters cut into layers and moved at the joints) → [hybrid-media.md](references/hybrid-media.md)
- **Mobile & Safari GPU safety** (3-layout responsive architecture + iPhone Safari 3× DPR GPU crash protection) → [responsive.md](references/responsive.md)
- **MP4 / dense-GOP video capture** (frame-exact headless rendering, `-g 1` / `-g 6` scrubbable encoding, sound, animated WebP loops) → [video-export.md](references/video-export.md)
- **Static hosting & cache-busted deployment** (Cloudflare Pages, custom subdomains, `?v=` cache-busting, crisp scannable QR codes, link previews) → [publish.md](references/publish.md)
- **Concrete gold-standard recipes** (reference skeletons and reusable patterns) → [examples.md](references/examples.md)

### Step 5 — Mandatory verification before delivery → [qa.md](references/qa.md)

Never report "done" by reading code alone. Run the gates in batch before delivery:

1. `python3 scripts/story-lint.py --mode <auto|deck|keynote|film|scheme|scroll|world> <target>` — zero violations.
2. `python3 scripts/pack-assets.py <assets-dir> [--expect-alpha]` — true alpha verified, GPU megapixel budget checked, WebP packed.
3. Headless `agent-browser` frame capture across desktop, mobile, and `?print=1`, reviewed visually on contact sheets with zero console errors. A world flight has its own `world/scripts/check.py` and `capture.py`.
4. For anything that moves: the whole MP4 watched by a model that understands video, as a hint for the human who decides.

---

*Author: Serge Shima ([t.me/aimastersme](https://t.me/aimastersme) · [sergeshima.com](https://sergeshima.com) · [aimasters.me](https://aimasters.me)) · License: CC BY 4.0 — attribution required · Source: [smixs/visual-story](https://github.com/smixs/visual-story)*
