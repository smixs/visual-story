# Swiss Modernist Poster Theme (Light & Dark)

A high-contrast editorial poster aesthetic engineered for bright and dim conference halls: warm cream paper, bold monochrome halftone/engraving focal objects, crisp hairline structure, and two restrained geometric accents. Alternate light and dark chapters to maintain visual energy across long talks.

## Light Theme Tokens
- `--paper: #EDE8DC` (canvas surface)
- `--ink: #141414` (primary text & strokes — never pure `#000000`)
- `--teal: #3EB5BF` (primary accent; `#14757D` for small light-mode text contrast)
- `--coral: #E85A3C` (secondary accent; `#B93320` for small light-mode text contrast)
- `--grey: #8A867C` (secondary structural rules only)

## Dark Theme Tokens
- `--night: #101012` (dark chapter canvas surface)
- `--paper: #EDE8DC` (primary foreground text & strokes)
- `--teal-dark: #4CC9D3` (brightened teal accent on dark ground)
- `--coral-dark: #FF4D3D` (brightened coral accent on dark ground)
- `--yellow: #F2B33D` (rare single-marker highlight)

## Typography & Composition (`1600×900`)
- **Headlines:** Condensed grotesque (`Oswald`), uppercase, `96–120px` (`~6vw`). Emphasize at most 1–3 words with `<em>` accent color.
- **Body:** Neutral grotesque (`Manrope`), `40–48px` (`~2.5vw`), never below `28px` even in dense tables. QR captions `>= 24px`.
- **Contrast:** `~14:1` (`--ink` on `--paper` and `--paper` on `--night`). Zero tiny footers or clutter badges.
- **Split layout:** Left text column (`~60%`), right vertical `3:4` focal illustration (`~37vw × 49vw`, `object-fit: contain`).
- **Chapter rhythm:** Alternate light and dark themes across major talk sections (e.g., dark cover -> light preparation -> dark runtime/architecture -> light verification -> dark finale).

## Color-Locked Prompt Prefixes (`3:4` Portrait Illustrations)

### Light Slide Prefix
```text
Swiss modernist poster collage on flat cream paper (#EDE8DC). One large central object rendered as high-contrast black-and-white halftone engraving or cutout photo. Behind it at most one flat geometric shape in teal (#3EB5BF) or coral-red (#E85A3C) and minimal crisp black schematic lines. Bold, clean, generous empty margin. No text, no letters, no small details, no logos. Vertical 3:4 portrait framing.
```

### Dark Slide Prefix
```text
Minimal dark editorial poster on flat near-black background (#101012). One large central object in low-key monochrome engraving, split-toned left half teal (#4CC9D3) and right half coral-red (#FF4D3D). Crisp flat geometric blocks, generous empty margin. No text, no letters, no small details, no neon glow, no logos. Vertical 3:4 portrait framing.
```

---

*Author: Serge Shima ([t.me/aimastersme](https://t.me/aimastersme) · [sergeshima.com](https://sergeshima.com) · [aimasters.me](https://aimasters.me)) · License: CC BY 4.0 — attribution required · Source: [smixs/visual-story](https://github.com/smixs/visual-story)*
