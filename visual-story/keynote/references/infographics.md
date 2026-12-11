# Full-Slide Illustrated Infographics (`kind: "info"`)

Use full-slide illustrated poster infographics when a process has more than 4–5 interacting stages (pipelines, feedback loops, multi-role hierarchies) and benefits from a unified hand-crafted visual metaphor. Keep simple bullet lists, metrics, and tables as crisp HTML text — never rasterize plain tables into images.

Generate at `1536×1024` (or `16:9` high quality) via the 3-tier raster resolver ([../../references/hybrid-media.md](../../references/hybrid-media.md)). Inspect every generated image visually for exact spelling and arrow direction; regenerate up to twice if any arrow or label drifts.

## Prompt Specification Rules (Learned From Real Failures)

1. **Dedicated headline baked in:** Because an `info` slide fills the entire stage (`object-fit: contain`) with the HTML title hidden via `.visually-hidden`, include one bold uppercase headline at the top of the poster.
2. **Large uppercase labels only:** Quote every label verbatim, once each, in heavy condensed grotesque capitals with letter height `>= 1/18` of total image height. Zero small prose paragraphs anywhere in the illustration.
3. **State EVERY arrow direction in words:** Write `"top row flows left to right with arrows pointing RIGHT; bottom return row flows right to left with every arrow pointing LEFT; no arrow between X and Y"`. **Why:** Without explicit directional words, image generators frequently invert return loops.
4. **Disambiguate literal nouns:** Translate abstract engineering terms into physical objects (`"snapshots = stacked database cylinders"`, `"commands = terminal prompt boxes"`) so the model does not draw literal photographs or crowds of people.
5. **Zero HTML text overlay:** Mount at full canvas (`object-fit: contain`) with nothing layered on top.

## STYLE-LIGHT (Prepend Verbatim to Light-Theme Infographics)

```text
Style: Swiss modernist infographic poster. Flat cream paper background #EDE8DC with subtle paper grain. Ink color #141414 for all text and lines (never pure black). Two accent colors only: teal #3EB5BF and coral-red #E85A3C, used as big flat circles, half-circles and solid rectangular blocks. Objects are high-contrast black-and-white halftone engravings or photo cut-outs, bold and large, few of them. Connections are thick 6px ink lines with solid arrowheads. Typography: heavy condensed grotesque sans-serif in capitals for labels, letter height at least 1/18 of the image height; no small text anywhere. Generous empty space, strict grid, left-to-right reading order. Print quality, matte, no gradients, no glow, no 3D, no shadows except a soft contact shadow under objects.
```

## STYLE-DARK (Prepend Verbatim to Dark-Theme Infographics)

```text
Style: minimal dark infographic poster. Near-black background #101012. Text and lines in cream #EDE8DC. Two accent colors only: teal #4CC9D3 and coral-red #FF4D3D, as flat solid rectangular blocks and big circles; objects are monochrome engravings split-toned half teal, half coral. Connections are thick 6px cream lines with solid arrowheads. Typography: heavy condensed grotesque sans-serif in capitals for labels, letter height at least 1/18 of the image height; no small text anywhere. Lots of empty space, strict grid. Matte, no gradients, no glow, no neon, no 3D.
```

## Worked Example Prompt (`DARK`)

```text
Headline: "TWO REVIEWERS ON EVERY STAGE". Left to right 4 solid blocks with arrows pointing RIGHT: "BUILDER" -> "TESTER" (sub-label "PBT + MUTATION") -> "CRITIC" (sub-label "AUDITS TESTS") -> "ARCHITECT" (sub-label "SPEC + GATE"). A coral curved arrow ABOVE the row from "CRITIC" pointing LEFT back to "TESTER" labelled "GAPS". A teal long arrow BELOW the row from "ARCHITECT" pointing LEFT back to "BUILDER" labelled "NEXT TASK".
```

---

*Author: Serge Shima ([t.me/aimastersme](https://t.me/aimastersme) · [sergeshima.com](https://sergeshima.com) · [aimasters.me](https://aimasters.me)) · License: CC BY 4.0 — attribution required · Source: [smixs/visual-story](https://github.com/smixs/visual-story)*
