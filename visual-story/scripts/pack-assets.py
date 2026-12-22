#!/usr/bin/env python3
"""
Visual Story Asset Verifier & WebP Packer.

Verifies raster assets before mounting into visual stories:
  1. True RGBA alpha verification (--expect-alpha): inspects corner & border pixels
     to reject opaque solid/matte backdrops and fake grey-and-white checkerboards.
     Works with Pillow if installed, OR falls back to a built-in pure-Python PNG
     RGBA decoder (zlib + struct) with zero external dependencies.
  2. Mobile Safari 3x DPR GPU memory guard: computes decoded megapixel footprint
     and warns when total surface area exceeds safe WebKit limits (default 12.0 MP).
  3. WebP packing: converts verified PNGs via `cwebp -q 88 -alpha_q 100` (or Pillow
     / macOS `sips` fallback) into --out directory.

Usage:
  python3 pack-assets.py <file-or-dir> [--out <dir>] [--expect-alpha] [--max-mp 12.0] [--no-convert]
"""

from __future__ import annotations

import argparse
import shutil
import struct
import subprocess
import sys
import zlib
from pathlib import Path

IMAGE_EXTS = {".png", ".webp"}


def _paeth(a: int, b: int, c: int) -> int:
    p = a + b - c
    pa = abs(p - a)
    pb = abs(p - b)
    pc = abs(p - c)
    if pa <= pb and pa <= pc:
        return a
    if pb <= pc:
        return b
    return c


def decode_png_stdlib(path: Path) -> tuple[int, int, bool, list[tuple[int, int, int, int]]]:
    """Pure-Python PNG decoder returning (width, height, has_alpha, pixels_rgba).
    Supports 8-bit non-interlaced RGB(2), RGBA(6), Gray(0), Gray+Alpha(4), Indexed(3)."""
    data = path.read_bytes()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError(f"Not a valid PNG signature: {path}")

    pos = 8
    width = height = bit_depth = color_type = interlace = 0
    idat_chunks: list[bytes] = []
    palette: list[tuple[int, int, int]] = []
    trns: bytes | None = None

    while pos + 8 <= len(data):
        length, ctype = struct.unpack(">I4s", data[pos : pos + 8])
        cdata = data[pos + 8 : pos + 8 + length]
        pos += 12 + length
        if ctype == b"IHDR":
            width, height, bit_depth, color_type, _comp, _filt, interlace = struct.unpack(">IIBBBBB", cdata)
        elif ctype == b"PLTE":
            palette = [(cdata[i], cdata[i + 1], cdata[i + 2]) for i in range(0, len(cdata), 3)]
        elif ctype == b"tRNS":
            trns = cdata
        elif ctype == b"IDAT":
            idat_chunks.append(cdata)
        elif ctype == b"IEND":
            break

    if bit_depth != 8 or interlace != 0:
        raise ValueError(f"Unsupported PNG format (bit_depth={bit_depth}, interlace={interlace}); install Pillow to inspect.")

    bpp_map = {0: 1, 2: 3, 3: 1, 4: 2, 6: 4}
    if color_type not in bpp_map:
        raise ValueError(f"Unsupported PNG color_type={color_type}")
    bpp = bpp_map[color_type]
    has_alpha = color_type in (4, 6) or (trns is not None)

    raw = zlib.decompress(b"".join(idat_chunks))
    stride = width * bpp
    recon = bytearray(height * stride)

    src = 0
    for y in range(height):
        ftype = raw[src]
        src += 1
        row_start = y * stride
        for x in range(stride):
            val = raw[src]
            src += 1
            a = recon[row_start + x - bpp] if x >= bpp else 0
            b = recon[row_start - stride + x] if y > 0 else 0
            c = recon[row_start - stride + x - bpp] if (x >= bpp and y > 0) else 0
            if ftype == 0:
                r = val
            elif ftype == 1:
                r = (val + a) & 0xFF
            elif ftype == 2:
                r = (val + b) & 0xFF
            elif ftype == 3:
                r = (val + ((a + b) >> 1)) & 0xFF
            elif ftype == 4:
                r = (val + _paeth(a, b, c)) & 0xFF
            else:
                raise ValueError(f"Unknown PNG filter {ftype}")
            recon[row_start + x] = r

    pixels: list[tuple[int, int, int, int]] = []
    for y in range(height):
        base = y * stride
        for x in range(width):
            idx = base + x * bpp
            if color_type == 6:
                pixels.append((recon[idx], recon[idx + 1], recon[idx + 2], recon[idx + 3]))
            elif color_type == 2:
                pixels.append((recon[idx], recon[idx + 1], recon[idx + 2], 255))
            elif color_type == 4:
                g = recon[idx]
                pixels.append((g, g, g, recon[idx + 1]))
            elif color_type == 0:
                g = recon[idx]
                pixels.append((g, g, g, 255))
            elif color_type == 3:
                pi = recon[idx]
                pr, pg, pb = palette[pi]
                pa = trns[pi] if (trns is not None and pi < len(trns)) else 255
                pixels.append((pr, pg, pb, pa))

    return width, height, has_alpha, pixels


