# Runtime Setup (Pre-Flight Check)

Run this pre-flight check before authoring code, generating assets, or capturing frames. If a required tool for the requested deliverable is missing, report it immediately with the exact install command instead of inventing a broken workaround.

## Pre-Flight Command

```bash
printf "python3: %s\n" "$(command -v python3 || echo MISSING)"
printf "agent-browser: %s\n" "$(command -v agent-browser || echo MISSING)"
printf "cwebp: %s\n" "$(command -v cwebp || echo MISSING)"
printf "magick: %s\n" "$(command -v magick || echo MISSING)"
printf "ffmpeg: %s\n" "$(command -v ffmpeg || echo MISSING)"
printf "zbarimg: %s\n" "$(command -v zbarimg || echo MISSING)"
python3 -c "import PIL; print('pillow: OK')" 2>/dev/null || echo "pillow: MISSING (stdlib PNG fallback active)"
```

## Tool Requirements by Deliverable

| Tool | Required For | Fallback / Action When Missing | Why It Matters |
|---|---|---|---|
| `python3` (>= 3.9) | `scripts/story-lint.py`, `scripts/pack-assets.py`, cache-busting, local HTTP server | Mandatory. Stop and inform the user if absent. | Deterministic linting and PNG RGBA inspection rely on Python stdlib without external packages. |
| `agent-browser` | Headless frame capture, contact sheets, `?print=1` PDF capture, console error audit | Mandatory for visual QA. If running inside a sandbox without a browser driver, produce the static bundle and state clearly that frame capture is pending in a browser-enabled host. | Reading HTML/CSS source never catches font-wrap overflows, clipped cutouts, or mobile overlap. |
| `cwebp` or `Pillow` | Packing raster cutouts/illustrations into WebP (`scripts/pack-assets.py`) | `pack-assets.py` still validates true PNG RGBA alpha and megapixel budgets using pure Python stdlib (`zlib` + `struct`). If `cwebp` is missing, warn and keep PNGs or use `sips`/Pillow if available. | Uncompressed 2K PNGs bloat decks to 40+ MB and stall over conference Wi-Fi; WebP keeps decks under 5 MB. |
| `magick` (ImageMagick) | Contact sheet montages and raster PDF assembly (`deck.md`) | For single-slide review, inspect PNGs directly. For PDF delivery, tell the user ImageMagick is required. | Headless `pdf` export ignores exact 1920×1080 stage dimensions and adds Letter margins; ImageMagick assembles exact-bleed raster PDFs. |
| `ffmpeg` | Only when MP4 export (`video-export.md`), dense-GOP scroll-scrub video (`scroll-story.md`), or animated WebP loops are requested | Not required for static web decks, maps, or SVG motion films. | Browser screen recording drops frames and drifts audio; `ffmpeg` encodes deterministic frame-by-frame MP4s with exact keyframe intervals. |
| `bun` or `esbuild` | One small script for a published [world flight](world.md) | Optional. `world/scripts/build.py --dist` copies the modules as they are when neither is installed. | One bundled file opens noticeably faster on a slow network than ten modules. |
| `Pillow` | `world/scripts/cut-layers.py` (characters on joints) | `uv run --with pillow python ...` or `pip install pillow`. | Cutting layers needs real image filters. |
| `zbarimg` | Verifying scannable QR codes on rendered frames (`publish.md`, `qa.md`) | If absent, verify the input URL string fed into `segno` and explicitly report in QA that pixel-level QR decoding was not run. | Visual inspection cannot reliably detect broken quiet zones or inverted QR contrast. |
| Raster image generator | Hybrid raster cutouts, parallax plates, or full-slide poster infographics (`hybrid-media.md`) | Check Tier 1 (built-in harness `image_gen` tool) -> Tier 2 (configured CLI/API in environment) -> Tier 3 (save color-locked prompt sidecars in `prompts/<asset-id>.md` + crisp SVG placeholder geometry). | Checking generator availability upfront prevents half-built slides with broken `<img>` tags. |

## Local Preview Server Rule

Always serve HTML/JS deliverables over `http://127.0.0.1:<free-port>` during QA rather than `file://` when using ES modules, `fetch`, local fonts, or `?query` parameters:

```bash
python3 -m http.server 8765 --bind 127.0.0.1 --directory <site-dir> &
SERVER_PID=$!
# ... run agent-browser checks ...
kill "$SERVER_PID" 2>/dev/null || true
```

**Key point:** Record `$SERVER_PID` and stop only your own process by PID at cleanup. Never kill processes by broad name pattern.
**Why:** Broad process kills terminate unrelated dev servers or background tools belonging to the user.

---

*Author: Serge Shima ([t.me/aimastersme](https://t.me/aimastersme) · [sergeshima.com](https://sergeshima.com) · [aimasters.me](https://aimasters.me)) · License: CC BY 4.0 — attribution required · Source: [smixs/visual-story](https://github.com/smixs/visual-story)*
