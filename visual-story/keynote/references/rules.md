# Live Keynote Deck Rules (With Whys)

Every rule below was forged in real conference hall runs on low-contrast projectors. Follow the **Why** so edge cases are solved from first principles.

## Readability
- **Large scale that always fits:** Headline `~6vw` (`~96px` at `1600×900`), body `~2.5vw` (`~40px`), dense tables `~2vw`. Match slide headline scale to headline lettering on full-slide infographics. **Why:** A 70+ person hall with a dim projector makes small text illegible, while oversized headings wrap awkwardly and collide with content.
- **High contrast without pure black:** Dark ink (`#141414`) on warm cream paper (`#EDE8DC`), or cream ink on near-black (`#101012`). Avoid pure `#000000`. **Why:** Pure black on white causes halation on projectors; near-black on warm paper keeps 14:1 contrast while remaining comfortable to read.
- **Zero mid-word line breaks:** Enforce `hyphens: none; word-break: normal; overflow-wrap: normal;` everywhere (headlines, lists, QR labels, table cells). If a word overflows, shorten the copy instead of breaking the word.
- **Grotesque pairing:** Tight condensed display grotesque (`Oswald`) for headlines paired with neutral readable grotesque (`Manrope`) for body text.

## Copy Discipline
- **Minimum words per slide:** Treat each slide as a visual anchor that audience members photograph — short lines (`<= 8` words per bullet, `<= 25` words per slide). Put narrative explanations in `notes`.
- **Zero hedging or trailing headline periods:** State claims cleanly and directly; omit `.` at the end of display titles.
- **Bold key technical terms:** Highlight metric names, methodologies, tools, and books with `<b>`; keep numbers and short explanations regular weight so the eye scans concepts instantaneously.
- **Canonical industry terminology:** Use exact standard engineering terms (CRAP score, Cyclomatic Complexity, Cognitive Complexity, Diff Coverage, Circular Dependencies, Property-Based Testing, Mutation Testing, DRY/KISS/YAGNI/SOLID).
- **Zero internal junk:** Remove private project codenames and `"TALK / date"` metadata clutter from covers and slides.
- **Technical fact check:** Run an adversarial technical review ([tech-critic-spec.md](tech-critic-spec.md)) before going on stage (e.g., atomic commit = one logical change, not one file; mutation testing mutates code automatically rather than being hand-written; PBT tests invariants).

## Layout
- **Visual exemplars:** Match [`../assets/etalon-clean-slide.png`](../assets/etalon-clean-slide.png) (clean table slide with no image) and [`../assets/etalon-text-image-slides.jpg`](../assets/etalon-text-image-slides.jpg) (text left, vertical 3:4 art right).
- **One idea, one visual:** Never mix a diagram and a portrait illustration on the same slide. Full-slide infographics stand alone with no redundant bullet list.
- **Never crop artwork:** Generate right-column art at **vertical `3:4`** so it fills the portrait column (`~37vw × 49vw`) with `object-fit: contain`. Landscape images forced into vertical columns crop subjects and destroy clarity.
- **Zero overlaps or UI noise:** Text and QR codes never overlap images; QR codes live strictly inside the text column. Decorative circles, semi-circles, and stray lines over content are banned.
- **Dense tables & catalogs:** Keep pure text with generous margins and zero competing illustrations.
- **UI screenshots:** Display full-width beneath the headline with `object-fit: contain` so interface details remain readable.

## Images & Compression
- **Vertical 3:4 illustrations:** Use the 3-tier raster resolver and CSS hex color lock ([../../references/hybrid-media.md](../../references/hybrid-media.md)). One bold focal object, zero small text.
- **Complex pipelines:** Use full-slide `1536×1024` illustrated poster infographics ([infographics.md](infographics.md)).
- **WebP delivery:** Pack via `keynote/scripts/build.sh` (~150 KB/image, ~4–5 MB whole deck) so the deck loads reliably over weak conference Wi-Fi.

## QR & Motion
- **QR codes:** Generate crisp vector SVGs with `segno` (error correction Q, dark modules on light plate). Keep labels to 1–3 words (`Slides`, `Repo`, `Docs`) — zero `"Scan me"` filler.
- **Motion:** Animate `transform` and `opacity` only (`<= 500ms` slide switch, `40–80ms` stagger, zero light/dark flash). Optional low-contrast bottom code strip runs via GPU `transform` only, pauses off-screen, stops under `prefers-reduced-motion: reduce`, and hides in `?print=1` ([motion-acceptance.md](motion-acceptance.md)).
- **Visual QA before delivery:** Always run `keynote/scripts/shoot-all.sh` and inspect every frame on `all.jpg` before sharing a preview or live link.

---

*Author: Serge Shima ([t.me/aimastersme](https://t.me/aimastersme) · [sergeshima.com](https://sergeshima.com) · [aimasters.me](https://aimasters.me)) · License: CC BY 4.0 — attribution required · Source: [smixs/visual-story](https://github.com/smixs/visual-story)*
