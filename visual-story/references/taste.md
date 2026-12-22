# Universal Visual & Motion Craft

Craft rules distilled from real productions across films, maps, pitch decks, live keynotes, and scroll stories. Every rule carries its **Key Point** and **Why** so edge cases are resolved from first principles rather than guesswork.

## 1. Workflow & Early Pilot Frame Rule

- **Step:** Build **1 hero frame, scene, or slide completely** (typography, imagery, motion, captions) and show it to the human **before** building the remaining scenes or running heavy critic loops.
- **Key point:** Show the live frame or preview early so the human can react immediately. Only proceed autonomously to final delivery when the user explicitly asks for end-to-end unattended completion (e.g., "finish everything and deploy without stopping").
- **Why:** Creative direction is an iterative loop with the human. A style mismatch caught on slide 1 takes two minutes to fix; caught on slide 14, it forces a full rewrite and wastes tokens.
- **Batches after pilot approval:** Build remaining beats in batches of 2–3, checking frames visually before moving on.
- **Data hygiene:** Use fictional names, messages, and sums for public examples; pull real product metrics exclusively from sources the user explicitly provided. Never fabricate metrics. Facts of general knowledge (months, percents, history) need a named source in a note next to the script, and the owner confirms them.

---

## 2. Spatial Geometry & Typography Math

### Hero Focal Bounding Box (`80% × 65%`)
- **Step:** Confine the primary visual focal assembly (diagram, cutout actor, metric monument, or chart) inside the central **80% width × 65% height** safe zone of the stage.
- **Key point:** Reserve the remaining perimeter for display headline, caption bar, and generous breathing margin.
- **Why:** Projectors overscan edges by 3–5%, mobile notches intrude on borders, and human peripheral vision loses detail when focal graphics touch viewport edges.

### Code Block Font-Size Formula
When showing code, terminal output, or config snippets inside a visual frame, calculate the exact font size instead of guessing:

```text
fontSize = min(maxFont, floor(0.8 * containerWidth / (0.6 * maxLineChars)))
```

- **Key point:** Image large, code small — keep code snippets short (`<= 6 lines`, `<= 48 chars/line`) so `fontSize` never drops below legible threshold (`>= 18px` desktop, `>= 24px` hall projector).
- **Why:** Monospace glyphs average ~`0.6 × fontSize` in width. Computing size from `maxLineChars` guarantees zero horizontal overflow and zero mid-token wrapping.

### Grey Context + Single Claim Accent
- **Step:** Render supporting structure (gridlines, inactive nodes, secondary labels, baseline bars) in muted neutral tones (`#6B7280` / `20–45%` ink opacity), and reserve **one high-contrast accent color** strictly for the active claim, delta, or focal proof.
- **Key point:** A second accent is allowed only when encoding an explicit semantic opposition (e.g., before/after, error/pass, two distinct actors).
- **Why:** Pre-attentive visual processing locks onto a single chromatic outlier in under 100 ms. When every box is brightly colored, nothing has priority.

### Typography Hierarchy
- **Palette & theme:** Match the product's actual brand site (light theme if the product site is light) unless the user requests an intentional contrast.
- **Typefaces:** Pair clean, disciplined grotesques (e.g., `Manrope` for body/annotations, condensed grotesque like `Oswald` for hall headlines, or an editorial pairing chosen in [style-synthesis.md](style-synthesis.md)).
- **No mid-word breaks:** Set `hyphens: none; word-break: normal; overflow-wrap: normal;` on display titles, labels, table cells, and QR captions. If a word does not fit, shorten the copy or adjust type scale cleanly.
- **Scale by role:** Annotations and diagram micro-labels use light/regular weights on a strict grid; deck and keynote headlines use bold, high-impact display scale legible from the back row.

---

## 3. Eight Clean Frame Composition Archetypes

Choose one primary archetype per beat so every frame has an immediate visual structure. Always keep paragraph text, numbers, and small labels in crisp HTML/SVG rather than muddy small rasterized text.

| # | Archetype | Structure | Best For |
|---|---|---|---|
| 1 | **Focal Totem** | One large hero visual (cutout, object, or illustration) centered or offset + short claim headline | Covers, product reveals, metaphor beats |
| 2 | **Split Comparison** | Clean 2-column before/after or vs. split with hairline divider, no heavy card borders | Sparkline contrast, tradeoffs, migrations |
| 3 | **Flow Spine** | Left-to-right linear pipeline (3–5 nodes) with verb+number arrows | Request lifecycles, CI/CD, agent workflows |
| 4 | **Modular Bento / Spec Grid** | Asymmetric 2–4 cell grid with one dominant focal cell and quiet metadata cells | Feature ecosystems, stack inventories |
| 5 | **Layered Cutaway** | Stacked horizontal or isometric layers revealing internal depth | Architecture stacks, parallax scenes |
| 6 | **Transit Topology** | Interconnected node map with colored semantic routes and on-canvas legend | Complex multi-actor systems, feedback loops |
| 7 | **Metric Monument** | Single oversized quantified delta (`420ms -> 38ms`) with 4-attribute proof caption | Sinatra Test proof slides, investor key metrics |
| 8 | **Editorial Broadsheet** | Strong typographic headline + disciplined multi-row hairline table or dense list | Technical specs, linter matrices, reference tables |

