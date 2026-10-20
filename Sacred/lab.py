#!/usr/bin/env python3
"""Sacred: 25 local, stdlib-only platform-internals learning labs.

This is NOT a secure multi-tenant cloud platform. Run on a disposable machine
and bind the optional HTTP demonstration only to 127.0.0.1.
"""
import argparse
import hashlib
import hmac
import json
import os
import secrets
import shutil
import sqlite3
import sys
import tempfile
import time
from contextlib import contextmanager
from http.server import BaseHTTPRequestHandler, SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

BASE = Path(__file__).resolve().parent
IDS = [f"SAC{i:02d}" for i in range(1, 26)]
NAMES = [
    "Static web hosting", "DNS resolver", "Reverse proxy", "TLS certificate operations",
    "Shared hosting control panel", "Vercel-style deployments", "Serverless functions",
    "CDN caching", "Managed SQL databases", "Kafka event streams", "Redis-style key-value cache",
    "Backup and restore", "Model hub", "Model demo Spaces", "Inference endpoint",
    "Dataset hub", "Container registry metadata", "Supabase-style backend",
    "Neon-style database branching", "Cloudinary-style media assets", "GitHub-style CI",
    "Authentication token lifecycle", "Email sandbox", "Monitoring and logs",
    "Integrated mini cloud"
]


