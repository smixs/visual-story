# Publishing, Subdomains & Scannable QR Codes

Publishing to a new public URL is an external action — confirm the target address with the user first. Redeploying updates to an already-approved address requires no extra confirmation.

## 1. Cloudflare Pages (Primary Hosting Path)

Requires `CLOUDFLARE_API_TOKEN` and `CLOUDFLARE_ACCOUNT_ID` in the environment (never print or commit their values).

1. **Assemble a clean deploy directory (`.dist/`):** Include only production assets (`index.html`, CSS, JS, packed `.webp` images, local fonts, `_headers`). Exclude `.scratch/`, `shots/`, `renders/`, `prompts/`, `raw/`, and `deploy.sh`:
   ```bash
   #!/usr/bin/env bash
   set -euo pipefail
   cd "$(dirname "$0")"
   rm -rf .dist
   rsync -a --exclude '.*' --exclude shots --exclude renders --exclude prompts --exclude 'assets/raw' --exclude 'img/raw' --exclude deploy.sh ./ .dist/
   npx --no-install wrangler pages deploy .dist --project-name <project> --branch production --commit-dirty=true
   ```
2. **Create a new Pages project cleanly:** Newer `wrangler` versions occasionally delegate `pages project create` to Workers and fail. Either use `--production-branch main --force` once or create via API:
   ```bash
   curl -s -X POST "https://api.cloudflare.com/client/v4/accounts/$CLOUDFLARE_ACCOUNT_ID/pages/projects" \
     -H "Authorization: Bearer $CLOUDFLARE_API_TOKEN" -H "Content-Type: application/json" \
     --data '{"name":"<project>","production_branch":"production"}'
   ```
3. **Custom subdomain:** Attach the domain (`POST .../pages/projects/<project>/domains` with `{"name":"<sub.domain>"}`) and create a proxied CNAME `<sub> -> <project>.pages.dev`.
4. **Cache-busting & verification:** Bump `?v=NN` on every changed CSS/JS/image asset (or use `keynote/scripts/cache-bust.py`), then verify the **live production URL** (not just the preview hash URL):
   ```bash
   curl -s "https://<live-domain>/" | grep -oE '(deck|engine)\.(js|css)\?v=[0-9]+'
   ```
   Follow with a headless frame capture of the live URL ([qa.md](qa.md)).
5. **Private / closed-audience pages:** Add `<meta name="robots" content="noindex, nofollow">` and `X-Robots-Tag: noindex` in `_headers`.

## 2. Subpaths & Password Protection

- **Subpath deployment (e.g., `/pitch/` on an existing site):** Check that the subpath is unoccupied first so you never overwrite an existing deliverable. Place a trailing-slash redirect script in `<head>` (`if (!location.pathname.endsWith('/')) location.replace(location.pathname + '/' + location.search + location.hash)`) so relative CSS/JS/image paths never break when visited without `/`.
- **Password gate:** Add only when explicitly requested. On Vercel, use Edge middleware with a 30-day cookie and password stored in a project environment variable. On Cloudflare Pages, use Cloudflare Access or `functions/_middleware.js` with Basic Auth, and verify the gate in a clean headless browser session before reporting success.

## 3. Crisp, Scannable QR Codes

Generate vector QR codes with `segno` (level `Q` error correction for projector glare and camera moiré):

```bash
uvx --from segno segno --error q --scale 12 --border 4 --dark '#141414' --light '#ffffff' -o qr.svg "https://<live-address>"
```

For inline SVG canvas QR codes, extract the bit matrix and render one unified `<path>` with `0.6`-unit module overlap (prevents sub-pixel white hairlines between squares):

```bash
uvx --from segno python -I -c "import segno; q=segno.make('https://<live-address>', error='q', micro=False); print('|'.join(''.join('1' if c else '0' for c in r) for r in q.matrix))"
```

### QR Craft Rules (Enforced by `scripts/story-lint.py`)
- **Quiet zone:** Keep at least `4` white modules of clear margin around dark modules on a solid light plate — never drop dark QR modules directly onto a dark or busy patterned background.
- **Zero instructional filler:** Show only the QR code and a 1–3 word destination label/domain (e.g., `Live Demo` or `github.com/org/repo`). Never write `"Scan the QR code"`, `"Point your camera"`, or `"Отсканируйте"`.
- **Mandatory verification:** Run `zbarimg -q <rendered-frame>.png` on a screenshot of the live page and confirm it prints the exact target URL. If `zbarimg` is not installed in the environment, verify the exact URL fed into `segno` and explicitly note in the QA report that pixel-level QR decoding was not executed.

## 4. Link Preview

A story usually meets its audience first as a card in a messenger.

- Make a `1200×630` JPG up to 300 KB from the story's own characters and palette, with a headline of 2 to 5 words. Look at it at `300 px` wide: if the headline cannot be read there, it is too small.
- Set `og:title`, `og:description`, `og:image` with the full `https://` address and `twitter:card = summary_large_image`. Add `?v=` to the picture address when it changes: messengers keep the old one for days.
- Do not put a play button, a slide number or a QR code on it.

---

*Author: Serge Shima ([t.me/aimastersme](https://t.me/aimastersme) · [sergeshima.com](https://sergeshima.com) · [aimasters.me](https://aimasters.me)) · License: CC BY 4.0 — attribution required · Source: [smixs/visual-story](https://github.com/smixs/visual-story)*
