#!/usr/bin/env python3
"""Pictures and video straight from the scene: every frame is drawn on purpose, nothing is recorded from the screen.

  python3 capture.py stops <project> [--out folder]            a PNG of every stop and one sheet with all of them
  python3 capture.py shot <project> 3.2 5 7.75 [--out folder]  PNG of any moments
  python3 capture.py flight <project> 0 6 .25 [--out folder]   one sheet of a flight from 0 to 6 s, a frame every .25 s with the time on it
  python3 capture.py life <project> 2 [--out folder]           stop 2, counted from 0 as in ?stop=2, over 45 seconds of talking: does anything drift over the words?
  python3 capture.py keep <project> 0                          remembers an accepted stop in <project>/kept; check.py --only kept proves later that it has not changed
  python3 capture.py video <project> [--out folder]            world.mp4, 1920x1080, 60 frames per second (needs ffmpeg)
"""
import argparse, base64, http.server, shutil, subprocess, sys, time
from pathlib import Path
sys.dont_write_bytecode = True
from cdp import Tab, address

FPS, PARTS, REST = 60, 3, 2.2
BREATHS = (3, 8.6, 20)            # a kept stop is compared at several moments of its breathing
got: dict[str, bytearray] = {}
done: dict[str, str] = {}


class Take(http.server.SimpleHTTPRequestHandler):
    def do_POST(self) -> None:
        _, part, what = self.path.split("/")
        body = self.rfile.read(int(self.headers["Content-Length"]))
        if what == "done":
            done[part] = body.decode()
        else:
            got.setdefault(part, bytearray()).extend(body)
        self.send_response(204)
        self.end_headers()


ENCODE = """(() => { const P = %d, N = %d, F = %d, REST = %f; (async () => {
  const c = document.querySelector('canvas'), line = [], stops = __world.stops; let T = 0, A = 3;
  const rest = (s) => { for (let i = 0; i < s * F; i++) { line.push([T, A]); A += 1 / F; } };
  rest(REST); for (const s of stops.slice(1)) { while (T < s - 1e-6) { T = Math.min(s, T + 1 / F); A += 1 / F; line.push([T, A]); } rest(s === stops.at(-1) ? REST * 1.8 : REST); }
  const a = Math.floor(line.length * P / N), b = Math.floor(line.length * (P + 1) / N); let buf = [], size = 0, sent = Promise.resolve(), err = '';
  const send = () => { const x = new Blob(buf); buf = []; size = 0; sent = sent.then(() => fetch('/' + P + '/data', { method: 'POST', body: x })); };
  const e = new VideoEncoder({ output: (k) => { const u = new Uint8Array(k.byteLength); k.copyTo(u); buf.push(u); size += u.length; if (size > 4e6) send(); }, error: (x) => { err = String(x); } });
  e.configure({ codec: 'avc1.64002A', width: 1920, height: 1080, bitrate: 18e6, framerate: F, avc: { format: 'annexb' } });
  for (let i = a; i < b && !err; i++) { __world.draw(...line[i]); const f = new VideoFrame(c, { timestamp: Math.round((i - a) * 1e6 / F), duration: Math.round(1e6 / F) }); e.encode(f, { keyFrame: (i - a) %% (F * 2) === 0 }); f.close(); while (e.encodeQueueSize > 8) await new Promise((r) => setTimeout(r, 2)); }
  await e.flush(); send(); await sent; await fetch('/' + P + '/done', { method: 'POST', body: err || 'ok ' + (b - a) });
})().catch((x) => fetch('/' + P + '/done', { method: 'POST', body: String(x) })); })()"""


SHEET = """(() => { const n = %d, C = %d, s = document.createElement('canvas'), W = 648, H = 368, x = s.getContext('2d'); s.width = W * Math.min(C, n) + 8; s.height = H * Math.ceil(n / C) + 8;
  x.fillStyle = '#888'; x.fillRect(0, 0, s.width, s.height); x.imageSmoothingQuality = 'high';
  window.__sheet = (i, label) => { if (i === undefined) return s.toDataURL('image/jpeg', .9); const X = 8 + (i %% C) * W, Y = 8 + Math.floor(i / C) * H; x.drawImage(document.querySelector('canvas'), X, Y, 640, 360);
    if (label) { x.font = '600 22px sans-serif'; x.fillStyle = '#000'; x.fillRect(X, Y + 330, x.measureText(label).width + 16, 30); x.fillStyle = '#fff'; x.fillText(label, X + 8, Y + 353); } }; return 1; })()"""


