#!/usr/bin/env python3
"""Append ?v=<build> to image URLs in deck.js and css/js links in index.html
so browsers never serve stale cached assets after a redeploy."""
import re
import sys

v, out = sys.argv[1], sys.argv[2]
p = f"{out}/deck.js"
t = open(p, encoding="utf-8").read()
t, n = re.subn(
    r'(src="\$\{IMG\}\$\{(?:file|f|s\.img)\})"',
    lambda m: m.group(1) + "?v=" + v + '"',
    t,
)
if n == 0:
    raise SystemExit("cache-bust: no image src templates found in deck.js")
open(p, "w", encoding="utf-8").write(t)

h = f"{out}/index.html"
s = open(h, encoding="utf-8").read()
s, k = re.subn(
    r'((?:href|src)="[\w.-]+\.(?:css|js))"',
    lambda m: m.group(1) + "?v=" + v + '"',
    s,
)
open(h, "w", encoding="utf-8").write(s)
print(f"cache-bust: {n} image templates, {k} css/js links -> v={v}")
