#!/usr/bin/env bash
# Build a deploy-ready snapshot of a keynote deck: <project>/site -> <out> (default <project>/.scratch/build/dist).
# Converts PNG/JPG to WebP (cached), appends cache-busting ?v= to image and code URLs, writes _headers.
# Usage: build.sh <project-dir> [out-dir]  (never build into a dir another process is also building into)
set -euo pipefail
P=$(cd "${1:?usage: build.sh <project-dir> [out-dir]}" && pwd)
OUT=${2:-$P/.scratch/build/dist}
HERE=$(cd "$(dirname "$0")" && pwd)
CACHE="$P/.scratch/webp-cache"
[ -f "$P/site/index.html" ] || { echo "missing $P/site/index.html"; exit 1; }
rm -rf "$OUT" && mkdir -p "$OUT"
cp -R "$P/site/." "$OUT/"
# PNG/JPG -> WebP: max 1920px wide, q85; files named *shot* (UI screenshots) q92 at 2400px
if [ -d "$OUT/images" ]; then
  find "$OUT/images" -type f \( -name '*.png' -o -name '*.jpg' \) | while read -r f; do
    base="${f%.*}"; rel="${base#$OUT/images/}"; c="$CACHE/$rel.webp"
    src=$(ls "$P/site/images/$rel".* 2>/dev/null | head -1)
    if [ -f "$c" ] && [ "$c" -nt "$src" ]; then cp "$c" "$base.webp"
    else
      w=$(sips -g pixelWidth "$f" | awk '/pixelWidth/{print $2}')
      case "$f" in *shot*) q=92; mw=2400;; *) q=85; mw=1920;; esac
      if [ "$w" -gt "$mw" ]; then r="-resize $mw 0"; else r=""; fi
      cwebp -quiet -q "$q" -m 6 -sharp_yuv $r "$f" -o "$base.webp"
      mkdir -p "$(dirname "$c")" && cp "$base.webp" "$c"
    fi
    rm "$f"
  done
fi
sed -i '' -E 's/(img: "[^"]+)\.(png|jpg)"/\1.webp"/g' "$OUT/deck.js"
if grep -n 'img: "[^"]*\.\(png\|jpg\)"' "$OUT/deck.js"; then echo "non-webp image refs left"; exit 1; fi
printf '/*\n  Cache-Control: public, max-age=60\n/images/*\n  Cache-Control: public, max-age=31536000, immutable\n/fonts/*\n  Cache-Control: public, max-age=31536000, immutable\n' > "$OUT/_headers"
V=$(date +%s)
python3 "$HERE/cache-bust.py" "$V" "$OUT"
echo "dist ready: $OUT ($(du -sh "$OUT" | cut -f1))"
