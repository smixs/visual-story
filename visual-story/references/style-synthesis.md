# Style Synthesis & Comp-Led Visual Pipeline

Left to their own priors, language and image models collapse toward safe statistical averages (RLHF typicality bias): dark-slate `#0f172a` backgrounds, neon purple-cyan gradients, centered 3-column cards, and generic flat illustrations. Use this runbook to break mode collapse and establish a cohesive, unmistakable visual world that passes the 6-axis Fingerprint Gate in [dramaturgy.md](dramaturgy.md).

---

## 1. Choose Your Entry Door (Brand / References / Style Roulette)

Pick the entry path that matches what the user brought to the session:

| Entry Door | When to Use | Exact Action |
|---|---|---|
| **Door 1: Existing Brand Site** | User names a live product or company with an established design system. | Extract the exact ground, surface, ink, muted neutral, and single claim-accent hex tokens from the live site. If the brand is light-mode, build light-mode unless contrast was explicitly requested. |
| **Door 2: 1–3 User Reference Images** | User attaches or links 1–3 moodboard shots, posters, slides, or artworks they love. | Run **Measured Taste Extraction** (load `vision-decomposer.md` from `image` if installed): (1) sample exact hex palette with **area shares (`%`)** by role; (2) measure typography cap-height ratios, leading, tracking, and tile/container tilt; (3) extract **medium-honest marks** (e.g., hand-torn border, ransom cut-paper tiles, hard `0px`-blur offset shadows, sticker halos, marker vectors); (4) write 3–6 **contrastive single-line rules** (only things a capable model would get wrong without them, using relational layout shares rather than pixel coordinates) plus `Signature` and `Avoid`; (5) carry the taste onto the new story with **zero leaked source words, logos, or cropped pixels**. |
| **Door 3: Cryptographic Style Roulette** | Greenfield pitch deck, keynote, film, scroll story, or campaign that needs fresh, non-cliché art direction from scratch. | Run `python3 scripts/style-roulette.py` (never ask an LLM to "pick 3 random styles" in its head — LLMs repeat the same high-probability styles and favorite numbers). |

---

## 2. Running the Style Roulette (`scripts/style-roulette.py`)

```bash
# Default (Recommended — 100% Contemporary 2026, 0% retro/sepia):
# Axis 1: Contemporary Craft & Object Medium × Axis 2: Contemporary Studio Grammar × Axis 3: Chromatic Energy (+ WCAG CSS tokens)
python3 scripts/style-roulette.py

# Deep Director Lock: 5 pure contemporary visual axes with ZERO typography axis
# + Motion-Ready Spatial Frame Geometry + Secondary Material Contrast + WCAG Hex Tokens
python3 scripts/style-roulette.py --deep

# Classic flat bisociation (3 random picks from unified contemporary catalog) or custom file:
python3 scripts/style-roulette.py --flat
python3 scripts/style-roulette.py --from-file custom-100-styles.json --count 3 --json

# Explicit historical / period aesthetics (Fine Art × CARI 1950s–1990s × Classic Print) ONLY when requested:
python3 scripts/style-roulette.py --vintage
```

- **Key point:** The default pool contains **zero historical era dates (`1970s`, `vintage`, `woodcut`, `aged paper`)** and **zero typography axes**. Historical archives stay isolated behind `--vintage`.
- **Why:** Even a single historical or printmaking keyword (`1970s`, `apothecary`, `woodblock`) triggers strong sepia/aged-paper priors in diffusion models, making modern tech and product decks look dated. Separating contemporary 2026 craft by default guarantees crisp, vibrant, present-day visual worlds while keeping `--vintage` available on demand.
- **Motion-Ready Hybrid Constraint:** When generating layout comps for animated HTML/SVG/GSAP stories, keep the background stage in flat CSS/SVG-friendly geometry and render raster subjects as **self-contained, closed-silhouette objects** (zero baked floor caustics or edge-to-edge light beams) so each object can bounce, rotate, scale, wobble, and travel cleanly as a transparent RGBA cutout actor ([hybrid-media.md](hybrid-media.md)).

---

## 3. The 4-Step Comp-Led Pipeline (`Style Image -> Layout Comp Image -> Code`)

Coding HTML/CSS/SVG directly from abstract style words produces stiff geometric boxes because text models think in Flexbox divs rather than visual planes. Whenever an image generator is available (Tier 1 or Tier 2 in [hybrid-media.md](hybrid-media.md)), build the visual world through **pictures first, code second**:

### Step 1: Roll or Extract the Visual DNA
Run `python3 scripts/style-roulette.py` (or `--deep`, or extract from 1–3 user reference images) to get the synthesized visual brief.

