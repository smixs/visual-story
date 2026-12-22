# Hybrid Media Pipeline (Raster + Vector + Procedural + Raster Loops)

> In a [world flight](world.md) finished pictures go to `img/`, not to `assets/`, and sources to `raw/`.

Pure vector graphics often feel sterile; pure raster slides turn text muddy and static. The highest-craft visual stories combine **bespoke raster art** (cutout actors, parallax plates, illustrated posters, subtle animated loops) with **razor-sharp HTML/SVG typography, arrows, metrics, and procedural GSAP/CSS motion**.

---

## 1. Three-Tier Raster Auto-Resolver

Before writing image tags or generating assets, resolve which raster capability is available in the current environment:

| Tier | Environment Capability | Exact Action |
|---|---|---|
| **Tier 1: Built-in Harness Image Tool** | Agent harness exposes a native image generation tool (e.g., built-in `image_gen` writing to workspace or `$CODEX_HOME/generated_images/`). | Generate directly, then **copy immediately** into `<project>/assets/raw/<asset-id>.png` so the project stays self-contained before packing to WebP. |
| **Tier 2: Configured Environment CLI / API** | A user-configured image CLI or API script is already present in the environment (check `PATH` or project `tools/`). | Invoke the configured tool using existing environment credentials (never hardcode keys into project files or print secrets). Save raw output to `<project>/assets/raw/`. |
| **Tier 3: Offline / Text-Only Sandbox** | No image generator is reachable in the current session. | Save ready-to-run prompt sidecars in `<project>/prompts/<asset-id>.md` (exact pixel dimensions, hex locks, alpha requirement) AND render clean, proportional SVG placeholder geometry with matching `data-asset-id` so layout and motion can still be verified end-to-end. |

**Key point:** Never leave broken `<img>` tags or invent fake image URLs. If an asset is not on disk yet, either generate it (Tiers 1–2) or mount a measured placeholder + prompt sidecar (Tier 3).

---

## 2. Prompt Authoring, Comp-Led Flow & CSS Color Lock

- **Comp-Led Visual World (`Style Image -> Layout Comp Image -> Code`):** When inventing a new visual direction from scratch or from 1–3 user references, follow [style-synthesis.md](style-synthesis.md) first: roll `python3 scripts/style-roulette.py`, render one pure textless `style-master` image, derive an edge-to-edge carrier layout comp image from it, and then build the live HTML/SVG/GSAP stage + isolated assets below.
- **If the `image` skill (`smixs/visual-skills`) is installed:** Load its model-specific runbooks (`models.md`, `nano-banana.md`, `gpt-image.md`, `layers-and-assets.md`) to author model-native prompts.
- **Otherwise, use the 5-Slot Color-Locked Prompt Template below:**

```text
1. Scene & Format:    [Exact framing, aspect ratio, e.g., 3:4 vertical editorial illustration / 16:9 infographic poster / centered cutout]
2. Subject & Material:[Concrete object/character, physical medium: matte halftone engraving, tactile clay, brushed aluminum, risograph ink]
3. Exact Hex Lock:    [Copy exact hex values from CSS :root — e.g., ground #EDE8DC, ink #141414, primary accent #3EB5BF, secondary #E85A3C]
4. Edge & Alpha Rule: [Either "isolated on a transparent background, crisp silhouette edges, zero white halo, zero drop shadow" OR "full-bleed flat #EDE8DC background"]
5. Exclusions:        [No text/letters (unless kind: info poster), no watermarks, no neon glow, no checkerboard pattern, no random floating UI]
```

**Why CSS Color Lock matters:** Generating raster art with generic color words ("cream", "blue", "dark") produces off-tone hues that clash with CSS backgrounds and expose visible rectangular seams — the #1 cause of pasted-clipart syndrome. Passing the exact CSS `:root` hex values fuses raster and vector into one visual world.

**Critical alpha prompt rule:** Never write `"checkerboard"`, `"white background"`, `"black background"`, or `"plinth"` when requesting a transparent cutout — image models take those words literally and bake opaque grey-and-white squares or light fringes into RGB pixels.

---

## 3. Five Canonical Hybrid Composition Patterns

### Pattern 1: RGBA Cutout Actors Inside SVG/GSAP Scenes
Place transparent RGBA raster characters or physical objects on top of crisp SVG vector tracks, grids, or metric callouts, and animate them procedurally.