def load_image_rgba(path: Path) -> tuple[int, int, bool, list[tuple[int, int, int, int]]]:
    try:
        from PIL import Image  # type: ignore

        with Image.open(path) as im:
            has_alpha = im.mode in ("RGBA", "LA", "PA") or ("transparency" in im.info)
            rgba = im.convert("RGBA")
            w, h = rgba.size
            get_px = getattr(rgba, "get_flattened_data", rgba.getdata)
            return w, h, has_alpha, list(get_px())
    except ImportError:
        if path.suffix.lower() == ".png":
            return decode_png_stdlib(path)
        raise RuntimeError(f"Pillow is required to inspect non-PNG image: {path}")


def is_neutral_grey_or_white(r: int, g: int, b: int) -> bool:
    return (max(r, g, b) - min(r, g, b)) <= 16 and min(r, g, b) >= 140


def detect_fake_checkerboard(w: int, h: int, pixels: list[tuple[int, int, int, int]]) -> bool:
    """Detect opaque alternating light/grey checkerboard tiles along the border/corners."""
    # Sample top and bottom rows + left and right columns
    border_rows = []
    for y in (0, min(2, h - 1), max(0, h - 3), h - 1):
        border_rows.append([pixels[y * w + x] for x in range(w)])

    transitions = 0
    neutral_count = 0
    total = 0
    for row in border_rows:
        prev_luma = None
        for r, g, b, a in row:
            total += 1
            if a >= 240 and is_neutral_grey_or_white(r, g, b):
                neutral_count += 1
                luma = (r + g + b) // 3
                if prev_luma is not None and abs(luma - prev_luma) >= 24:
                    transitions += 1
                prev_luma = luma
            else:
                prev_luma = None

    if total == 0:
        return False
    neutral_ratio = neutral_count / total
    # A genuine painted checkerboard has mostly neutral light/grey border pixels AND repeated sharp step transitions
    return neutral_ratio >= 0.65 and transitions >= 8


