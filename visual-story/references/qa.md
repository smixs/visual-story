# Verification & Visual QA

A visual story is never "done" by reading HTML/CSS source code. Run the first three gates in a single batch at the end of each milestone (pilot, batch, and final delivery), fix every defect together, and re-verify.

---

## Gate 1: Deterministic Copy & Craft Lint (`scripts/story-lint.py`)

Run the bundled linter on the project directory or slide files:

```bash
python3 scripts/story-lint.py --mode <auto|deck|keynote|film|scheme|scroll|world> <project-dir>
```

**Must exit `0` (`PASS`).** Fails deterministically on:
1. Hedging / caveat words (RU & EN) in visible copy.
2. Trailing periods `.` on display headlines (`<h1>`, `<h2>`, `title:` fields).
3. Redundant QR instructions (`scan the qr`, `point your camera`, `отсканируйте`, etc.).
4. Banned `Unbounded` font references.
5. `transition: all` in CSS or inline styles.
6. Colored `border-left` callout stripes (`>= 3px solid`).
7. Bare standalone KPI/stat numbers without an adjacent noun/unit.
8. Visible word-count ceiling exceeded for the active mode (`deck <= 28`, `keynote <= 25`, `film <= 85 chars`, `scroll <= 65`, `scheme <= 35`, `world <= 25`).

---

## Gate 2: Asset Alpha & GPU Budget Check (`scripts/pack-assets.py`)

When the project uses raster cutouts, parallax layers, or illustrations:

```bash
python3 scripts/pack-assets.py <project>/assets/raw --out <project>/assets [--expect-alpha]
```

**Must exit `0` (`PASS`).** Verifies:
- Real RGBA alpha transparency on cutouts (rejects opaque white/grey backdrops and fake checkerboard patterns).
- Decoded megapixel footprint stays safe for iPhone Safari 3× DPR GPU memory ([responsive.md](responsive.md)).
- Converts verified PNGs to WebP (`-q 88 -alpha_q 100`).

---

## Gate 3: Headless Browser Frame Inspection (`agent-browser`)

### Deep-Link URL Support
Wire deterministic URL parameters into every deliverable from day one so QA and video capture never depend on brittle click sequences:
- **Motion film:** `?s=<scene>&t=<seconds>&paused` (plus `&clean` for panel-free framing)
- **Deck / Keynote:** `?print=1#<slide>` or `#<slide>` (plus `?lite=1` for mobile GPU-safe mode)
- **System map:** `#<node>` and `?shot=1`
- **Scroll story:** `?print=1` and scroll-position eval (`window.scrollTo(0, docHeight * p)`)
- **World flight:** `?stop=2`, `?t=12.5`; `world/scripts/capture.py` and `world/scripts/check.py` do the captures and the checks ([world.md](world.md))

### Capture Script Pattern
Serve locally on a free port, capture desktop + mobile + `?print=1` frames, and check console errors in one session:

```bash
python3 -m http.server 8765 --bind 127.0.0.1 --directory <site-dir> &
SRV_PID=$!
S="qa-$$"; OUT="$PWD/.scratch/qa"; mkdir -p "$OUT"   # a full path: agent-browser takes ".scratch/..." for a CSS selector and saves elsewhere
B="http://127.0.0.1:8765/index.html"

agent-browser --session "$S" set viewport 1600 900
agent-browser --session "$S" open "$B?s=1&t=4&paused&r=$RANDOM"
agent-browser --session "$S" wait 1200
agent-browser --session "$S" screenshot "$OUT/desktop-1600.png"

agent-browser --session "$S" set viewport 390 844
agent-browser --session "$S" open "$B?lite=1&r=$RANDOM"
agent-browser --session "$S" wait 1000
agent-browser --session "$S" screenshot "$OUT/mobile-390.png"

agent-browser --session "$S" open "$B?print=1&r=$RANDOM"
agent-browser --session "$S" wait 1200
agent-browser --session "$S" screenshot "$OUT/print-check.png"

agent-browser --session "$S" errors
agent-browser --session "$S" close
kill "$SRV_PID" 2>/dev/null || true
```