def pictures(url: str, out: Path, times: list[float] | None, life: bool = False) -> None:
    out.mkdir(parents=True, exist_ok=True)
    made = []
    with Tab("world-shot") as t:
        t.size(1600, 900)
        t.open(url + "?cap=1&dpr=1")
        shots = [(T, T + 3) for T in times or t.ev("__world.stops")]
        if life:
            stop = t.ev(f"__world.stops[{int(times[0])}]")
            shots = [(stop, stop + 3 + 5.6 * i) for i in range(9)]
        t.ev(SHEET % (len(shots), 3))
        for i, (T, A) in enumerate(shots):
            b = t.ev(f"(__world.draw({T}, {A}), __sheet({i}), document.querySelector('canvas').toDataURL('image/png'))")
            p = out / (f"life-{i}.png" if life else f"{T:07.2f}.png" if times else f"stop-{i:02d}.png")
            p.write_bytes(base64.b64decode(b.split(",")[1]))
            made.append(p)
        if len(made) > 1:
            sheet = out / ("life.jpg" if life else "sheet.jpg")
            sheet.write_bytes(base64.b64decode(t.ev("__sheet()").split(",")[1]))
            made.append(sheet)
        if t.log:
            print("console:", "; ".join(dict.fromkeys(t.log)))
    print("\n".join(map(str, made)))


def flight(url: str, out: Path, a: float, b: float, step: float) -> None:
    out.mkdir(parents=True, exist_ok=True)
    n = round((b - a) / step) + 1
    with Tab("world-flight") as t:
        t.size(1280, 720)
        t.open(url + "?cap=1&dpr=1")
        t.ev(SHEET % (n, 4))
        for i in range(n):
            T = a + i * step
            t.ev(f"(__world.draw({T}, {T + 3}), __sheet({i}, '{T:.2f}'), 1)")
        p = out / "flight.jpg"
        p.write_bytes(base64.b64decode(t.ev("__sheet()").split(",")[1]))
    print(p)


def keep(url: str, out: Path, stop: int) -> None:
    out.mkdir(parents=True, exist_ok=True)
    with Tab("world-keep") as t:
        t.size(1600, 900)
        t.open(url + "?cap=1&dpr=1")
        for A in BREATHS:
            p = out / f"stop-{stop:02d}-{A}.png"
            p.write_bytes(base64.b64decode(t.ev(f"(__world.draw(__world.stops[{stop}], {A}), document.querySelector('canvas').toDataURL('image/png'))").split(",")[1]))
            print(p)


def video(url: str, out: Path) -> None:
    if not shutil.which("ffmpeg"):
        sys.exit("ffmpeg is missing: brew install ffmpeg or apt install ffmpeg")
    out.mkdir(parents=True, exist_ok=True)
    tabs = [Tab(f"world-video{i}") for i in range(PARTS)]
    try:
        for i, t in enumerate(tabs):
            t.__enter__()
            t.size(1920, 1080)
            t.open(url + "?cap=1&dpr=1")
            t.ev(ENCODE % (i, PARTS, FPS, REST) + ", 1")
        t0 = time.time()
        while len(done) < PARTS and time.time() - t0 < 1800:
            time.sleep(.5)
    finally:
        for t in tabs:
            t.__exit__()
    if len(done) < PARTS or not all(v.startswith("ok") for v in done.values()):
        sys.exit(f"video failed: {done or 'no answer from the browser'}")
    raw = out / "world.h264"
    raw.write_bytes(b"".join(bytes(got[str(i)]) for i in range(PARTS)))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-r", str(FPS), "-i", str(raw), "-c", "copy", "-movflags", "+faststart", str(out / "world.mp4")], check=True)
    raw.unlink()
    print(out / "world.mp4", f"{sum(int(v.split()[1]) for v in done.values()) / FPS:.1f} s")


def main() -> None:
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("what", choices=("stops", "shot", "flight", "life", "keep", "video"))
    a.add_argument("project")
    a.add_argument("times", nargs="*", type=float)
    a.add_argument("--out", type=Path)
    o = a.parse_args()
    if o.what == "shot" and not o.times:
        a.error("shot needs times in seconds")
    if o.what == "life" and len(o.times) != 1:
        a.error("life needs the number of one stop, counting from 0")
    if o.what == "keep":
        if len(o.times) != 1 or o.project.startswith("http"):
            a.error("keep needs a project folder and the number of one stop, counting from 0")
        return keep(address(o.project), Path(o.project) / "kept", int(o.times[0]))
    if o.what == "flight" and (len(o.times) not in (2, 3) or o.times[1] <= o.times[0] or o.times[2:] == [0]):
        a.error("flight needs its start and its end in seconds, and a step if .25 does not suit you")
    out = o.out or (Path(".scratch/world") if o.project.startswith("http") else Path(o.project) / ".scratch")
    if o.what == "flight":
        return flight(address(o.project), out, *o.times[:2], *(o.times[2:] or [.25]))
    video(address(o.project, Take), out) if o.what == "video" else pictures(address(o.project), out, o.times or None, o.what == "life")


main()