```html
<div class="stage-scene">
  <!-- Crisp vector track & quantified labels stay razor-sharp at any zoom -->
  <svg class="track-layer" viewBox="0 0 1200 600" aria-hidden="true">
    <path id="route" d="M120,380 C420,380 480,180 860,180" fill="none" stroke="var(--ink)" stroke-width="3" pathLength="1"/>
    <text x="520" y="152" class="edge-label">cuts 3 hops → 1 (-382ms)</text>
  </svg>
  <!-- Transparent RGBA cutout animated procedurally via GPU transform -->
  <img class="actor-cutout" src="assets/actor-router.webp?v=1" width="360" height="360" alt="">
</div>
```

```js
// Procedural sticker slap + calm breathing bob (transform/opacity only)
gsap.from('.actor-cutout', { scale: 2.2, opacity: 0, duration: 0.48, ease: 'back.out(1.7)' });
// CSS: .is-on .actor-cutout { animation: bob 3.6s ease-in-out infinite; }
```

- **Key point:** Keep all numbers, arrows, and labels in HTML/SVG; use the raster cutout solely for tactile character/object presence.
- **Why:** Vector text scales crisply on 4K projectors and translates/edits in seconds, while the raster actor adds human warmth and craft that flat SVG icons cannot match.

### Pattern 2: Multi-Layer Raster Parallax (3–6 Registered RGBA Layers)
Stack 3–6 full-canvas registered plates (`Layer 0` opaque background + `Layers 1..N` transparent RGBA midground/foreground layers sharing the exact same pixel coordinate frame) and drive depth via camera pan or scroll progress, with SVG leader callouts anchored to percentage coordinates.

```html
<div class="parallax-frame" data-parallax>
  <img class="p-layer" data-depth="0.00" src="assets/scene-L0-bg.webp?v=1" alt="">
  <img class="p-layer" data-depth="0.18" src="assets/scene-L1-mid.webp?v=1" alt="">
  <img class="p-layer" data-depth="0.42" src="assets/scene-L2-hero.webp?v=1" alt="">
  <svg class="p-callouts" viewBox="0 0 1600 900">
    <!-- Anchored to the same 16:9 coordinate system as Layers 0..2 -->
    <g class="callout" transform="translate(1040, 260)">
      <line x1="0" y1="0" x2="90" y2="-40" stroke="var(--ink)" stroke-width="2"/>
      <text x="102" y="-44">Zero-copy buffer</text>
    </g>
  </svg>
</div>
```

- **Key point:** Drive `.p-layer` exclusively with `transform: translate3d(0, calc(var(--p) * var(--depth) * -80px), 0)` and cap total decoded RGBA area for mobile Safari safety (see [responsive.md](responsive.md)).
- **Why:** Shared canvas coordinates prevent alignment drift across viewports, and `translate3d` keeps parallax on the GPU compositor thread at 60 fps.

### Pattern 3: Raster Animation Loops as Live Diagram Nodes
Embed short animated alpha-WebP loops, 2–16 frame GIFs, or CSS `steps(N)` sprite sheets inside vector diagrams or slides to give key nodes subtle living motion (e.g., spinning turbine, pulsing core, ticking register).

**Mandatory Static-Frame Freeze (`?print=1` and `prefers-reduced-motion: reduce`):**
Every raster animation loop MUST pair with a static first-frame fallback (`<asset>-static.webp` or sprite frame 0 at `background-position: 0 0`):

```html
<!-- Sprite sheet approach (cleanest deterministic freeze): 8 frames horizontal -->
<div class="live-node-sprite" role="img" aria-label="Active cache node"></div>
```

```css
.live-node-sprite {
  width: 160px; height: 160px;
  background: url('assets/node-sprite.webp?v=1') 0 0 / 1280px 160px no-repeat;
}
.slide.is-active .live-node-sprite {
  animation: node-loop 1.2s steps(8) infinite;
}
@keyframes node-loop { to { background-position: -1280px 0; } }
body.is-print .live-node-sprite,
@media (prefers-reduced-motion: reduce) {
  .live-node-sprite { animation: none !important; background-position: 0 0 !important; }
}
```

- **Key point:** For animated WebP/GIF `<img>` tags, swap `src` to `data-static-src` when `document.body.classList.contains('is-print')` or `matchMedia('(prefers-reduced-motion: reduce)').matches` (or draw frame 0 to a `<canvas>`).
- **Why:** Unfrozen loops cause nondeterministic frame captures during PDF export (`?print=1`), burn CPU on hidden slides, and violate accessibility for vestibular-sensitive viewers.