**Tip:** For keynote decks, run `keynote/scripts/shoot-all.sh <project>` to capture every slide at `1600×900` and assemble `all.jpg` automatically.

### Batch Contact Sheet Review
Combine captures into a contact sheet. ImageMagick without a configured font writes the sheet and still ends with an error, so name any font file you have:

```bash
FONT=$(find /System/Library/Fonts /usr/share/fonts -name '*.ttf' 2>/dev/null | head -1)
magick montage -font "$FONT" -label "" "$OUT"/*.png -tile 3x2 -geometry 640x360+8+8 -background '#888' "$OUT/sheet.jpg"
```

Open every contact sheet or key frame visually and verify this checklist:

- [ ] Zero overlaps: text over text, caption over artwork, QR over illustration, controls over content.
- [ ] Zero clipping at viewport edges, frame windows, or `?print=1` page boundaries.
- [ ] Zero mid-word line breaks (`hyphens: none`); desktop captions fit on one line.
- [ ] Every metric has a noun, unit, and context; zero hedging words or trailing headline periods.
- [ ] Arrows draw line-first, arrowhead-last, in one clear direction with verb+number labels.
- [ ] Local webfonts loaded cleanly (no system fallback swap) and non-Latin glyphs align evenly.
- [ ] Zero console errors or failed image decodes (`naturalWidth === 0`).
- [ ] QR codes scan cleanly (`zbarimg -q "$OUT/qr-slide.png"` prints the exact live URL).

### Required Viewports
- **Desktop:** `1600×900`, `1280×800`
- **Tablet:** `768×1024`, `1024×768`
- **Phone:** `375×667`, `390×844`, `430×932` (portrait) and `667×375`, `844×390` (landscape)
- **Static / Print:** `?print=1` at `1920×1080` (decks) or full-page print view (scroll stories)

---

## Gate 4: The Whole Video, Watched by a Model (anything that moves)

Frames prove layout. They say nothing about rhythm, weight or a jump between two frames. When the story moves and a model that understands video is available:

1. Record the finished story to MP4 ([video-export.md](video-export.md), or `world/scripts/capture.py video`).
2. Send the **whole file in one request**. Do not cut it into frames: timing is what you are asking about.
3. Ask a strict question: *"You are a motion design director. Score idea, choreography, craft, legibility from 1 to 10. List every flaw with its second: jumps, sliding feet, objects hanging in the air, text that leaves too early, anatomy, two things fighting for attention."*
4. Fix the causes that you can confirm with your own eyes at the named second. Discard the rest: such models also report flaws that are not there.
5. Ask once per version and do not chase the number. In one trial four real flaws were fixed between two reviews, and all four scores stayed the same.

**Treat the score as a hint and the human as the judge.** The reference world was scored 6 out of 10 three times and accepted by its owner. The list of seconds was worth more than the number.

## Measure Honestly

- Open the page the way the audience will: on a slow network, with an empty cache, on the live address. A fast laptop on localhost hides every loading problem.
- Test touch with real touch events and clicks with a real mouse. A synthetic event without a pointer type passes or fails for the wrong reason.
- After publishing, confirm that the live files are the ones you just built, and only then run the checks.
- When a check has never failed, break something on purpose and see whether it notices.

## Cleanup Before Delivery

Delete temporary QA screenshots in `.scratch/`, close all `agent-browser` sessions (`agent-browser --session "$S" close`), and terminate your local HTTP server by its exact `$SRV_PID`. `agent-browser session list` shows sessions left by a script that was killed.

---

*Author: Serge Shima ([t.me/aimastersme](https://t.me/aimastersme) · [sergeshima.com](https://sergeshima.com) · [aimasters.me](https://aimasters.me)) · License: CC BY 4.0 — attribution required · Source: [smixs/visual-story](https://github.com/smixs/visual-story)*
