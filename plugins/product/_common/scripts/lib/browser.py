#!/usr/bin/env python3
"""Drive a browser installed on this computer, where no browser is connected.

    python3 browser.py steps.json                  the steps from a file ("-" reads them from the input)
    python3 browser.py steps.json --window         with a window, so that a person can sign in or watch
    python3 browser.py steps.json --browser PATH   another browser of the Chromium family

It starts the browser with an empty profile of its own, goes through the steps in order, prints one line
of JSON per step and closes it. Nothing is installed: it talks to the browser over a pipe, so no port is
opened either. A step that fails ends the run with exit 1, and the lines before it stand.

The steps, a list. Each has one of these keys:

    {"open": "http://127.0.0.1:8000/page.html"}     goes there and waits for the page
    {"size": [1440, 900]}                            the size of the page's area
    {"click": "#save"}   {"click": "text=Save"}      a real press, in the middle of the first visible match
    {"type": "Blue scarf"}   {"key": "Enter"}        into whatever has the focus
    {"wait": "document.title === 'Done'", "seconds": 60}     until it is true, 10 seconds unless said
    {"pause": 1.5}                                   seconds, so that something can be read in a recording
    {"eval": "document.title"}                       prints the value
    {"run": "/path/script.js"}                       a whole file, prints its value
    {"record": "a.gif"} … {"stop": true}             everything between, as a moving picture: "width" 960 unless
                                                     said. The steps are slowed so that a person can follow,
                                                     and a ring shows where it was pressed
    {"shot": "a.png"}   with "of": "#card" for one part, or "full": true for the whole page

Errors of the page's console are printed as they come, and a dialog the browser puts up is printed and
closed. {"dialogs": "dismiss"} says no to the ones that follow; they are accepted unless said.
"""
import argparse
import base64
import json
import os
import select
import shutil
import subprocess
import sys
import tempfile
import time

