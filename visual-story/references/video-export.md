# Video Export & Dense-GOP Scrub Encoding

Because motion films are pure functions of time ([motion-film.md](motion-film.md)), record video deterministically frame by frame: seek to `t`, render synchronously, capture PNG, and assemble with `ffmpeg`. Real-time screen recording (`agent-browser record`) is only for rough drafts because it drops frames and drifts audio.

## 1. Required Page Contract (`?render=1`)

- **Clean render mode (`?render=1`):** Hide all UI panels, fill the viewport with the canvas, disable the `requestAnimationFrame` loop, avoid writing `localStorage`, and read theme/language/camera options from URL parameters.
- **Synchronous `window.__FILM` API:** Expose `seek(t)` (renders canvas + caption **synchronously** in the same call), `T_END` (total seconds), and `ready` (`true` only after `await document.fonts.ready` and text-length warm-up, with a `4s` fallback timeout).
- **Zero nondeterminism:** Never use `Math.random()` or `Date.now()` inside a frame; seed grain, scatter, and shake from `floor(t * 24)` so neighboring frames never flicker.
- **Strict doctype & relative scale:** Start with `<!doctype html>` and derive typography from `--u: calc(min(100vw, 100vh) / 1080)` so one build exports cleanly to `16:9`, `9:16`, `1:1`, and `4:5`.

A [world flight](world.md) has its own recorder: `python3 world/scripts/capture.py video <project>` encodes inside the browser, 23 seconds of 1080p60 in about 12 seconds.

## 2. Frame-Exact Capture with `agent-browser`

Capture 4–6 representative keyframes first and review them visually before running a full render.

```bash
S=export-$$; OUT="$PWD/.scratch/frames"; mkdir -p "$OUT"   # a full path, or agent-browser takes ".scratch" for a CSS selector
agent-browser --session "$S" set viewport 1920 1080
agent-browser --session "$S" open "http://127.0.0.1:<port>/index.html?render=1"
agent-browser --session "$S" wait 3000   # or poll window.__FILM.ready via eval

python3 -c "
import json; fps=30; t0=0; t1=<seconds>
cmds = []
for i in range(int((t1 - t0) * fps)):
    cmds += [['eval', f'__FILM.seek({t0 + i/fps:.6f})'], ['screenshot', f'$OUT/f{i:05d}.png']]
print(json.dumps(cmds))" | agent-browser --session "$S" batch > /dev/null
agent-browser --session "$S" close
```

- Always save frames as `.png` (`screenshot` outputs PNG bytes even if named `.jpg`, which breaks `ffmpeg`).
- For films longer than 60s, capture per-scene chunks and join with `ffmpeg -f concat -safe 0 -i list.txt -c copy out.mp4`, then delete raw PNG frames immediately after verifying the output MP4.

## 3. Standard Delivery MP4 vs. Dense-GOP Scrub Video

### A. Standard Delivery MP4 (YouTube, Social, Keynote Embed)
```bash
ffmpeg -y -loglevel error -framerate 30 -i "$OUT/f%05d.png" \
  -c:v libx264 -preset slow -crf 16 -pix_fmt yuv420p -tune animation \
  -movflags +faststart film.mp4
```

### B. Dense-GOP Scrubbable MP4 (For Scrollytelling `video.currentTime = p * dur`)
Standard H.264 encodes keyframes every 250 frames and uses B-frames, causing scroll scrubbing to freeze or jump while decoding backward. Use **dense keyframes with zero B-frames**:

```bash
# Option 1: All-Intra (-g 1) — instantaneous single-frame random access (best for short <= 12s hero clips)
ffmpeg -y -loglevel error -framerate 30 -i "$OUT/f%05d.png" \
  -c:v libx264 -preset medium -crf 20 -pix_fmt yuv420p \
  -g 1 -keyint_min 1 -bf 0 -movflags +faststart scrub-intra.mp4

# Option 2: Dense GOP (-g 6) — ~60% smaller file while keeping <= 0.2s seek distance (best for 12–40s scroll chapters)
ffmpeg -y -loglevel error -framerate 30 -i "$OUT/f%05d.png" \
  -c:v libx264 -preset slow -crf 20 -pix_fmt yuv420p \
  -g 6 -keyint_min 1 -sc_threshold 0 -bf 0 -movflags +faststart scrub-dense.mp4
```

**Why `-bf 0` and `-g 1`/`-g 6` matter:** B-frames depend on future frames, forcing the browser video decoder to buffer forward and backward on every scroll tick. Eliminating B-frames (`-bf 0`) and placing keyframes every 1–6 frames guarantees silky reverse and forward scrubbing at 60 fps.

| Flag | Value | Why |
|---|---|---|
| `-pix_fmt yuv420p` | Mandatory | QuickTime, Safari, and social players render black frames on `yuv444p` |
| `-tune animation -crf 16` | Flat vector/UI graphics | Eliminates gradient banding on clean solid fills |
| `-movflags +faststart` | Web streaming | Moves the `moov` atom to byte 0 so playback starts immediately |
| `-g 1` or `-g 6 -keyint_min 1 -bf 0` | Scroll-scrub `<video>` | Enables instant random-access seeking without decoder stalls |

## 4. Sound & Animated WebP Previews

- **Sound:** Mix deterministic WAV audio rendered via `OfflineAudioContext` at `48 kHz` (`-i audio.wav -c:a aac -b:a 192k -shortest`). In live browser playback, default sound to off (autoplay policy) and divide sound durations by the active playback speed (`0.5×` -> `2×` duration).
- **Web page video preview:** `960px` wide, 30 fps, muted; step `-crf` from `26` to `40` by 2 until `<= 2 MB`. Extract a `1280px` poster frame (`-q:v 4`).
- **Animated WebP for READMEs / docs (never bloated GIFs):**
  ```bash
  ffmpeg -y -framerate 12 -i "$OUT/f%04d.png" \
    -vf "scale=800:-1:flags=lanczos,format=yuv420p" \
    -c:v libwebp_anim -q:v 60 -compression_level 6 -loop 0 loop.webp
  ```
  Capture fresh PNGs rather than converting a dithered GIF. Target `<= 600 KB` for main loops and `<= 1 MB` for grid cells.

## Pitfalls

| Symptom | Cause | Right Step |
|---|---|---|
| Pills/captions overflow in early frames | Capture started before fonts loaded | Gate `ready = true` on `document.fonts.ready` + text warm-up |
| All exported frames look identical | `seek(t)` queued rAF instead of drawing | Draw synchronously inside `seek(t)` |
| Frame shivers during holds | `Math.random()` inside render | Seed noise/shake strictly from `t` |
| Scroll video stutters when scrolling up | Long-GOP H.264 with B-frames | Re-encode with `-g 1` or `-g 6 -keyint_min 1 -bf 0` |
| Black video in Safari/QuickTime | Missing `yuv420p` | Add `-pix_fmt yuv420p` |

---

*Author: Serge Shima ([t.me/aimastersme](https://t.me/aimastersme) · [sergeshima.com](https://sergeshima.com) · [aimasters.me](https://aimasters.me)) · License: CC BY 4.0 — attribution required · Source: [smixs/visual-story](https://github.com/smixs/visual-story)*