### Step 2: Generate One Pure Style Master Image (`0%` Text, `0%` UI)
- **Step:** Render **one pure visual concept artwork** (`assets/raw/style-master.png`, 16:9) depicting the story's core metaphor or subject in the synthesized style, explicitly requesting **zero text, zero letters, zero UI frames, and zero watermarks**.
- **Key point:** Judge the picture honestly. If the style feels muddy or generic, re-roll or sharpen one axis now before building anything else.
- **Why:** Without layout constraints or text boxes competing for attention, the image model commits 100% of its capacity to fusing texture, brushwork/grain, color chemistry, and form.

### Step 3: Generate Carrier Layout Comp Image(s) From the Master Image
- **Step:** Pass `style-master.png` as the **strict visual style reference** into the image generator and render **1–3 edge-to-edge layout comp images** (`assets/raw/comp-hero.png`) of the actual target deliverable — e.g., the hero slide, the above-the-fold web/scroll stage, or the full-scheme map — **rendered as a flat, full-bleed design image** (no laptop or browser bezel around it).
- **Key point:** Show the pilot comp (or pilot live frame) early to the human per the Early Pilot Frame Rule ([taste.md](taste.md)) when working interactively.
- **Why:** Using `style-master.png` as a pixel reference transfers authentic surface craft, framing friezes, asymmetric balance, and palette harmony into page layout in ways CSS guesswork never invents on its own.

### Step 4: Translate the Approved Comp Into Live HTML/SVG/GSAP + Hybrid Cutouts
- **Step:** Sample the exact `:root` hex palette from the approved comp, generate any isolated RGBA cutout actors or 3–6 parallax plates needed (`--expect-alpha` in `scripts/pack-assets.py`), and build the live stage in semantic HTML, crisp SVG typography/arrows/metrics, and procedural GSAP/CSS motion ([hybrid-media.md](hybrid-media.md)).
- **Key point:** Never ship a flat raster screenshot as the final slide (except intentional `kind: "info"` illustrated poster infographics per `hybrid-media.md` Pattern 4). Every headline, metric, arrow label, and interactive node must be real, sharp, accessible DOM/SVG.
- **Why:** The comp image provides art-director-grade visual world and topology; live HTML/SVG/GSAP delivers 4K-crisp typography, responsive adaptation, procedural animation, and instant copy edits.

> **Tier 3 Offline Sandbox Fallback:** If no image generator is reachable in the current runtime, run `python3 scripts/style-roulette.py --deep` to obtain WCAG-verified `:root` hex tokens, physical texture cues, and non-50/50 spatial geometry, apply them directly to your SVG/CSS architecture, and save the Step 2 & Step 3 prompts in `prompts/` for rendering.

---

## 4. `:root` Token Contract & Contrast Gate

Lock every deliverable to a clean CSS variable contract matching the approved visual world, and echo these exact hex values into every subsequent cutout or layer prompt ([hybrid-media.md](hybrid-media.md)):

```css
:root {
  --ground: #F3ECE0;     /* primary canvas ground */
  --surface: #E6DEC8;    /* elevated panel or card surface */
  --ink: #181715;        /* primary copy & structural strokes (>= 7:1 vs --ground) */
  --muted: #625B50;      /* quiet context, gridlines, inactive states (>= 4.5:1) */
  --accent: #B82914;     /* single high-salience claim / delta accent (>= 4.5:1) */
  --accent-alt: #264B73; /* optional semantic counterpart only */
  --font-display: "Oswald", sans-serif;
  --font-body: "Manrope", sans-serif;
  --font-mono: ui-monospace, "SF Mono", Menlo, monospace;
}
```

## 5. Pre-Build Visual Direction Checklist

- [ ] Visual DNA came from the live brand site, 1–3 user reference images, or `python3 scripts/style-roulette.py` — never from unguided LLM defaults.
- [ ] When an image tool is available, a pure `style-master` image and a carrier layout comp image anchored the visual world before HTML/CSS coding began.
- [ ] Primary `--ink` achieves `>= 7:1` contrast and `--accent` achieves `>= 4.5:1` contrast against `--ground`.
- [ ] Surrounding structure stays muted neutral while **one** primary accent highlights the active claim or proof.
- [ ] All subsequent RGBA cutouts and parallax layers lock to the exact `:root` hex tokens above.

---

*Author: Serge Shima ([t.me/aimastersme](https://t.me/aimastersme) · [sergeshima.com](https://sergeshima.com) · [aimasters.me](https://aimasters.me)) · License: CC BY 4.0 — attribution required · Source: [smixs/visual-story](https://github.com/smixs/visual-story)*