PLACES = [
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    "/Applications/Brave Browser.app/Contents/MacOS/Brave Browser",
]
NAMES = ["google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "microsoft-edge", "brave-browser"]
KEYS = {"Enter": (13, "\r"), "Tab": (9, ""), "Escape": (27, ""), "Backspace": (8, ""), "Delete": (46, ""), "Space": (32, " "),
        "ArrowLeft": (37, ""), "ArrowUp": (38, ""), "ArrowRight": (39, ""), "ArrowDown": (40, ""), "Home": (36, ""), "End": (35, "")}

FIND = """((q) => {
  const seen = (e) => { const r = e.getBoundingClientRect(); return r.width > 0 && r.height > 0 && getComputedStyle(e).visibility !== 'hidden'; };
  let all;
  if (q.startsWith('text=')) {
    const t = q.slice(5).trim(), own = (e) => (e.innerText || e.value || '').trim() === t;
    all = [...document.querySelectorAll('button, a, label, summary, input, option, [role], [onclick], [tabindex]')].filter(own);
    if (!all.some(seen)) all = [...document.querySelectorAll('body *')].filter((e) => own(e) && !e.children.length);
  } else all = [...document.querySelectorAll(q)];
  const e = all.find(seen);
  if (!e) return null;
  e.scrollIntoView({ block: 'center', inline: 'center', behavior: 'instant' });
  const r = e.getBoundingClientRect();
  return { x: r.x, y: r.y, w: r.width, h: r.height, sx: scrollX, sy: scrollY, matches: all.filter(seen).length };
})"""


HERE = os.path.dirname(os.path.abspath(__file__))


class Failed(Exception):
    pass


def say(**line):
    print(json.dumps(line, ensure_ascii=False), flush=True)


class Browser:
    def __init__(self, path, window):
        self.profile = tempfile.mkdtemp(prefix="browser-")
        r_in, self.w = os.pipe()
        self.r, w_out = os.pipe()
        flags = ["--remote-debugging-pipe", f"--user-data-dir={self.profile}", "--no-first-run", "--no-default-browser-check",
                 # an empty profile has nothing to keep, and asking the Mac's keychain can put a window in front of the person
                 "--use-mock-keychain", "--window-size=1440,900"] + ([] if window else ["--headless", "--hide-scrollbars"]) + ["about:blank"]
        self.proc = subprocess.Popen(["bash", "-c", f'exec "$0" "$@" 3<&{r_in} 4>&{w_out}', path] + flags,
                                     pass_fds=(r_in, w_out), stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        os.close(r_in)
        os.close(w_out)
        self.buf, self.n, self.session, self.events, self.accept = b"", 0, None, [], True
        self.film = None

    def _read(self, until):
        while b"\0" not in self.buf:
            left = until - time.time()
            if left <= 0 or not select.select([self.r], [], [], left)[0]:
                return None
            got = os.read(self.r, 1 << 20)
            if not got:
                raise Failed("the browser closed")
            self.buf += got
        one, self.buf = self.buf.split(b"\0", 1)
        return json.loads(one)

    def _heard(self, m):
        kind, p = m.get("method"), m.get("params", {})
        if kind == "Runtime.exceptionThrown":
            d = p["exceptionDetails"]
            say(console="error", text=(d.get("exception") or {}).get("description") or d.get("text"))
        elif kind == "Runtime.consoleAPICalled" and p.get("type") == "error":
            say(console="error", text=" ".join(str(a.get("value", a.get("description", ""))) for a in p["args"]))
        elif kind == "Log.entryAdded" and p["entry"]["level"] == "error" and not p["entry"].get("url", "").endswith("/favicon.ico"):
            say(console="error", text=p["entry"]["text"], url=p["entry"].get("url"))
        elif kind == "Page.javascriptDialogOpening":
            say(dialog=p["type"], text=p["message"], closed="accepted" if self.accept else "dismissed")
            self.send("Page.handleJavaScriptDialog", accept=self.accept)
        elif kind == "Page.screencastFrame":
            self.send("Page.screencastFrameAck", sessionId=p["sessionId"])
            if self.film:
                self.film["frames"].append((time.time(), p["data"]))
        else:
            self.events.append(kind)

    def send(self, method, **params):
        self.n += 1
        m = {"id": self.n, "method": method, "params": params}
        if self.session:
            m["sessionId"] = self.session
        os.write(self.w, json.dumps(m).encode() + b"\0")
        return self.n

    def call(self, method, seconds=30, **params):
        me, until = self.send(method, **params), time.time() + seconds
        while True:
            m = self._read(until)
            if m is None:
                raise Failed(f"no answer to {method} in {seconds} seconds")
            if m.get("id") == me:
                if "error" in m:
                    raise Failed(m["error"]["message"])
                return m["result"]
            if "method" in m:
                self._heard(m)

    def rest(self, seconds):
        until = time.time() + seconds
        while True:
            m = self._read(until)
            if m is None:
                return
            if "method" in m:
                self._heard(m)

    def start(self):
        pages = [t for t in self.call("Target.getTargets")["targetInfos"] if t["type"] == "page"]
        target = pages[0]["targetId"] if pages else self.call("Target.createTarget", url="about:blank")["targetId"]
        self.session = self.call("Target.attachToTarget", targetId=target, flatten=True)["sessionId"]
        for d in ("Page", "Runtime", "Log"):
            self.call(d + ".enable")

    def value(self, js, seconds=30):
        r = self.call("Runtime.evaluate", seconds, expression=js, returnByValue=True, awaitPromise=True, userGesture=True)
        if "exceptionDetails" in r:
            d = r["exceptionDetails"]
            raise Failed((d.get("exception") or {}).get("description") or d.get("text"))
        return r["result"].get("value")

    def find(self, q):
        at = self.value(f"{FIND}({json.dumps(q)})")
        if not at:
            raise Failed(f"nothing visible matches {q}")
        return at

    def press(self, x, y):
        if self.film:
            w, h = self.value("[innerWidth, innerHeight]")
            self.film["presses"].append((time.time(), x / w, y / h))
            self.rest(0.35)

    def record(self, s):
        if self.film:
            raise Failed("it is recording already")
        self.film = {"to": s["record"], "width": s.get("width", 960), "frames": [], "presses": []}
        self.call("Page.startScreencast", format="png", everyNthFrame=1)
        self.rest(0.8)
        return {}

    def stop(self):
        if not self.film:
            raise Failed("nothing is being recorded")
        self.rest(1)
        self.call("Page.stopScreencast")
        end, film, self.film = time.time() + 1, self.film, None
        frames = []
        for at, data in film["frames"]:              # closer together than an eye can follow: the later one stays
            if frames and at - frames[-1][0] < 0.08:
                frames[-1] = (frames[-1][0], data)
            elif not frames or frames[-1][1] != data:
                frames.append((at, data))
        if not frames:
            raise Failed("the page gave no picture")
        # The first pictures after a `size` can still have the window's old one: the last has the right one
        shape = lambda data: base64.b64decode(data[:32])[16:24]
        frames = [f for f in frames if shape(f[1]) == shape(frames[-1][1])]
        plain = list(frames)
        for at, x, y in film["presses"]:             # the ring stands for 0.35 seconds, as a picture of its own
            under = [f for f in plain if f[0] <= at] or plain[:1]
            frames.append((at, under[-1][1]))
        frames.sort(key=lambda f: f[0])
        page = self.session
        self.session = None
        blank = self.call("Target.createTarget", url="about:blank")["targetId"]
        self.session = self.call("Target.attachToTarget", targetId=blank, flatten=True)["sessionId"]
        try:
            with open(os.path.join(HERE, "gif-encode.js"), encoding="utf-8") as f:
                self.value(f.read())
            for i, (at, data) in enumerate(frames):
                ms = ((frames[i + 1][0] if i + 1 < len(frames) else end) - at) * 1000
                rings = [{"x": x, "y": y} for t, x, y in film["presses"] if t <= at < t + 0.35]
                self.value(f"gif.add({json.dumps(data)}, {ms}, {json.dumps(rings)})")
            made = base64.b64decode(self.value(f"gif.done({int(film['width'])})", 120))
        finally:
            self.session = None
            self.call("Target.closeTarget", targetId=blank)
            self.session = page
        with open(film["to"], "wb") as f:
            f.write(made)
        return {"file": film["to"], "bytes": len(made), "frames": len(frames), "seconds": round(end - frames[0][0], 1)}

    def step(self, s):
        if "record" in s:
            return self.record(s)
        if "stop" in s:
            return self.stop()
        if "open" in s:
            self.events.clear()
            r = self.call("Page.navigate", url=s["open"])
            if r.get("errorText"):
                raise Failed(f"{s['open']}: {r['errorText']}")
            until = time.time() + 30
            while "loaderId" in r and "Page.loadEventFired" not in self.events and time.time() < until:
                self.rest(0.05)
            return {"title": self.value("document.title")}
        if "size" in s:
            if self.film:
                raise Failed("the size cannot change while it is recording: say it before `record`")
            w, h = s["size"]
            self.call("Emulation.setDeviceMetricsOverride", width=w, height=h, deviceScaleFactor=1, mobile=False)
            return {}
        if "pause" in s:
            self.rest(s["pause"])
            return {}
        if "click" in s:
            at = self.find(s["click"])
            x, y = at["x"] + at["w"] / 2, at["y"] + at["h"] / 2
            self.call("Input.dispatchMouseEvent", type="mouseMoved", x=x, y=y)
            self.press(x, y)
            for kind in ("mousePressed", "mouseReleased"):
                self.call("Input.dispatchMouseEvent", type=kind, x=x, y=y, button="left", clickCount=1)
            self.rest(0.9 if self.film else 0.1)
            return {"matches": at["matches"]}
        if "type" in s:
            for ch in s["type"]:
                self.call("Input.dispatchKeyEvent", type="keyDown", text=ch, key=ch)
                self.call("Input.dispatchKeyEvent", type="keyUp", key=ch)
                if self.film:
                    self.rest(0.07)
            return {}
        if "key" in s:
            if s["key"] not in KEYS:
                raise Failed("key is one of: " + ", ".join(KEYS))
            code, text = KEYS[s["key"]]
            p = {"key": " " if s["key"] == "Space" else s["key"], "code": s["key"], "windowsVirtualKeyCode": code}
            self.call("Input.dispatchKeyEvent", type="keyDown" if text else "rawKeyDown", **p, **({"text": text} if text else {}))
            self.call("Input.dispatchKeyEvent", type="keyUp", **p)
            self.rest(0.9 if self.film else 0.1)
            return {}
        if "wait" in s:
            until = time.time() + s.get("seconds", 10)
            while not self.value(f"!!({s['wait']})"):
                if time.time() > until:
                    raise Failed("still not true")
                self.rest(0.1)
            return {}
        if "eval" in s:
            return {"value": self.value(s["eval"])}
        if "run" in s:
            with open(s["run"], encoding="utf-8") as f:
                return {"value": self.value(f.read())}
        if "dialogs" in s:
            self.accept = s["dialogs"] != "dismiss"
            return {}
        if "shot" in s:
            clip = {}
            if s.get("of"):
                a = self.find(s["of"])
                clip = {"clip": {"x": a["x"] + a["sx"], "y": a["y"] + a["sy"], "width": a["w"], "height": a["h"], "scale": 1}}
            elif s.get("full"):
                w, h = self.value("[document.documentElement.scrollWidth, document.documentElement.scrollHeight]")
                clip = {"clip": {"x": 0, "y": 0, "width": w, "height": h, "scale": 1}}
            data = base64.b64decode(self.call("Page.captureScreenshot", format="png", captureBeyondViewport=bool(clip), **clip)["data"])
            with open(s["shot"], "wb") as f:
                f.write(data)
            return {"bytes": len(data)}
        raise Failed("not a step: " + json.dumps(s))

    def close(self):
        try:
            self.session = None
            self.send("Browser.close")
            self.proc.wait(5)
        except (OSError, subprocess.TimeoutExpired):
            self.proc.kill()
            self.proc.wait()
        shutil.rmtree(self.profile, ignore_errors=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("steps")
    ap.add_argument("--window", action="store_true")
    ap.add_argument("--browser")
    a = ap.parse_args()
    try:
        steps = json.load(sys.stdin if a.steps == "-" else open(a.steps, encoding="utf-8"))
    except (OSError, ValueError) as e:
        sys.exit(f"the steps cannot be read: {e}")
    if not isinstance(steps, list) or not all(isinstance(s, dict) for s in steps):
        sys.exit("the steps are a list of objects")
    path = a.browser or next((p for p in PLACES if os.path.exists(p)), None) or next(filter(None, map(shutil.which, NAMES)), None)
    if not path or not (os.path.exists(path) or shutil.which(path)):
        print("no browser of the Chromium family was found on this computer", file=sys.stderr)
        sys.exit(3)
    b = Browser(path, a.window)
    try:
        b.start()
        for i, s in enumerate(steps, 1):
            try:
                say(step=i, ok=True, **s, **b.step(s))
            except Failed as e:
                say(step=i, ok=False, **s, why=str(e))
                sys.exit(1)
        if b.film:
            sys.exit("a recording was started and never stopped: no file was made")
    except (Failed, OSError) as e:
        sys.exit(f"the browser did not start: {e}")
    finally:
        b.close()


if __name__ == "__main__":
    main()