def put(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    if isinstance(value, (dict, list)):
        path.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    else:
        path.write_text(str(value), encoding="utf-8")


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


@contextmanager
def sql(path):
    db = sqlite3.connect(path)
    try:
        yield db
        db.commit()
    except BaseException:
        db.rollback()
        raise
    finally:
        db.close()


def toy_predict(text):
    """Fixed rules for learning HTTP serving; this is NOT trained ML."""
    words = text.lower().split()
    good = sum(w.strip(".,!?") in {"good", "helpful", "clear", "safe"} for w in words)
    bad = sum(w.strip(".,!?") in {"bad", "broken", "unclear", "unsafe"} for w in words)
    return {"label": "positive" if good > bad else ("negative" if bad > good else "neutral"),
            "scores": {"positive_words": good, "negative_words": bad}, "method": "fixed_rules_not_ml"}


def function(name, text):
    if name == "slug":
        return "-".join("".join(c.lower() if c.isalnum() else " " for c in text).split())
    if name == "count":
        return len(text.split())
    if name == "upper":
        return text.upper()
    raise ValueError("Only slug, count and upper are permitted")


def generate(lab, work):
    if lab not in IDS:
        raise ValueError("Unknown lab ID: " + lab)
    n = int(lab[-2:])
    w = work / lab
    w.mkdir(parents=True, exist_ok=True)
    if n == 1:
        put(w / "site/index.html", "<h1>Practice static host</h1><p>Served locally only.</p>\n")
    elif n == 2:
        put(w / "zones.json", {"www.practice.test": "127.0.0.1", "api.practice.test": "127.0.0.1"})
    elif n == 3:
        put(w / "routes.json", {"/app": "practice application", "/api": "practice API", "/": "practice homepage"})
    elif n == 4:
        put(w / "certificate_policy.json",
            {"hostname": "localhost", "kind": "self-signed-development-only",
             "real_certificate_generated": False, "warning": "Certificate inventory is not TLS."})
    elif n == 5:
        for tenant in ("alice", "bob"):
            put(w / "tenants" / tenant / "index.html", "<h1>" + tenant + " practice site</h1>\n")
        put(w / "accounts.json", [{"tenant": "alice", "quota_mb": 5}, {"tenant": "bob", "quota_mb": 5}])
    elif n == 6:
        put(w / "releases/v1/index.html", "<h1>Practice deployment v1</h1>\n")
        put(w / "releases/v2/index.html", "<h1>Practice deployment v2</h1>\n")
        put(w / "active.json", {"release": "v2"})
    elif n == 7:
        put(w / "functions.json", {"allowed": ["slug", "count", "upper"],
                                 "sample": function("slug", "First Test App")})
    elif n == 8:
        put(w / "origin.txt", "A practice public asset. No personal information.\n")
        put(w / "cache.json", {"origin_sha256": digest(w / "origin.txt"),
                              "expires_seconds": 60, "strategy": "cache_first_toy"})
    elif n == 9:
        with sql(w / "managed.db") as db:
            db.execute("CREATE TABLE IF NOT EXISTS notes (id INTEGER PRIMARY KEY, text TEXT NOT NULL)")
            db.execute("INSERT OR IGNORE INTO notes (id,text) VALUES (1,'hello database')")
    elif n == 10:
        with sql(w / "events.db") as db:
            db.execute("CREATE TABLE IF NOT EXISTS messages (offset INTEGER PRIMARY KEY, topic TEXT NOT NULL, payload TEXT NOT NULL)")
            db.execute("INSERT OR IGNORE INTO messages VALUES (0,'training','created')")
            db.execute("INSERT OR IGNORE INTO messages VALUES (1,'training','reviewed')")
    elif n == 11:
        with sql(w / "cache.db") as db:
            db.execute("CREATE TABLE IF NOT EXISTS kv (key TEXT PRIMARY KEY,value TEXT NOT NULL,expires INTEGER NOT NULL)")
            db.execute("INSERT OR REPLACE INTO kv VALUES ('banner','Practice Only',?)", (int(time.time()) + 3600,))
    elif n == 12:
        put(w / "source.txt", "An independent copy permits a recovery exercise.\n")
        shutil.copy2(w / "source.txt", w / "backup.txt")
        shutil.copy2(w / "backup.txt", w / "restored.txt")
        put(w / "restore.json", {"source_sha256": digest(w / "source.txt"),
                                "backup_sha256": digest(w / "backup.txt"),
                                "restored_sha256": digest(w / "restored.txt")})
    elif n == 13:
        put(w / "models/rev1/toy-model.json", {"weights": [1, -1], "license": "training_only"})
        put(w / "models/rev1/MODEL_CARD.md", "# Toy model\nNot a production trained model.\n")
        put(w / "model_registry.json", {"revision": "rev1", "artifact_sha256": digest(w / "models/rev1/toy-model.json")})
    elif n == 14:
        put(w / "site/index.html", '<!doctype html><title>Practice Space</title><h1>Mini Space</h1><form action="/predict"><label>Text <input name="text"></label><button>Check</button></form>\n')
        put(w / "space.json", {"runtime": "python_stdlib_http", "gpu": False, "public": False})
    elif n == 15:
        put(w / "inference.json", {"input": "good clear instructions", "output": toy_predict("good clear instructions")})
    elif n == 16:
        put(w / "datasets/rev1/practice.csv", "id,topic\n1,files\n2,typing\n3,files\n")
        put(w / "dataset_registry.json", {"revision": "rev1", "sha256": digest(w / "datasets/rev1/practice.csv"),
                                           "rows": 3, "contains_personal_data": False})
    elif n == 17:
        put(w / "registry.json", {"repository": "tutorial/example", "tag": "v1",
                                  "digest": "sha256:" + hashlib.sha256(b"fake-image-bytes").hexdigest(),
                                  "notice": "Manifest metadata only, not an OCI image registry"})
    elif n == 18:
        with sql(w / "backend.db") as db:
            db.execute("CREATE TABLE IF NOT EXISTS tasks(id INTEGER PRIMARY KEY, title TEXT NOT NULL)")
            db.execute("INSERT OR IGNORE INTO tasks VALUES (1,'Complete a sample lesson')")
        put(w / "backend.json", {"access": "loopback_demo_only", "rls_implemented": False})
    elif n == 19:
        with sql(w / "main.db") as db:
            db.execute("CREATE TABLE IF NOT EXISTS records(id INTEGER PRIMARY KEY, text TEXT)")
            db.execute("INSERT OR IGNORE INTO records VALUES (1,'before branching')")
        shutil.copy2(w / "main.db", w / "preview.db")
        with sql(w / "preview.db") as db:
            db.execute("INSERT OR IGNORE INTO records VALUES (2,'preview only')")
    elif n == 20:
        put(w / "media/sample.svg", '<svg xmlns="http://www.w3.org/2000/svg" width="64" height="64"><rect width="64" height="64" fill="#ddd"/><text x="4" y="30">Lab</text></svg>')
        put(w / "media.json", {"file": "media/sample.svg", "sha256": digest(w / "media/sample.svg"),
                                "real_image_transform": False})
    elif n == 21:
        put(w / "src/index.html", "<h1>CI build input</h1>\n")
        if "<h1>" not in (w / "src/index.html").read_text(encoding="utf-8"):
            raise RuntimeError("Build check failed")
        (w / "dist").mkdir(exist_ok=True)
        shutil.copy2(w / "src/index.html", w / "dist/index.html")
        put(w / "build.json", {"checks": ["html_heading", "artifact_exists"], "outcome": "success"})
    elif n == 22:
        secret = secrets.token_bytes(32)
        value = "demo-user|" + str(int(time.time()) + 3600)
        signature = hmac.new(secret, value.encode(), "sha256").hexdigest()
        put(w / "token.json", {"message": value, "signature": signature, "algorithm": "HMAC-SHA256",
                               "training_only": True})
        (w / "local-signing.key").write_bytes(secret)
    elif n == 23:
        put(w / "outbox/message.eml", "From: demo@practice.test\nTo: learner@practice.test\nSubject: Practice only\n\nNot sent to any mail server.\n")
        put(w / "mail.json", {"sent": False, "mode": "file_sink_only"})
    elif n == 24:
        put(w / "events.jsonl", '{"event":"page_view","duration_ms":12}\n{"event":"page_view","duration_ms":18}\n{"event":"error","duration_ms":5}\n')
        put(w / "metrics.txt", "sacred_requests_total 3\nsacred_errors_total 1\n")
    elif n == 25:
        put(w / "site/index.html", """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>Mini Cloud</title></head>
<body><h1>Sacred integrated mini cloud</h1>
<p>Local practice only; no login or private data.</p>
<button id="lessons">Load lesson</button> <button id="predict">Run toy predictor</button>
<pre id="output" aria-live="polite">Choose a test above.</pre>
<script>
const output = document.getElementById('output');
document.getElementById('lessons').addEventListener('click', async () => {
  try { const r = await fetch('/api/lessons'); output.textContent = JSON.stringify(await r.json(), null, 2); }
  catch (e) { output.textContent = 'Request failed: ' + String(e); }
});
document.getElementById('predict').addEventListener('click', async () => {
  try { const r = await fetch('/api/predict?text=good%20clear'); output.textContent = JSON.stringify(await r.json(), null, 2); }
  catch (e) { output.textContent = 'Request failed: ' + String(e); }
});
</script></body></html>
""")
        with sql(w / "app.db") as db:
            db.execute("CREATE TABLE IF NOT EXISTS lessons(id INTEGER PRIMARY KEY, name TEXT NOT NULL)")
            db.execute("INSERT OR IGNORE INTO lessons VALUES (1,'Find a file')")
        put(w / "deployment.json", {"release": "practice-v1", "model": toy_predict("clear good guide"),
                                     "db_backend": "sqlite", "https": False})
    artifacts = sorted(p for p in w.rglob("*") if p.is_file() and p.name != "manifest.json")
    put(w / "manifest.json", {"id": lab, "name": NAMES[n - 1],
                              "artifacts": {p.relative_to(w).as_posix(): digest(p) for p in artifacts},
                              "mode": "localhost_only_learning_demo", "production_ready": False})
    return w


def verify(lab, work):
    w = work / lab
    manifest = read(w / "manifest.json")
    assert manifest["id"] == lab
    assert manifest["production_ready"] is False
    for relative, expected in manifest["artifacts"].items():
        p = (w / relative).resolve()
        assert p.is_relative_to(w.resolve())
        assert p.is_file() and digest(p) == expected, relative
    n = int(lab[-2:])
    if n == 1:
        assert "Practice static host" in (w / "site/index.html").read_text()
    elif n == 2:
        assert read(w / "zones.json")["www.practice.test"] == "127.0.0.1"
    elif n == 3:
        assert read(w / "routes.json")["/app"] == "practice application"
    elif n == 4:
        assert read(w / "certificate_policy.json")["real_certificate_generated"] is False
    elif n == 5:
        assert len(list((w / "tenants").glob("*/index.html"))) == 2
    elif n == 6:
        assert read(w / "active.json")["release"] in {"v1", "v2"}
        assert (w / "releases" / read(w / "active.json")["release"] / "index.html").is_file()
    elif n == 7:
        assert function("count", "two words") == 2
    elif n == 8:
        assert read(w / "cache.json")["origin_sha256"] == digest(w / "origin.txt")
    elif n == 9:
        with sql(w / "managed.db") as db:
            assert db.execute("SELECT count(*) FROM notes").fetchone()[0] == 1
    elif n == 10:
        with sql(w / "events.db") as db:
            assert [r[0] for r in db.execute("SELECT offset FROM messages ORDER BY offset")] == [0, 1]
    elif n == 11:
        with sql(w / "cache.db") as db:
            assert db.execute("SELECT expires FROM kv WHERE key='banner'").fetchone()[0] > int(time.time())
    elif n == 12:
        assert digest(w / "source.txt") == digest(w / "restored.txt")
    elif n == 13:
        assert read(w / "model_registry.json")["artifact_sha256"] == digest(w / "models/rev1/toy-model.json")
    elif n == 14:
        assert "<form" in (w / "site/index.html").read_text()
    elif n == 15:
        assert read(w / "inference.json")["output"]["label"] == "positive"
    elif n == 16:
        assert read(w / "dataset_registry.json")["sha256"] == digest(w / "datasets/rev1/practice.csv")
    elif n == 17:
        assert read(w / "registry.json")["digest"].startswith("sha256:")
    elif n == 18:
        with sql(w / "backend.db") as db:
            assert db.execute("SELECT count(*) FROM tasks").fetchone()[0] == 1
        assert read(w / "backend.json")["rls_implemented"] is False
    elif n == 19:
        with sql(w / "main.db") as main, sql(w / "preview.db") as preview:
            assert main.execute("SELECT count(*) FROM records").fetchone()[0] == 1
            assert preview.execute("SELECT count(*) FROM records").fetchone()[0] == 2
    elif n == 20:
        assert read(w / "media.json")["sha256"] == digest(w / "media/sample.svg")
    elif n == 21:
        assert digest(w / "src/index.html") == digest(w / "dist/index.html")
    elif n == 22:
        token = read(w / "token.json")
        expected = hmac.new((w / "local-signing.key").read_bytes(), token["message"].encode(), "sha256").hexdigest()
        assert hmac.compare_digest(expected, token["signature"])
        assert int(token["message"].rsplit("|", 1)[1]) > time.time()
    elif n == 23:
        assert read(w / "mail.json")["sent"] is False
    elif n == 24:
        assert len((w / "events.jsonl").read_text().splitlines()) == 3
    elif n == 25:
        with sql(w / "app.db") as db:
            assert db.execute("SELECT name FROM lessons WHERE id=1").fetchone()[0] == "Find a file"
    return True


def serve(lab, work, port):
    w = work / lab
    if not (w / "manifest.json").exists():
        raise RuntimeError("First run: python Sacred/lab.py run " + lab)
    site = (w / "site")
    if lab == "SAC05":
        site = (w / "tenants")
    if lab == "SAC06":
        site = w / "releases" / read(w / "active.json")["release"]
    if lab == "SAC25":
        site = w / "site"
    if site.is_dir() and lab not in {"SAC14", "SAC25"}:
        class Handler(SimpleHTTPRequestHandler):
            def __init__(self, *args, **kwargs):
                super().__init__(*args, directory=str(site), **kwargs)
    else:
        class Handler(BaseHTTPRequestHandler):
            def do_GET(self):
                parsed = urlsplit(self.path)
                query = parse_qs(parsed.query)
                if parsed.path == "/health":
                    value = {"ok": True, "lab": lab}
                elif lab in {"SAC14", "SAC15", "SAC25"} and parsed.path in {"/predict", "/api/predict"}:
                    value = toy_predict(query.get("text", [""])[0])
                elif lab == "SAC07" and parsed.path.startswith("/api/"):
                    task = parsed.path.removeprefix("/api/")
                    try:
                        value = {"result": function(task, query.get("text", [""])[0])}
                    except ValueError:
                        self.send_error(404)
                        return
                elif lab == "SAC02" and parsed.path == "/lookup":
                    value = {"answer": read(w / "zones.json").get(query.get("name", [""])[0])}
                elif lab == "SAC03" and parsed.path.startswith("/app"):
                    value = {"route": "practice application"}
                elif lab == "SAC18" and parsed.path == "/api/tasks":
                    with sql(w / "backend.db") as db:
                        value = {"tasks": [{"id": a, "title": b} for a, b in db.execute("SELECT id,title FROM tasks")]}
                elif lab == "SAC25" and parsed.path == "/api/lessons":
                    with sql(w / "app.db") as db:
                        value = {"lessons": [{"id": a, "name": b} for a, b in db.execute("SELECT id,name FROM lessons")]}
                elif lab == "SAC08" and parsed.path == "/asset":
                    payload = (w / "origin.txt").read_bytes()
                    self.send_response(200)
                    self.send_header("Content-Type", "text/plain; charset=utf-8")
                    self.send_header("X-Sacred-Cache", "demo-only")
                    self.send_header("Content-Length", str(len(payload)))
                    self.end_headers()
                    self.wfile.write(payload)
                    return
                elif lab in {"SAC14", "SAC25"} and parsed.path == "/":
                    payload = (w / "site/index.html").read_bytes()
                    self.send_response(200)
                    self.send_header("Content-Type", "text/html; charset=utf-8")
                    self.send_header("Content-Length", str(len(payload)))
                    self.end_headers()
                    self.wfile.write(payload)
                    return
                else:
                    value = {"lab": lab, "title": NAMES[int(lab[-2:]) - 1], "health": "/health",
                             "note": "Local teaching demo; not an exposed cloud provider."}
                body = json.dumps(value).encode()
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)
            def log_message(self, format, *args):
                return
    server = ThreadingHTTPServer(("127.0.0.1", port), Handler)
    print(f"Local SACRED {lab} at http://127.0.0.1:{server.server_port} (Ctrl+C to stop)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped")
    finally:
        server.server_close()


