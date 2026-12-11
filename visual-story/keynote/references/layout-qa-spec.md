# Layout QA & Blind Critic Spec (Every Slide Inspected Visually)

Use this acceptance spec when polishing a live hall keynote deck. Every slide must be verified by opening its rendered screenshot (`1600×900` and `1280×720`) — never by reading CSS alone.

## Capture Command (`agent-browser`)

Build into an isolated directory and shoot every slide in `?print=1` mode:

```bash
keynote/scripts/shoot-all.sh <project>
# Output: <project>/.scratch/check-all/{01.png..NN.png, all.jpg}
```

Or capture a single slide:

```bash
agent-browser --session qa set viewport 1600 900
agent-browser --session qa open "file://<abs-path>/dist/index.html?print=1#1"
agent-browser --session qa wait --load networkidle
agent-browser --session qa screenshot .scratch/layout-qa/01.png
agent-browser --session qa close
```

## Non-Negotiable Acceptance Criteria (Every Slide `1..N`)

1. **Zero overlaps:** No text over artwork, no QR over artwork, no text colliding with text, zero decorative circles/shapes/lines over content.
2. **Zero clipping or cropping:** Vertical `3:4` illustrations, full-slide infographics, and UI screenshots render completely whole (`object-fit: contain`), centered consistently across slides. Zero clipped text at slide edges.
3. **Zero mid-word line breaks:** Enforce `hyphens: none; word-break: normal; overflow-wrap: normal;` everywhere (headlines, lists, QR labels, table cells). Shorten text rather than breaking a word.
4. **One consistent type scale:** Regular slides share identical title size, body size, and vertical rhythm. Minimums at `1600×900`: title `>= 56px`, body `>= 28px`, QR labels `>= 24px`. Neat and consistent beats oversized and cramped.
5. **Clean grid alignment:** Identical left text edge, consistent top/bottom padding, generous margins matching [`../assets/etalon-clean-slide.png`](../assets/etalon-clean-slide.png).
6. **High contrast on both themes:** Every label and accent reads cleanly on both light cream (`#EDE8DC`) and dark (`#101012`) surfaces.
7. **One visual per slide:** Never combine a diagram and an illustration on the same slide. Full-slide `kind: "info"` infographics stand alone with zero duplicated bullet lists.
8. **Preserved emphasis:** Keep intentional `<b>` bolding on key technical terms.
9. **Multi-viewport spot check:** Verify cover, closing, dense tables, and full-slide infographics at `1280×720` in addition to `1600×900`.

## Blind Layout Critic Protocol

Run in a fresh context inspecting only the rendered PNG screenshots in `.scratch/layout-qa/critic/` (do not read builder notes, do not edit project files):

- **Fail a slide if ANY of these appear:** overlapping text/QR/media; cropped illustration or infographic; word split across two lines; decorative circles or UI noise; two visuals on one slide; duplicated or cluttered copy; low-contrast or tiny text; crooked alignment vs. `etalon-clean-slide.png`; internal codenames or date clutter on cover.
- **Verdict format (`.scratch/layout-qa/CRITIC-VERDICT.md`):**
  - One line per slide: `N: PASS` or `N: FAIL - <exact defect and location>`
  - Final line: `BIGGEST GAP: <single highest-impact layout fix to make next>`

---

*Author: Serge Shima ([t.me/aimastersme](https://t.me/aimastersme) · [sergeshima.com](https://sergeshima.com) · [aimasters.me](https://aimasters.me)) · License: CC BY 4.0 — attribution required · Source: [smixs/visual-story](https://github.com/smixs/visual-story)*