def check_alpha(path: Path, w: int, h: int, has_alpha: bool, pixels: list[tuple[int, int, int, int]]) -> tuple[bool, str]:
    if not has_alpha:
        if detect_fake_checkerboard(w, h, pixels):
            return False, "Fake checkerboard background baked into opaque RGB pixels (no alpha channel)"
        return False, "Opaque image without alpha channel (expected transparent RGBA cutout)"

    # Inspect corners + 4px outer border ring
    ring = min(4, max(1, min(w, h) // 8))
    border_pixels: list[tuple[int, int, int, int]] = []
    for y in range(h):
        if y < ring or y >= h - ring:
            for x in range(w):
                border_pixels.append(pixels[y * w + x])
        else:
            for x in range(ring):
                border_pixels.append(pixels[y * w + x])
            for x in range(w - ring, w):
                border_pixels.append(pixels[y * w + x])

    transparent_border = sum(1 for _r, _g, _b, a in border_pixels if a < 16)
    ratio = transparent_border / max(1, len(border_pixels))

    if ratio < 0.25:
        if detect_fake_checkerboard(w, h, pixels):
            return False, f"Fake checkerboard background detected (only {ratio*100:.1f}% transparent border pixels)"
        return False, f"Opaque solid/matte border detected (only {ratio*100:.1f}% transparent border pixels; expected >= 25%)"

    note = ""
    body = [p[3] for p in pixels if p[3] >= 200]
    if body and sum(1 for v in body if v < 255) / len(body) > 0.5:
        note = "; WARN: the body is see-through (alpha 200-254), stretch it to 255 or dark backgrounds will shine through"
    return True, f"true RGBA alpha OK ({ratio*100:.1f}% transparent border){note}"


def convert_to_webp(src: Path, dst: Path) -> str:
    dst.parent.mkdir(parents=True, exist_ok=True)
    if src.suffix.lower() == ".webp":
        if src.resolve() != dst.resolve():
            shutil.copy2(src, dst)
        return "copied webp"

    cwebp = shutil.which("cwebp")
    if cwebp:
        subprocess.run(
            [cwebp, "-quiet", "-q", "88", "-alpha_q", "100", str(src), "-o", str(dst)],
            check=True,
        )
        return "cwebp -q 88 -alpha_q 100"

    try:
        from PIL import Image  # type: ignore

        with Image.open(src) as im:
            im.save(dst, format="WEBP", quality=88)
        return "Pillow WebP q88"
    except ImportError:
        pass

    sips = shutil.which("sips")
    if sips:
        subprocess.run([sips, "-s", "format", "webp", str(src), "--out", str(dst)], check=True, stdout=subprocess.DEVNULL)
        return "sips webp"

    shutil.copy2(src, dst.with_suffix(src.suffix))
    return "kept PNG (no cwebp/Pillow/sips)"


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify RGBA alpha, Safari 3x GPU megapixel budget, and pack PNG -> WebP")
    parser.add_argument("target", help="PNG/WebP file or directory of assets")
    parser.add_argument("--out", help="Output directory for packed WebP files (optional)")
    parser.add_argument("--expect-alpha", action="store_true", help="Fail if any asset lacks true transparent RGBA border")
    parser.add_argument("--max-mp", type=float, default=12.0, help="Decoded megapixel warning threshold for mobile Safari (default: 12.0)")
    parser.add_argument("--no-convert", action="store_true", help="Inspect only; skip WebP conversion")
    args = parser.parse_args()

    target = Path(args.target)
    if not target.exists():
        print(f"ERROR: path not found: {target}", file=sys.stderr)
        return 2

    files = [target] if target.is_file() else sorted(f for f in target.rglob("*") if f.is_file() and f.suffix.lower() in IMAGE_EXTS)
    if not files:
        print("WARN: no PNG/WebP files found.")
        return 0

    failures = 0
    total_mp = 0.0

    for f in files:
        try:
            w, h, has_alpha, pixels = load_image_rgba(f)
        except Exception as exc:
            print(f"FAIL [DECODE] {f}: {exc}")
            failures += 1
            continue

        mp = (w * h) / 1_000_000.0
        total_mp += mp
        status_notes = [f"{w}x{h} ({mp:.2f} MP)"]

        if args.expect_alpha:
            ok, msg = check_alpha(f, w, h, has_alpha, pixels)
            if not ok:
                print(f"FAIL [ALPHA] {f} ({w}x{h}): {msg}")
                failures += 1
                continue
            status_notes.append(msg)

        if args.out and not args.no_convert:
            rel = f.name if target.is_file() else f.relative_to(target)
            dst = Path(args.out) / Path(rel).with_suffix(".webp")
            conv = convert_to_webp(f, dst)
            status_notes.append(f"-> {dst} ({conv})")

        print(f"OK   {f}: " + " | ".join(status_notes))

    if total_mp > args.max_mp:
        print(
            f"WARN [SAFARI-GPU] Total decoded surface = {total_mp:.2f} MP (threshold {args.max_mp:.1f} MP). "
            "At iPhone 3x DPR this risks WebKit GPU tab reloads; downscale or hide inactive slides with display:none."
        )

    if failures:
        print(f"\nFAIL: {failures} asset(s) failed verification (total decoded={total_mp:.2f} MP)")
        return 1

    print(f"\nPASS: {len(files)} asset(s) verified (total decoded={total_mp:.2f} MP)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