def main():
    parser = argparse.ArgumentParser(description="25 offline mini-cloud training labs, Python standard library only")
    parser.add_argument("action", choices=["list", "run", "check", "serve", "lookup", "invoke", "rollback"])
    parser.add_argument("lab", nargs="?", default="--all")
    parser.add_argument("value", nargs="?")
    parser.add_argument("--port", type=int, default=8765)
    parser.add_argument("--workdir", default=str(BASE / "_work"))
    args = parser.parse_args()
    work = Path(args.workdir).resolve()
    if args.action == "list":
        for a, b in zip(IDS, NAMES):
            print(a, b)
        return
    if args.action == "check" and args.lab == "--all":
        with tempfile.TemporaryDirectory(prefix="sacred-check-") as tmp:
            for lab in IDS:
                generate(lab, Path(tmp))
                verify(lab, Path(tmp))
                print(lab, "PASS")
        print("25/25 local mini-cloud smoke checks passed")
        return
    if args.lab not in IDS:
        parser.error("Choose SAC01..SAC25 or 'check --all'")
    if args.action == "run":
        w = generate(args.lab, work)
        print("CREATED", w)
    elif args.action == "check":
        verify(args.lab, work)
        print(args.lab, "PASS (local artifact invariants, not cloud readiness)")
    elif args.action == "serve":
        if not 1024 <= args.port <= 65535:
            parser.error("Use a local unprivileged port between 1024 and 65535")
        serve(args.lab, work, args.port)
    elif args.action == "lookup":
        if args.lab != "SAC02" or not args.value:
            parser.error("Usage: lookup SAC02 www.practice.test")
        print(read(work / "SAC02/zones.json").get(args.value, "NOT FOUND"))
    elif args.action == "invoke":
        if args.lab != "SAC07" or not args.value:
            parser.error("Usage: invoke SAC07 slug")
        print(function(args.value, "My First Practice Function"))
    elif args.action == "rollback":
        if args.lab != "SAC06" or args.value not in {"v1", "v2"}:
            parser.error("Usage: rollback SAC06 v1")
        put(work / "SAC06/active.json", {"release": args.value})
        # Update the expected hash for the one deliberately changed pointer.
        mf = read(work / "SAC06/manifest.json")
        mf["artifacts"]["active.json"] = digest(work / "SAC06/active.json")
        put(work / "SAC06/manifest.json", mf)
        print("ACTIVE", args.value)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, AssertionError, sqlite3.Error) as exc:
        print("LAB ERROR:", str(exc), file=sys.stderr)
        sys.exit(1)
