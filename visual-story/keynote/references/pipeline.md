# Keynote Production Pipeline

Project structure: `<project>/site/` (deck files), `transcript/` (optional voice notes), `refs/` (style references), `.scratch/` (build artifacts and QA captures, gitignored). Initialize git and commit a clean baseline before iterating so rollbacks are trivial.

| # | Stage | Deliverable / Gate |
|---|---|---|
| 1 | **Brief & Inputs** | Gather audience, venue size, projector aspect, style reference, QR links, and density target in one question batch. |
| 2 | **Dramaturgy & Outline** | Lock Bow & Arrow thesis, Horizontal Logic claim-headlines, and Feeling Curve in `slides-outline.md`. |
| 3 | **Slide Copy (`site/deck.js`)** | Author `SLIDES` array + spoken `notes`; verify `node --check site/deck.js`. |
| 4 | **Copy Tightening & Lint** | Trim to `<= 25` words/slide, bold key terms, zero hedging/periods; `python3 scripts/story-lint.py --mode keynote site/deck.js` exits `0`. |
| 5 | **Technical Review** | Run adversarial fact-check ([tech-critic-spec.md](tech-critic-spec.md)) on technical talks; fix slide claims and move caveats to `notes`. |
| 6 | **Hybrid Visuals (3:4 Art + Info Posters)** | Generate vertical `3:4` right-column illustrations and full-slide `1536×1024` infographics ([infographics.md](infographics.md), [../../references/hybrid-media.md](../../references/hybrid-media.md)); verify with `pack-assets.py`. |
| 7 | **Layout QA Loop** | Mount into `keynote/assets/deck-template/`, run visual QA loop ([layout-qa-spec.md](layout-qa-spec.md)) against clean exemplars. |
| 8 | **Motion Polish** | Tune `motion.css`, `motion.js`, `hud.js`, and `go()` against [motion-acceptance.md](motion-acceptance.md). |
| 9 | **Full-Deck Capture** | Run `keynote/scripts/shoot-all.sh <project>` and visually inspect every frame on `.scratch/check-all/all.jpg`. |
| 10 | **Pack & Deploy** | Run `keynote/scripts/build.sh <project> <out>` -> `keynote/scripts/deploy.sh <out> <pages-name>`, then verify the live URL in `agent-browser`. |

**Parallel workstreams:** Copy tightening (Step 4) and visual generation (Step 6) can proceed in parallel once the slide outline is locked. Layout QA (Step 7) and motion polish (Step 8) can run in parallel only when file ownership is strictly partitioned (`extra.css`/`deck.css`/render vs. `motion.css`/`motion.js`/`hud.js`/`go()`).

## Intermediate Previews

Show early pilot frames (1–2 finished slides) before producing the full deck. When deploying intermediate progress builds to a live preview URL, run `shoot-all.sh` first and replace any unfinished infographic with a clean placeholder rather than a broken `<img>`.

---

*Author: Serge Shima ([t.me/aimastersme](https://t.me/aimastersme) · [sergeshima.com](https://sergeshima.com) · [aimasters.me](https://aimasters.me)) · License: CC BY 4.0 — attribution required · Source: [smixs/visual-story](https://github.com/smixs/visual-story)*
