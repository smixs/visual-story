#!/usr/bin/env python3
"""Checks a world by machine: what the eye misses on a fast laptop and the audience sees on stage.

  python3 check.py <project folder, dist folder or address> [--only same,rest,motion,kept,speed,load,touch] [--allow 41.5,109.6]

  same     one story time always gives one picture, whatever was shown before
  rest     at every stop the objects have already landed: nothing hangs in mid-air while the speaker talks
  motion   no frame jumps: every step is compared with its neighbours. Intended hits go to --allow
  kept     stops remembered by capture.py keep look as they did when they were accepted
  speed    how long one frame takes to draw at 1600x900: a heavy scene stutters on a weaker laptop
  load     time to the first frame on a normal, a slow and a very slow network
  touch    a phone: asks to be turned, right half forward, left half back, a swipe does nothing
Console errors and camera warnings fail the run as well.
"""
import argparse, base64, json, re, statistics, sys, time
from pathlib import Path
sys.dont_write_bytecode = True
from cdp import Tab, address

NETS = {"normal": (0, 0), "slow 1.6 Mbit/s": (1.6e6, 150), "very slow 0.4 Mbit/s": (4e5, 400)}
FRAME = """(() => { const c = document.querySelector('canvas'), s = document.createElement('canvas'); s.width = 240; s.height = 135;
  const x = s.getContext('2d', { willReadFrequently: true });
  window.__grab = (T, A) => { __world.draw(T, A); x.drawImage(c, 0, 0, 240, 135); return x.getImageData(0, 0, 240, 135).data; };
  window.__diff = (a, b) => { let d = 0; for (let i = 0; i < a.length; i++) d += Math.abs(a[i] - b[i]); return d / (a.length * .75); }; return 1; })()"""
bad: list[str] = []


def line(ok: bool, name: str, text: str = "") -> None:
    print(("ok    " if ok else "FAIL  ") + name + (": " + text if text else ""), flush=True)
    if not ok:
        bad.append(name)


def skip(name: str, why: str) -> None:
    print(f"skip  {name}: {why}", flush=True)


def speed(url: str) -> None:
    with Tab("world-speed") as t:
        t.size(1600, 900)
        t.open(url + "?cap=1&dpr=1.6")
        gpu, ms = t.ev("""(() => { const g = document.querySelector('canvas').getContext('webgl2'), i = g.getExtension('WEBGL_debug_renderer_info'), p = new Uint8Array(4), E = Math.max(...__world.stops), ms = [];
          for (let n = 0; n < 60; n++) { const a = performance.now(); __world.draw(E * n / 59, 5 + n); g.readPixels(0, 0, 1, 1, g.RGBA, g.UNSIGNED_BYTE, p); if (n > 5) ms.push(performance.now() - a); }
          return [i ? g.getParameter(i.UNMASKED_RENDERER_WEBGL) : 'unknown', ms.sort((a, b) => a - b)]; })()""")
        if any(w in gpu.lower() for w in ("swiftshader", "llvmpipe", "software")):
            return skip("speed", f"no graphics card here ({gpu}), the numbers would mean nothing")
        slow = ms[int(len(ms) * .9)]
        line(slow < 12, "speed", f"usual frame {ms[len(ms) // 2]:.1f} ms, slow frame {slow:.1f} ms of 16.7 available, on {gpu}")


def same(t: Tab, end: float) -> None:
    w = t.ev("""(() => { const E = %f, ts = [...__world.stops, ...Array.from({ length: 24 }, (_, i) => E * (i + .5) / 24)], one = ts.map((T) => __grab(T, 5).slice());
      return ts.map((T, i) => i).reverse().map((i) => [ts[i], __diff(one[i], __grab(ts[i], 5))]).sort((a, b) => b[1] - a[1])[0]; })()""" % end)
    line(w[1] < .02, "same", "every moment repeats exactly" if w[1] < .02 else f"moment {w[0]:.2f} looks different the second time (by {w[1]:.2f}): something is remembered between frames")


def rest(t: Tab) -> None:
    w = t.ev("__world.stops.slice(1).map((T) => [T, __diff(__grab(T - .05, 5).slice(), __grab(T, 5))]).filter((x) => x[1] > .12)")
    line(not w, "rest", "every stop is settled" if not w else "; ".join(f"at {T} the scene is still moving (by {d:.2f}): finish the action earlier or move the stop later" for T, d in w))


def motion(t: Tab, end: float, allow: list[float]) -> None:
    fps, n, d = 60, int(end * 60) + 1, []
    for a in range(0, n, 240):
        d += t.ev("(() => { const r = []; let p = __grab(%f, %f).slice(); for (let i = %d; i < %d; i++) { const q = __grab(i / 60, 5 + i / 60).slice(); r.push(__diff(p, q)); p = q; } return r; })()" % (max(0, a - 1) / fps, 5 + max(0, a - 1) / fps, a, min(n, a + 240)))
    found = []
    for i in range(1, n):
        near = d[max(1, i - 4):i] + d[i + 1:i + 5]
        usual = statistics.median(near) if near else 0
        if d[i] > .5 + 2.6 * usual and not any(abs(i / fps - x) < .15 for x in allow):
            found.append((i / fps, d[i], usual))
    line(not found, "motion", f"{n} frames, no jumps" if not found else "; ".join(f"{T:.2f} s changes by {x:.1f} while its neighbours change by {u:.1f}" for T, x, u in found[:12]))


