#!/usr/bin/env python3
"""Turns full-canvas transparent layers into a puppet for the world engine (needs Pillow).

  python3 cut-layers.py <spec.json> <folder with layers> <project>

spec.json, parts from the farthest to the nearest, pivot is the joint in pixels of the full canvas:
  { "rig": "guide", "scale": 0.5, "parts": [
      { "key": "body", "file": "body.png", "pivot": [300, 700] },
      { "key": "arm",  "file": "arm.png",  "pivot": [360, 420] },
      { "key": "hand", "file": "hand.png", "pivot": [470, 300], "parent": "arm" },
      { "key": "head", "file": "head.png", "pivot": [300, 330], "grid": 16 } ] }
grid is needed only for parts that ripple (hair, cloth). Writes img/<rig>_<key>.webp and js/rigs.js.
"""
import json, re, sys
from pathlib import Path
from PIL import Image, ImageFilter


def main() -> None:
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    spec, layers, site = json.loads(Path(sys.argv[1]).read_text()), Path(sys.argv[2]), Path(sys.argv[3])
    scale, size, parts = spec.get("scale", 1), None, []
    for p in spec["parts"]:
        im = Image.open(layers / p["file"]).convert("RGBA")
        if size and im.size != size:
            sys.exit(f"{p['file']} is {im.size}, the others are {size}: layers must share one canvas")
        size = im.size
        # Generators leave a faint cloud around the figure and a body that is not quite solid: 245 instead of 255
        a = im.getchannel("A")
        top = min(a.getextrema()[1], 244)
        a = a.point(lambda v: 0 if v < 24 else min(255, round((v - 24) * 255 / (top - 24))))
        box = a.getbbox()
        if not box or a.getextrema()[0] > 200:
            sys.exit(f"{p['file']} has no transparency: this is a background, not a layer")
        # Colour under the soft edge comes from the nearest painted pixels, otherwise a dark or white rim appears in motion
        spread = im.convert("RGBa").filter(ImageFilter.GaussianBlur(4)).convert("RGBA").convert("RGB")
        rgb = Image.composite(im.convert("RGB"), spread, a.point(lambda v: 255 if v > 220 else 0))
        rgb.putalpha(a)
        x0, y0, x1, y1 = max(box[0] - 3, 0), max(box[1] - 3, 0), min(box[2] + 3, size[0]), min(box[3] + 3, size[1])
        cut = rgb.crop((x0, y0, x1, y1))
        cut = cut.resize((max(1, round(cut.width * scale)), max(1, round(cut.height * scale))), Image.LANCZOS)
        name = f"{spec['rig']}_{p['key']}"
        cut.save(site / "img" / f"{name}.webp", quality=86, alpha_quality=90, method=6, exact=True)
        part = {"key": p["key"], "img": name, "box": [x0, y0, x1 - x0, y1 - y0], "pivot": p["pivot"]}
        part |= {k: p[k] for k in ("parent", "grid") if k in p}
        parts.append(part)
        print(name, cut.size, f"{(site / 'img' / f'{name}.webp').stat().st_size // 1024} KB")
    keys = {p["key"] for p in parts}
    lost = [p["key"] for p in parts if p.get("parent") and p["parent"] not in keys]
    if lost:
        sys.exit(f"unknown parent for: {', '.join(lost)}")
    f = site / "js/rigs.js"
    old = re.search(r"RIGS = (\{.*\});", f.read_text(), re.S) if f.exists() else None
    rigs = json.loads(old.group(1)) if old else {}
    rigs[spec["rig"]] = {"w": size[0], "h": size[1], "parts": parts}
    f.write_text("// made by cut-layers.py: parts of puppets and their joints\nexport const RIGS = " + json.dumps(rigs, indent=1) + ";\n")


main()
