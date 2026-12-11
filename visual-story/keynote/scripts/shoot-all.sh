#!/usr/bin/env bash
# Build into an isolated dir and screenshot EVERY slide at 1600x900 (print mode = settled state)
# through headless agent-browser, plus one all-slides contact sheet for visual QA.
# Fails with non-zero exit if any slide screenshot is missing.
# Usage: shoot-all.sh <project-dir>  -> <project>/.scratch/check-all/{NN.png, all.jpg}
set -euo pipefail
P=$(cd "${1:?usage: shoot-all.sh <project-dir>}" && pwd)
HERE=$(cd "$(dirname "$0")" && pwd)
B="$P/.scratch/check-all"
rm -rf "$B" && mkdir -p "$B"
"$HERE/build.sh" "$P" "$B/dist" >/dev/null
N=$(node -e 'const fs=require("fs");const s=fs.readFileSync(process.argv[1],"utf8");const a=s.slice(s.indexOf("const SLIDES"),s.indexOf("\n];")+3);console.log(new Function(a.replace("const SLIDES =","return"))().length)' "$B/dist/deck.js")
S="deckshoot-$$"
trap 'agent-browser --session "$S" close >/dev/null 2>&1 || true' EXIT
agent-browser --session "$S" set viewport 1600 900 >/dev/null
for ((i=1; i<=N; i++)); do
  f=$(printf '%02d' "$i")
  agent-browser --session "$S" open "file://$B/dist/index.html?print=1&s=$i#$i" >/dev/null
  agent-browser --session "$S" wait --load networkidle >/dev/null 2>&1 || true
  agent-browser --session "$S" wait 300 >/dev/null
  agent-browser --session "$S" screenshot "$B/$f.png" >/dev/null || echo "slide $i: screenshot failed" >&2
done
magick montage -label "" "$B"/[0-9][0-9].png -tile 6x -geometry 480x270+3+3 "$B/all.jpg" 2>/dev/null || true
SHOTS=$(ls "$B"/[0-9][0-9].png 2>/dev/null | wc -l | tr -d ' ')
echo "slides=$N shots=$SHOTS sheet=$B/all.jpg"
[ "$SHOTS" = "$N" ]
