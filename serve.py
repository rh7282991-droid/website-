#!/usr/bin/env python3
"""Static site server + tiny CMS API.

GET  /api/content  -> current content JSON
POST /api/save     -> write data/content.json and rebuild every static page
POST /api/reset    -> restore the built-in defaults and rebuild
"""
import http.server
import json
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(ROOT, "data", "content.json")
try:
    import importlib as _il
    ALLOWED = set(_il.import_module("build").default_content().keys())
except Exception:
    ALLOWED = {"settings", "counters", "eyebrow", "people", "office_staff",
               "notices", "news", "events", "links", "forms", "pages", "gallery",
               "hero", "disciplines", "speeches", "payment", "social"}


class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=ROOT, **kwargs)

    def log_message(self, fmt, *args):
        pass

    def end_headers(self):
        path = self.path.split("?")[0].lower()
        if path.endswith((".html", ".css", ".js", "/")):
            self.send_header("Cache-Control", "no-cache, must-revalidate")
            self.send_header("Pragma", "no-cache")
            self.send_header("Expires", "0")
        super().end_headers()

    def _json(self, payload, code=200):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path.split("?")[0] == "/api/content":
            try:
                with open(DATA, encoding="utf-8") as f:
                    data = json.load(f)
            except Exception:
                data = {}
            try:
                # merge freshly added default keys (hero, speeches, social, …)
                import importlib
                b = importlib.import_module("build")
                base = b.default_content()
                base.update(data)
                data = base
            except Exception:
                pass
            return self._json(data)
        return super().do_GET()

    def _upload(self):
        """Accept {name, data(base64 data-URL or base64)} and store under assets/img/uploads."""
        try:
            import base64, re as _re, time as _time
            length = int(self.headers.get("Content-Length") or 0)
            if length > 12 * 1024 * 1024:
                return self._json({"ok": False, "error": "file too large (max 8 MB)"}, 400)
            raw = self.rfile.read(length).decode("utf-8")
            payload = json.loads(raw)
            name = str(payload.get("name") or "upload")
            data = str(payload.get("data") or "")
            m = _re.match(r"data:image/(png|jpe?g|webp|gif|svg\+xml);base64,(.*)$", data, _re.S)
            b64 = m.group(2) if m else data.split(",", 1)[-1]
            blob = base64.b64decode(b64)
            ext = (os.path.splitext(name)[1] or ".jpg").lower().lstrip(".")
            if ext in ("jpeg",): ext = "jpg"
            if ext not in ("png", "jpg", "webp", "gif", "svg"):
                ext = "jpg"
            stem = _re.sub(r"[^a-z0-9]+", "-", os.path.splitext(name)[0].lower()).strip("-")[:40] or "image"
            fname = f"{stem}-{int(_time.time())}.{ext}"
            folder = os.path.join(ROOT, "assets", "img", "uploads")
            os.makedirs(folder, exist_ok=True)
            with open(os.path.join(folder, fname), "wb") as f:
                f.write(blob)
            return self._json({"ok": True, "path": "uploads/" + fname, "size": len(blob)})
        except Exception as exc:
            return self._json({"ok": False, "error": str(exc)}, 400)

    def do_POST(self):
        path = self.path.split("?")[0]
        if path == "/api/upload":
            return self._upload()
        if path not in ("/api/save", "/api/reset"):
            return self._json({"ok": False, "error": "not found"}, 404)
        try:
            length = int(self.headers.get("Content-Length") or 0)
            raw = self.rfile.read(length) if length else b"{}"
            if path == "/api/save":
                data = json.loads(raw.decode("utf-8"))
                if not isinstance(data, dict):
                    raise ValueError("payload must be an object")
                unknown = set(data) - ALLOWED
                if unknown:
                    raise ValueError("unknown keys: %s" % ", ".join(sorted(unknown)))
                os.makedirs(os.path.dirname(DATA), exist_ok=True)
                with open(DATA, "w", encoding="utf-8") as f:
                    json.dump(data, f, indent=1, ensure_ascii=False)
            else:
                if os.path.exists(DATA):
                    os.remove(DATA)
            proc = subprocess.run([sys.executable, "build.py"], cwd=ROOT,
                                  capture_output=True, text=True, timeout=120)
            if proc.returncode != 0:
                return self._json({"ok": False, "error": proc.stderr[-800:]}, 500)
            return self._json({"ok": True, "rebuilt": True})
        except Exception as exc:
            return self._json({"ok": False, "error": str(exc)}, 400)


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else int(os.environ.get("PORT", "8017"))
    host = os.environ.get("HOST", "127.0.0.1")
    print(f"serving on http://{host}:{port}")
    http.server.ThreadingHTTPServer((host, port), Handler).serve_forever()