---

## 4. Motion Language Spec & Static-Frame-First Cascade

Motion explains state change or it does not exist. Every project must define and stick to one **6-Row Motion Language Spec**:

| Parameter | Recommended Default | Why |
|---|---|---|
| **1. Primary Curve** | `cubic-bezier(0.23, 1, 0.32, 1)` (swift ease-out) for entrances; `cubic-bezier(0.77, 0, 0.175, 1)` for camera/structural travel | Linear motion feels robotic; swift ease-out lands crisply and respects audience pace. |
| **2. Enter Duration** | `350–550 ms` (elements scale from `0.92–0.96`, never from `0`, with optional slight overshoot `back.out(1.7)`) | Appearing from `0` pops jarringly; exiting (`220–300 ms`) should always be faster than entering. |
| **3. Structural Travel** | `600–1100 ms` (camera flight, slide wipe, stage morph) | Gives the eye enough time to track spatial continuity without losing orientation. |
| **4. Micro-Feedback** | `150–240 ms` (hover, focus ring, highlight pulse, caption swap) | Feels instantaneous and responsive without sluggish drag. |
| **5. Stagger Interval** | `40–80 ms` between sibling items, capped so total reveal settles `<= 900 ms` | Long staggers (`> 150 ms`) force the viewer to wait for text they are trying to read. |
| **6. Mandatory Rest Hold** | **`>= 300 ms` (0.3 s)** of visual stillness after a beat settles before the next motion begins | Human visual working memory needs a quiet beat to register the new state; continuous overlapping motion causes cognitive overload. |

### Static-Frame-First 5-Tier Reveal Cascade
Design every beat so its **resting static frame** passes print/screenshot legibility first, then layer motion strictly in this priority order (never animate more than **3 simultaneous elements**, because human visual working memory tracks at most 3–4 independent moving objects at once):

1. **Tier 1 — Stage & Anchor:** Background/surface and persistent stage object settle first.
2. **Tier 2 — Claim Headline:** Primary title enters cleanly (`translateY(8–16px)` + opacity or mask wipe).
3. **Tier 3 — Primary Mechanism:** Core diagram, cutout actor, or metric monument animates (lines draw with `pathLength=1` before arrowheads appear at `k >= 0.985`, strictly left-to-right in reading order).
4. **Tier 4 — Proof & Annotations:** Supporting labels, deltas, and verb+number edge callouts lock in.
5. **Tier 5 — Ambient Life (Optional):** Subtle GPU-only loop (e.g., slow dash flow along active wire, blinking terminal cursor) that **pauses off-screen** and **stops completely** under `prefers-reduced-motion: reduce` and `?print=1`.

---

## 5. Hard Bans (With Toyota TWI Whys)

| Ban | Key Point | Why |
|---|---|---|
| **Zero hedging / caveats** | Ban `approximately`, `roughly`, `arguably`, `maybe`, `perhaps`, `sort of`, `kind of`, `примерно`, `около`, `возможно`, `вероятно`, `кажется`, `по сути`, `как бы`, `"still growing"`, parenthetical excuses. | A visual story is not a legal disclaimer. Hedging weakens authority and wastes precious headline/caption space. Put nuance in speaker notes. |
| **Zero trailing periods on headlines** | Display titles (`<h1>`, `<h2>`, slide `title`) never end with `.`. | Trailing periods break display visual rhythm and read like pasted prose paragraphs. |
| **Zero filler under QR codes** | Show only the crisp QR code and a 1–3 word destination title/domain (e.g., `Live Demo` or `github.com/org/repo`). Never write `"Scan the QR code"`, `"Point your camera"`, or `"Отсканируйте"`. | Everyone knows how a QR code works. Instructional filler adds clutter and looks amateur. |
| **Zero `Unbounded` font** | Never load or reference the `Unbounded` typeface. | Its stretched wide proportions break grid alignment, inflate headline line-wraps, and read as a dated template cliché. |
| **Zero `transition: all`** | Always list explicit compositor-safe properties (`transition: transform 400ms ..., opacity 400ms ...`). | `transition: all` triggers unintended layout/paint transitions (width, height, border, box-shadow), causing layout thrashing and dropped frames on 60–120 Hz screens. |
| **Zero colored `border-left` callout stripes** | Never decorate cards, list items, or nodes with a 3–6 px vertical colored accent stripe on the left edge. *(Full-screen animated wipe shutters during slide transitions are motion, not card borders, and are allowed.)* | Left-edge accent bars are the #1 visual tell of generic AI-generated UI templates. Separate blocks with whitespace, subtle surface tone, hairline rules, or typography. |
| **Zero bare numbers** | Never display a standalone number without an adjacent noun/unit and context. | `"8"` or `"42%"` alone forces the viewer to guess what is being counted and when. |
| **Zero decorative UI noise** | No floating random circles, meaningless glowing blobs, or stray lines overlapping content. | Decorative shapes compete with real data for pre-attentive focus and cause overlap bugs across aspect ratios. |

---

*Author: Serge Shima ([t.me/aimastersme](https://t.me/aimastersme) · [sergeshima.com](https://sergeshima.com) · [aimasters.me](https://aimasters.me)) · License: CC BY 4.0 — attribution required · Source: [smixs/visual-story](https://github.com/smixs/visual-story)*
