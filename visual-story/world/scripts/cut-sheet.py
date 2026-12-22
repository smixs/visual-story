#!/usr/bin/env python3
"""Cuts a transparent sheet with several objects into separate pictures (needs Pillow).

  python3 cut-sheet.py <sheet.png> <project>/img <width> name1 name2 - name4

Names go row by row, left to right; "-" skips a piece. width is for the widest piece, the others keep their proportion to it.
If the number of names is wrong, the script lists the pieces it found and writes nothing.
"""
import sys
from pathlib import Path
from PIL import Image, ImageFilter


def pieces(a: Image.Image) -> list[tuple[int, int, int, int]]:
    small = a.resize((a.width // 8, a.height // 8)).filter(ImageFilter.MaxFilter(5))
    px, seen, boxes = small.load(), set(), []
    for y in range(small.height):
        for x in range(small.width):
            if px[x, y] < 60 or (x, y) in seen:
                continue
            todo, xs, ys = [(x, y)], [], []
            seen.add((x, y))
            while todo:
                u, v = todo.pop()
                xs.append(u)
                ys.append(v)
                for n in ((u + 1, v), (u - 1, v), (u, v + 1), (u, v - 1)):
                    if 0 <= n[0] < small.width and 0 <= n[1] < small.height and n not in seen and px[n] >= 60:
                        seen.add(n)
                        todo.append(n)
            if len(xs) > 60:                          # crumbs and dust are not objects
                boxes.append((min(xs) * 8, min(ys) * 8, max(xs) * 8 + 8, max(ys) * 8 + 8))
    rows: list[list] = []                             # one row: the pieces whose middles are inside the first one's height
    for b in sorted(boxes, key=lambda b: (b[1] + b[3])):
        if rows and (b[1] + b[3]) / 2 < rows[-1][0][3]:
            rows[-1].append(b)
        else:
            rows.append([b])
    return [b for r in rows for b in sorted(r)]


def main() -> None:
    if len(sys.argv) < 5:
        sys.exit(__doc__)
    src, out, wide, names = Path(sys.argv[1]), Path(sys.argv[2]), int(sys.argv[3]), sys.argv[4:]
    im = Image.open(src).convert("RGBA")
    a = im.getchannel("A")
    if a.getextrema()[0] > 200:
        sys.exit(f"{src} has no transparency: ask the generator for a transparent background")
    # Generators leave a faint cloud around the object and a body that is not quite solid: 245 instead of 255
    top = min(a.getextrema()[1], 244)
    a = a.point(lambda v: 0 if v < 24 else min(255, round((v - 24) * 255 / (top - 24))))
    boxes = pieces(a)
    if len(boxes) != len(names):
        sys.exit(f"found {len(boxes)} pieces, got {len(names)} names. Pieces: {boxes}")
    spread = im.convert("RGBa").filter(ImageFilter.GaussianBlur(4)).convert("RGBA").convert("RGB")
    rgb = Image.composite(im.convert("RGB"), spread, a.point(lambda v: 255 if v > 220 else 0))
    rgb.putalpha(a)
    cuts = []
    for name, b in zip(names, boxes):
        t = a.crop((max(b[0], 0), max(b[1], 0), min(b[2], im.width), min(b[3], im.height))).getbbox()
        cuts.append((name, rgb.crop((b[0] + t[0] - 3, b[1] + t[1] - 3, b[0] + t[2] + 3, b[1] + t[3] + 3))))
    k = min(1, wide / max(c.width for _, c in cuts))
    for name, c in cuts:
        if name != "-":
            c = c.resize((max(1, round(c.width * k)), max(1, round(c.height * k))), Image.LANCZOS)
            c.save(out / f"{name}.webp", quality=86, alpha_quality=92, method=6, exact=True)
            print(name, c.size, f"{(out / f'{name}.webp').stat().st_size // 1024} KB")


main()