### Pattern 4: Full-Slide Illustrated Poster Infographics (`kind: "info"`)
For complex conceptual pipelines (> 5 interacting stages) where a hand-crafted poster metaphor outperforms a wireframe diagram, generate a cohesive `1536×1024` (or `16:9`) full-slide poster illustration.

- **Key point:**
  1. Display lettering baked into the poster must be **uppercase heavy condensed grotesque** with letter height **`>= 1/18` of image height** — zero small prose text.
  2. Specify the direction of **every arrow explicitly in words** inside the prompt (e.g., `"top row arrows point RIGHT; bottom return arrow points LEFT from Critic to Builder"`).
  3. Mount at full slide size with `object-fit: contain` and place **ZERO overlapping HTML text** on top (hide the HTML slide title with `.visually-hidden` so screen readers still announce it).
- **Why:** Layering HTML text over a full-bleed illustrated poster creates collision bugs across aspect ratios, while tiny rasterized text blurs on projectors.

### Pattern 5: Character on Joints (Puppet From Generated Layers)
When a drawn character has to wave, nod, point or walk, split it into layers and turn each layer around its own joint. Bending one flat picture stretches whatever lies next to the moving part: hair follows the arm, the face slides.

1. **Get layers that share one canvas.** Use an image model that returns registered layers (Nano Banana 3 does, with layer decomposition switched on, at 2K, from a source on a flat even background). Without such a model, make one edit per part on the same canvas.
   Prompt skeleton:
   ```text
   Decompose this character illustration into N separate full-canvas registered layers for puppet animation, keeping every element at its EXACT original pixel coordinates and scale:
   Layer 1: flat plain background with the character removed;
   Layer 2: transparent PNG of ONLY the torso, that is <list every item>, with the areas hidden behind the hair and the raised arm fully restored;
   Layer 3: transparent PNG of ONLY the head, that is <face, ear, neck, all of the hair>, with the hair hidden behind the hand fully restored;
   Layer 4: ONLY the sleeve, empty, without the hand; Layer 5: ONLY the hand, with the wrist hidden inside the cuff restored as a longer forearm.
   Keep the line art, colours and proportions identical to the source. Zero outline, zero glow, zero shadow. Change nothing else.
   ```
2. **Name every item of every part and ask to restore what is hidden.** The hidden piece is exactly what becomes visible when the joint turns.
3. **Cut and assemble:** `python3 world/scripts/cut-layers.py spec.json <layers> <project>` trims the layers, fills the colour under soft edges (no dark rim) and writes parts with their joints. A spec example is inside the script.
4. **Closed eyes** are one more layer over the open ones, shown for about 0.13 s every few seconds.
5. **Test the extremes.** Turn every joint as far as the scene will, both ways, and look for gaps, for a forearm below its sleeve, for a neck that comes off. Cover a joint with the part in front of it.
6. **Move with delay:** upper arm, then hand, 0.8 of a radian later; the head answers at half the speed. Loose ends (hair, cloth) ripple on their own while the face stays still.

- **Key point:** a cut-off waist or shoulder needs a reason in the world: a cloud, a counter, the edge of a boat.
- **Why:** joints keep every part rigid, so the drawing stays the artist's drawing, and motion comes from timing instead of distortion.

---

## 4. Mandatory Asset Verification & Packing (`scripts/pack-assets.py`)

Before mounting any raster asset into HTML/JS, run:

```bash
python3 scripts/pack-assets.py <project>/assets/raw --out <project>/assets --expect-alpha
```

- **True alpha check:** Verifies that cutout PNGs have real transparent border pixels (`alpha < 16`) and **FAILS** immediately if a generator baked an opaque white/grey backdrop or a fake grey-and-white checkerboard into RGB pixels.
- **Safari 3× GPU budget check:** Computes total decoded RGBA megapixel footprint (`width × height / 1e6`) across the asset set and warns if any single image or combined active-slide stack risks iPhone Safari WebKit GPU memory crashes (`~12–16 MP` decoded surface budget at 3× DPR).
- **WebP packing:** Converts verified PNGs to lossless-alpha WebP (`cwebp -q 88 -alpha_q 100` with Pillow/`sips` fallback), cutting asset weight by 65–85% without alpha halo degradation.

---

*Author: Serge Shima ([t.me/aimastersme](https://t.me/aimastersme) · [sergeshima.com](https://sergeshima.com) · [aimasters.me](https://aimasters.me)) · License: CC BY 4.0 — attribution required · Source: [smixs/visual-story](https://github.com/smixs/visual-story)*
