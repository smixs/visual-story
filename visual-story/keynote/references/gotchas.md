# Keynote Production Gotchas

Hard-won operational pitfalls and their deterministic fixes:

- **Sandboxed environments without browser launch:** If an agent runs inside a restricted sandbox where headless browsers cannot start, run `keynote/scripts/shoot-all.sh <project>` on a browser-enabled host and hand the rendered PNGs / `all.jpg` contact sheet back for visual review.
- **Parallel builds colliding in one output folder:** Two simultaneous `build.sh` runs targeting the same directory cause `rm: Directory not empty` and corrupted WebP files. Always pass an isolated output path (`build.sh <project> <unique-out-dir>`).
- **Immutable image caching:** Replacing an image with the same filename will not refresh on reload when `Cache-Control: immutable` is set. `build.sh` runs `cache-bust.py` to append a fresh `?v=<timestamp>` to every image template and CSS/JS tag automatically.
- **Cloudflare Pages project creation with newer `wrangler`:** Some `wrangler 4.x` releases delegate `pages project create` to Workers and fail. Create a new project once with `npx wrangler pages project create <name> --production-branch main --force` (or via the Cloudflare Pages REST API). Transient `"fetch failed"` upload errors are handled by `deploy.sh` retrying up to 3 times.
- **ImageMagick `montage` missing font warning:** Pass `-label ""` to `magick montage` so it does not fail searching for system label fonts.
- **Mixed PNG/JPG outputs from image generators:** Normalize downloaded raster outputs through `pack-assets.py` (or `magick in out.png`) before WebP conversion so extensions always match actual file headers.
- **Programmatic edits to `SLIDES` in `deck.js`:** Match slide entries by `img` filename or stable ID rather than `title`, because titles are frequently refined during copy tightening.
- **Strict `zsh` globs:** A non-matching glob in `zsh` aborts the command with `no matches found`; use `find` or `setopt null_glob` in cleanup scripts.

---

*Author: Serge Shima ([t.me/aimastersme](https://t.me/aimastersme) · [sergeshima.com](https://sergeshima.com) · [aimasters.me](https://aimasters.me)) · License: CC BY 4.0 — attribution required · Source: [smixs/visual-story](https://github.com/smixs/visual-story)*
