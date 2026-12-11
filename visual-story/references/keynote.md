# Live Stage & Webinar Keynote Deck

A browser-native live talk deck engineered for large halls and low-contrast projectors. Priority #1 is back-row legibility: large condensed grotesque display type, disciplined margins, zero cropping, zero overlap, clean QR codes, and visual verification of every slide before stepping on stage. For GSAP-shutter investor pitch decks with raster PDFs, see [deck.md](deck.md).

All starter engine files, scripts, reference exemplars, and specialized QA specs live in [`../keynote/`](../keynote/).

## 1. Workflow Overview

Full step-by-step production pipeline → [keynote/references/pipeline.md](../keynote/references/pipeline.md). In brief:

1. **Brief & Dramaturgy:** Capture audience, hall size, projector aspect, style direction, and QR destinations. Lock the Bow & Arrow thesis and Horizontal Logic claim-headlines ([dramaturgy.md](dramaturgy.md)).
2. **Slide Data (`site/deck.js`):** Author the `SLIDES` array (claim titles without trailing periods, bold key technical terms, concise bullets `<= 25` words/slide, full spoken prose in `notes`). Run `node --check site/deck.js` and `python3 scripts/story-lint.py --mode keynote site/deck.js`.
3. **Technical Accuracy Review:** For engineering or technical talks, run an adversarial technical pass ([keynote/references/tech-critic-spec.md](../keynote/references/tech-critic-spec.md)) before locking slides.
4. **Hybrid Visuals:**
   - Right-column illustrations: generate **vertical `3:4`** artwork locked to the slide palette ([hybrid-media.md](hybrid-media.md), [keynote/references/style-swiss-poster.md](../keynote/references/style-swiss-poster.md)). Never drop a landscape `16:9` image into a vertical portrait column.
   - Complex multi-stage pipelines: generate full-slide `1536×1024` illustrated poster infographics (`kind: "info"`, [keynote/references/infographics.md](../keynote/references/infographics.md)). Never turn simple bullet lists or tables into images.
5. **Layout & Motion QA:** Copy [`keynote/assets/deck-template/`](../keynote/assets/deck-template/), verify every slide against [keynote/references/layout-qa-spec.md](../keynote/references/layout-qa-spec.md) and [keynote/references/motion-acceptance.md](../keynote/references/motion-acceptance.md).
6. **Capture, Pack & Deploy:**
   - `keynote/scripts/shoot-all.sh <project>` -> visually inspect the full contact sheet `all.jpg`.
   - `keynote/scripts/build.sh <project> <out>` -> WebP packing + `?v=` cache-busting + `_headers`.
   - `keynote/scripts/deploy.sh <out> <pages-project>` -> Cloudflare Pages deploy with retry.

## 2. Non-Negotiable Hall Rules

Full rules with TWI Whys → [keynote/references/rules.md](../keynote/references/rules.md). Most frequent failure modes:

- **Small or broken typography:** Maintain one consistent type scale across regular slides (`title ~6vw`, `body ~2.5vw`, `dense tables ~2vw` at `1600×900`; never split a word across lines with `hyphens: none; word-break: normal`).
- **Cropped artwork:** Always display illustrations and infographics whole (`object-fit: contain`), never clipped.
- **Collisions & UI noise:** Zero text or QR overlapping imagery (QR codes live cleanly inside the text column), zero decorative circles/lines/badges over content, zero "scan the QR" filler under QR codes.
- **Slide focus:** Maximum one idea and one visual (either one portrait illustration OR one full-slide infographic, never both). Dense tables and catalogs stay pure text with no distracting image.
- **No internal junk:** Strip internal project codenames and `"TALK / date"` metadata clutter from the cover.

## 3. Keynote Bundle Map (`../keynote/`)

| Path | Purpose |
|---|---|
| `keynote/assets/deck-template/` | Dependency-free deck engine (`index.html`, `deck.js`, `deck.css`, `extra.css`, `motion.css`, `motion.js`, `hud.js`, `fonts.css`, local `Oswald` + `Manrope` woff2) |
| `keynote/assets/etalon-*.{png,jpg}` | Clean visual exemplars (plain table slide + text-left/vertical-art-right split) |
| `keynote/references/pipeline.md` | End-to-end production sequence from voice notes/brief to live link |
| `keynote/references/rules.md` | Hall readability, typography, layout, media, QR, and motion rules with Whys |
| `keynote/references/style-swiss-poster.md` | Swiss poster light & dark theme tokens and color-locked prompt prefixes |
| `keynote/references/infographics.md` | Full-slide illustrated infographic spec rules and arrow-direction discipline |
| `keynote/references/layout-qa-spec.md` | Slide-by-slide layout acceptance criteria and blind critic protocol |
| `keynote/references/motion-acceptance.md` | 60 fps transition performance, interruptibility, and subtle live-strip spec |
| `keynote/references/tech-critic-spec.md` | Adversarial technical fact-check protocol for engineering talks |
| `keynote/references/gotchas.md` | Real-world pitfalls: sandboxed browsers, parallel builds, cache-busting, wrangler |
| `keynote/scripts/build.sh` | Converts images to WebP, writes `_headers`, invokes `cache-bust.py` |
| `keynote/scripts/cache-bust.py` | Appends `?v=<timestamp>` to all JS image templates and CSS/JS tags |
| `keynote/scripts/shoot-all.sh` | Captures every slide at `1600×900` via `agent-browser` + builds `all.jpg` contact sheet |
| `keynote/scripts/deploy.sh` | Deploys built `dist/` to Cloudflare Pages with automatic retry |

## 4. Slide Data Schema (`deck.js`)

Supported slide fields: `theme` (`"light"` | `"dark"`), `kind` (`"cover"` | `"closing"` | `"dense"` | `"info"` | `"triptych"`), `img`, `title` (`<em>` for accent highlight, no trailing period), `lead`, `formula`, `list`, `steps`, `cols`, `table`, `grid`, `foot`, `byline`, `qr` (`[[id, shortLabel, domain]]` loading `qr/<id>.svg`), `hud` (`1` for live terminal HUD), `shot` (`true` for wide product screenshot), `notes` (speaker script, excluded from visible word count).

**Key point:** When editing `SLIDES` programmatically, match slides by `img` filename or slide ID rather than `title`, because titles are frequently refined during copy passes.

---

*Author: Serge Shima ([t.me/aimastersme](https://t.me/aimastersme) · [sergeshima.com](https://sergeshima.com) · [aimasters.me](https://aimasters.me)) · License: CC BY 4.0 — attribution required · Source: [smixs/visual-story](https://github.com/smixs/visual-story)*
