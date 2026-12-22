#!/usr/bin/env python3
"""Lists the pictures for the loader and builds the folder to publish (Python 3 stdlib).

  python3 build.py <project>          js/manifest.js only: run after every change in img/
  python3 build.py <project> --dist   the same plus dist/: one minified script, the file list inside index.html

Bundling uses bun or esbuild if one is installed. Without them dist/ gets the modules as they are: it works, but opens slower.
"""
import argparse, gzip, hashlib, json, re, shutil, struct, subprocess, sys
from pathlib import Path

SPOT = "/*FILES*/null/*END*/"


def size_of(p: Path) -> tuple[int, int]:
    b = p.read_bytes()[:40]
    if b[:8] == b"\x89PNG\r\n\x1a\n":
        return struct.unpack(">II", b[16:24])
    if b[:4] == b"RIFF" and b[8:12] == b"WEBP":
        kind = b[12:16]
        if kind == b"VP8X":
            return 1 + int.from_bytes(b[24:27], "little"), 1 + int.from_bytes(b[27:30], "little")
        if kind == b"VP8L":
            v = int.from_bytes(b[21:25], "little")
            return 1 + (v & 0x3FFF), 1 + (v >> 14 & 0x3FFF)
        if kind == b"VP8 ":
            w, h = struct.unpack("<HH", b[26:30])
            return w & 0x3FFF, h & 0x3FFF
    sys.exit(f"{p}: only .webp and .png pictures are supported")


def tag(b: bytes) -> str:
    return hashlib.md5(b).hexdigest()[:8]


def bundle(site: Path) -> bytes | None:
    entry = str(site / "js/story.js")
    for tool, cmd in (("bun", ["bun", "build", entry, "--minify", "--format", "esm", "--target", "browser"]),
                      ("esbuild", ["esbuild", entry, "--bundle", "--minify", "--format=esm"])):
        if shutil.which(tool):
            r = subprocess.run(cmd, capture_output=True)
            if r.returncode:
                sys.exit(r.stderr.decode())
            return r.stdout
    return None


def main() -> None:
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("project", type=Path)
    a.add_argument("--dist", action="store_true")
    o = a.parse_args()
    site = o.project.resolve()
    html = (site / "index.html").read_text()
    if SPOT not in html:
        sys.exit(f"index.html lost the marker {SPOT}: the file list has nowhere to go")
    files: dict[str, list] = {}
    for p in sorted((site / "img").iterdir()):
        if p.name.startswith("."):
            continue
        if p.stem in files or p.stem == "app":
            sys.exit(f"two pictures named {p.stem}, or a picture named app: names must be unique")
        b = p.read_bytes()
        files[p.stem] = [f"img/{p.name}?v={tag(b)}", len(b), len(b), *size_of(p)]
    (site / "js/manifest.js").write_text("// made by build.py: name -> [address, bytes, bytes on the wire, width, height]\nexport const FILES = " + json.dumps(files, indent=1) + ";\n")
    m = re.search(r'data-first="([^"]*)"', html)
    first = (m.group(1) if m else "").split()
    lost = [n for n in first if n not in files]
    if lost:
        sys.exit(f"data-first in index.html names pictures that are not in img/: {', '.join(lost)}")
    kb = lambda n: f"{n / 1024:.0f} KB"
    for n, f in files.items():
        if f[3] > 2048 or f[1] > 400_000:
            print(f"heavy: {n} {f[3]}x{f[4]} {kb(f[1])}. Does it ever cover the whole screen? If not, make it smaller")
    if o.dist:
        dist = site / "dist"
        dist.mkdir(exist_ok=True)
        for p in dist.iterdir():
            if p.name not in (".vercel", ".wrangler"):
                shutil.rmtree(p) if p.is_dir() else p.unlink()
        for p in site.iterdir():
            keep_file = p.is_file() and p.name != "index.html" and (p.name == "_headers" or p.suffix in (".svg", ".jpg", ".png", ".ico", ".json", ".txt", ".webmanifest"))
            if p.name in ("img", "fonts"):
                shutil.copytree(p, dist / p.name, ignore=shutil.ignore_patterns(".*"))
            elif keep_file:
                shutil.copy2(p, dist / p.name)
        js, app = bundle(site), {}
        if js:
            name = f"app.{tag(js)}.js"
            (dist / name).write_bytes(js)
            app = {"app": [name, len(js), len(gzip.compress(js, 9))]}
        else:
            shutil.copytree(site / "js", dist / "js")
            shutil.copytree(site / "vendor", dist / "vendor")
            print("no bun or esbuild: modules copied as they are")
        files = {**app, **files}
        (dist / "index.html").write_text(html.replace(SPOT, json.dumps(files, separators=(",", ":"))))
        print("built", dist)
    code = files.get("app", [0, 0, 0])[2]
    print(f"first screen {kb(code + sum(files[n][2] for n in first))}" + (f" (code {kb(code)})" if code else " without code") + f", pictures in all {kb(sum(f[2] for n, f in files.items() if n != 'app'))}")


main()
