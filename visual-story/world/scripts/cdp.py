"""One headless tab driven through the Chrome protocol: slow networks, real touches, console errors. Stdlib and agent-browser only."""
import base64, functools, gzip, http.server, json, os, signal, socket, struct, subprocess, sys, threading, time
from pathlib import Path
from urllib.parse import urlparse

signal.signal(signal.SIGTERM, lambda *_: sys.exit(143))      # a killed script still closes its browser


class Tab:
    def __init__(self, name: str):
        self.name, self.n, self.sid, self.log = f"{name}-{os.getpid()}", 0, None, []

    def _ab(self, *a: str) -> str:
        r = subprocess.run(["agent-browser", "--session", self.name, *a], capture_output=True, text=True)
        if r.returncode:
            raise RuntimeError(f"agent-browser {a[0]}: {r.stderr.strip() or r.stdout.strip()}")
        return r.stdout.strip()

    def __enter__(self) -> "Tab":
        try:
            self._ab("open", "about:blank")
            u = urlparse(self._ab("get", "cdp-url").splitlines()[-1])
            self.s = socket.create_connection((u.hostname, u.port), 30)
            self.s.settimeout(300)
            key = base64.b64encode(os.urandom(16)).decode()
            self.s.sendall(f"GET {u.path or '/'} HTTP/1.1\r\nHost: {u.hostname}:{u.port}\r\nUpgrade: websocket\r\nConnection: Upgrade\r\nSec-WebSocket-Key: {key}\r\nSec-WebSocket-Version: 13\r\n\r\n".encode())
            self.f = self.s.makefile("rb")
            if b"101" not in self.f.readline():
                raise RuntimeError("the browser refused the connection")
            while self.f.readline().strip():
                pass
            page = next(t for t in self("Target.getTargets")["targetInfos"] if t["type"] == "page")
            self.sid = self("Target.attachToTarget", targetId=page["targetId"], flatten=True)["sessionId"]
            self("Page.enable"); self("Runtime.enable"); self("Network.enable")
        except BaseException:
            self.__exit__()
            raise
        return self

    def __exit__(self, *_: object) -> None:
        subprocess.run(["agent-browser", "--session", self.name, "close"], capture_output=True)

    def _send(self, op: int, b: bytes) -> None:
        m, n = os.urandom(4), len(b)
        head = bytes([0x80 | op]) + (bytes([0x80 | n]) if n < 126 else bytes([0xFE]) + struct.pack(">H", n) if n < 65536 else bytes([0xFF]) + struct.pack(">Q", n))
        self.s.sendall(head + m + bytes(c ^ m[i & 3] for i, c in enumerate(b)))

    def _read(self) -> dict:
        data = b""
        while True:
            a, b = self.f.read(2)
            n = b & 127
            if n > 125:
                n = struct.unpack(">H" if n == 126 else ">Q", self.f.read(2 if n == 126 else 8))[0]
            body = self.f.read(n)
            if a & 15 == 9:
                self._send(10, body)
            elif a & 15 == 8:
                raise RuntimeError("the browser closed the connection")
            elif a & 15 < 3:
                data += body
                if a & 128:
                    return json.loads(data)

    def __call__(self, method: str, **params: object) -> dict:
        self.n += 1
        i, msg = self.n, {"id": self.n, "method": method, "params": params}
        if self.sid:
            msg["sessionId"] = self.sid
        self._send(1, json.dumps(msg).encode())
        while True:
            r = self._read()
            if r.get("id") == i:
                if "error" in r:
                    raise RuntimeError(f"{method}: {r['error']['message']}")
                return r["result"]
            p = r.get("params", {})
            if r.get("method") == "Runtime.exceptionThrown":
                d = p["exceptionDetails"]
                self.log.append("error: " + (d.get("exception", {}).get("description") or d["text"]).split("\n")[0])
            elif r.get("method") == "Runtime.consoleAPICalled" and p["type"] in ("error", "warning"):
                self.log.append(p["type"] + ": " + " ".join(str(x.get("value", x.get("description", ""))) for x in p["args"])[:300])

    def ev(self, js: str) -> object:
        r = self("Runtime.evaluate", expression=js, returnByValue=True, awaitPromise=True)
        if "exceptionDetails" in r:
            raise RuntimeError(r["exceptionDetails"].get("exception", {}).get("description", "script failed"))
        return r["result"].get("value")

    def size(self, w: int, h: int, scale: float = 1, phone: bool = False) -> None:
        turn = {"type": "portraitPrimary", "angle": 0} if h > w else {"type": "landscapePrimary", "angle": 90}
        self("Emulation.setDeviceMetricsOverride", width=w, height=h, deviceScaleFactor=scale, mobile=phone, **({"screenOrientation": turn} if phone else {}))

    def open(self, url: str, until: str = "!!(window.__world && __world.ready)", limit: float = 90) -> float:
        t0 = front = time.time()
        self("Page.bringToFront")                          # a hidden tab draws no frames, and the show would never open
        self("Page.navigate", url=url)
        while time.time() - t0 < limit:
            if time.time() - front > 2:
                front = time.time()
                self("Page.bringToFront")
            if self.ev(until):
                return time.time() - t0
            time.sleep(.05)
        said = self.ev("document.body ? document.body.innerText.trim().slice(0, 200) : ''")
        raise RuntimeError(f"the show did not open in {limit:.0f} s. Console: {self.log or 'empty'}. The page says: {said or 'nothing'}")


def serve(folder: str | Path, handler: type | None = None) -> str:
    """A local server on a free port that dies together with the script"""
    base = handler or http.server.SimpleHTTPRequestHandler

    class Quiet(base):  # type: ignore[valid-type, misc]
        def log_message(self, *a: object) -> None:
            pass

        def end_headers(self) -> None:
            self.send_header("Cache-Control", "no-store")
            super().end_headers()

        def do_GET(self) -> None:             # code goes compressed, as on any real hosting: otherwise the slow network test lies
            p = Path(self.translate_path(self.path))
            p = p / "index.html" if p.is_dir() else p
            if p.suffix not in (".js", ".html", ".css", ".json", ".svg") or not p.is_file():
                return super().do_GET()
            b = gzip.compress(p.read_bytes(), 6)
            self.send_response(200)
            self.send_header("Content-Type", self.guess_type(str(p)))
            self.send_header("Content-Encoding", "gzip")
            self.send_header("Content-Length", str(len(b)))
            self.end_headers()
            self.wfile.write(b)

    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=str(folder)))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return f"http://127.0.0.1:{srv.server_port}/"


def address(where: str, handler: type | None = None) -> str:
    if where.startswith("http"):
        return where
    if not (Path(where) / "index.html").exists():
        raise SystemExit(f"no index.html in {where}")
    return serve(where, handler)