def kept(where: str, url: str, asked: bool) -> None:
    site = Path(where)
    found = [] if where.startswith("http") else sorted((site / "kept").glob("stop-*.png")) or sorted((site.resolve().parent / "kept").glob("stop-*.png"))
    if not found:
        return skip("kept", "nothing remembered yet: capture.py keep <project> <stop> after a stop is accepted") if asked else None
    with Tab("world-kept") as t:
        t.size(1600, 900)
        t.open(url + "?cap=1&dpr=1")
        worst: dict[int, int] = {}
        for p in found:
            stop, A = re.fullmatch(r"stop-(\d+)-([\d.]+)", p.stem).groups()
            n = t.ev("""(async () => { const c = document.querySelector('canvas'), read = (x) => { const s = document.createElement('canvas'); s.width = c.width; s.height = c.height; const g = s.getContext('2d'); g.drawImage(x, 0, 0); return g.getImageData(0, 0, s.width, s.height).data; };
              const was = new Image(); was.src = 'data:image/png;base64,%s'; await was.decode(); if (was.width !== c.width) return -1;
              __world.draw(__world.stops[%d], %s); const a = read(was), b = read(c); let n = 0; for (let i = 0; i < a.length; i += 4) if (Math.max(Math.abs(a[i] - b[i]), Math.abs(a[i + 1] - b[i + 1]), Math.abs(a[i + 2] - b[i + 2])) > 8) n++; return n; })()""" % (base64.b64encode(p.read_bytes()).decode(), int(stop), A))
            worst[int(stop)] = max(worst.get(int(stop), 0), n) if n >= 0 else 1 << 30
        for stop, n in worst.items():
            line(n < 100, f"kept, stop {stop}", "as it was accepted" if n < 100 else "taken at another size, remember it again" if n == 1 << 30 else f"{n} of 1440000 pixels look different from the accepted picture. Meant it? capture.py keep again")


def arrive(t: Tab, limit: float = 90) -> bool:
    t0 = time.time()
    while time.time() - t0 < limit:
        if t.ev("__world.load().all"):
            return True
        time.sleep(.1)
    return False


def load(url: str) -> None:
    for name, (down, wait) in NETS.items():
        with Tab("world-load") as t:
            t.size(1280, 720)
            t("Network.setCacheDisabled", cacheDisabled=True)
            if down:
                t("Network.emulateNetworkConditions", offline=False, latency=wait, downloadThroughput=down / 8, uploadThroughput=down / 16)
            got = "+(performance.getEntriesByType('resource').reduce((s, r) => s + (r.encodedBodySize || r.transferSize), 0) / 1048576).toFixed(2)"
            s = t.open(url)
            mb, t0 = t.ev(got), time.time()
            whole = arrive(t)
            limit = {"normal": 3, "slow 1.6 Mbit/s": 6}.get(name, 20)
            line(s < limit and whole, f"load, {name}", f"first frame {s:.1f} s ({mb} MB), everything {s + time.time() - t0:.1f} s ({t.ev(got)} MB)")


def touch(url: str) -> None:
    with Tab("world-touch") as t:
        t("Emulation.setTouchEmulationEnabled", enabled=True, maxTouchPoints=5)
        t.size(390, 844, 3, True)
        t.open(url)
        state = lambda: json.loads(t.ev("JSON.stringify({ ...__world.state(), turn: getComputedStyle(document.getElementById('turn')).display !== 'none', w: document.querySelector('canvas').clientWidth })"))

        def tap(x: int, to: int | None = None) -> dict:
            t("Input.dispatchTouchEvent", type="touchStart", touchPoints=[{"x": x, "y": 200}])
            if to:
                t("Input.dispatchTouchEvent", type="touchMove", touchPoints=[{"x": to, "y": 200}])
            t("Input.dispatchTouchEvent", type="touchEnd", touchPoints=[])
            time.sleep(.6)
            return state()

        line(state()["turn"], "touch, upright phone asks to be turned")
        line(tap(300)["idx"] == 0, "touch, a tap on the upright phone does nothing")
        t.size(844, 390, 3, True)
        time.sleep(.6)
        s = state()
        line(not s["turn"] and s["w"] == 844, "touch, sideways the show takes the whole screen", f"{s['w']} of 844")
        arrive(t)
        if t.ev("__world.stops.length") < 2:
            return skip("touch, forward and back", "one stop, nowhere to go")
        line(tap(700)["idx"] == 1, "touch, right half goes forward")
        line(tap(100)["idx"] == 0, "touch, left half goes back")
        line(tap(700, 560)["idx"] == 0, "touch, a swipe is not a tap")


def main() -> None:
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("where")
    a.add_argument("--only", default="")
    a.add_argument("--allow", default="")
    o = a.parse_args()
    url, only = address(o.where), (o.only or "same,rest,motion,kept,speed,load,touch").split(",")
    if {"same", "rest", "motion"} & set(only):
        with Tab("world-check") as t:
            t.size(640, 360)
            t.open(url + "?cap=1&dpr=1")
            t.ev(FRAME)
            end = t.ev("Math.max(...__world.stops)")
            if "same" in only:
                same(t, end)
            one = not end
            if "rest" in only:
                skip("rest", "one stop, no flights yet") if one else rest(t)
            if "motion" in only:
                skip("motion", "one stop, no flights yet") if one else motion(t, end, [float(x) for x in o.allow.split(",") if x])
            line(not t.log, "console", "; ".join(dict.fromkeys(t.log)) or "clean")
    if "kept" in only:
        kept(o.where, url, bool(o.only))
    if "speed" in only:
        speed(url)
    if "load" in only:
        load(url)
    if "touch" in only:
        touch(url)
    sys.exit(bool(bad))


main()
