#!/usr/bin/env python3
"""Baut Theme und Plugin als ZIP und installiert sie über die BW WP Bridge (ab 1.10).

    python3 scripts/wp_deploy.py --site permamindacademy build     # ZIPs bauen (Theme, Plugin inkl. Admin-App)
    python3 scripts/wp_deploy.py --site permamindacademy install   # ZIPs installieren und aktivieren (überschreibt)
    python3 scripts/wp_deploy.py --site permamindacademy all       # beides

Website-Inhalte (Seiten, Kopf- und Fußzeile, Bilder, SEO, Cookie-Hinweis) werden nicht von hier übertragen,
sondern live über die Bridge geändert und in docs/AENDERUNGEN.md protokolliert.
Zugangsdaten aus Umgebungsvariablen (nie ins Repo): WP_<SITE>_URL, WP_<SITE>_USER, WP_<SITE>_APP_PASSWORD,
WP_<SITE>_BRIDGE_KEY.
"""
import argparse
import base64
import json
import os
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
THEME = ROOT / "wordpress/themes/perma-mind"
PLUGIN = ROOT / "wordpress/plugins/bw-perma-forms"


class Site:
    def __init__(self, name):
        p = f"WP_{name.upper()}_"
        try:
            self.url = os.environ[p + "URL"].rstrip("/")
            auth = os.environ[p + "USER"] + ":" + os.environ[p + "APP_PASSWORD"]
        except KeyError as e:
            sys.exit(f"Umgebungsvariable fehlt: {e}")
        self.headers = {"Authorization": "Basic " + base64.b64encode(auth.encode()).decode(), "Content-Type": "application/json"}
        if os.environ.get(p + "BRIDGE_KEY"):
            self.headers["X-BW-Bridge-Key"] = os.environ[p + "BRIDGE_KEY"]

    def call(self, method, route, body=None, query=None):
        q = {"rest_route": "/" + route}
        q.update(query or {})
        req = urllib.request.Request(self.url + "/?" + urllib.parse.urlencode(q), method=method, headers=self.headers,
                                     data=None if body is None else json.dumps(body).encode())
        for attempt in range(4):
            try:
                with urllib.request.urlopen(req, timeout=300) as r:
                    return json.loads(r.read() or b"null")
            except urllib.error.HTTPError as e:
                sys.exit(f"{method} {route}: HTTP {e.code} {e.read()[:400].decode(errors='replace')}")
            except urllib.error.URLError as e:  # Verbindung abgebrochen: kurz warten, erneut versuchen
                if attempt == 3:
                    sys.exit(f"{method} {route}: {e.reason}")
                time.sleep(2 * (attempt + 1))


def zip_dir(src: Path, prefix: str, out: Path, skip=()):
    out.parent.mkdir(exist_ok=True)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(src.rglob("*")):
            rel = f.relative_to(src).as_posix()
            if f.is_file() and not any(rel.startswith(s) for s in skip):
                z.write(f, f"{prefix}/{rel}")
    print(f"{out.relative_to(ROOT)} ({out.stat().st_size // 1024} KB)")


def build():
    subprocess.run([sys.executable, str(ROOT / "scripts/build_theme.py")], check=True)
    subprocess.run(["npm", "run", "build"], cwd=PLUGIN, check=True, stdout=subprocess.DEVNULL)
    subprocess.run([sys.executable, str(PLUGIN / "scripts/build-i18n.py")], check=True)
    if not (PLUGIN / "free/build/admin.js").exists():
        sys.exit("Admin-App fehlt (npm install && npm run build in wordpress/plugins/bw-perma-forms)")
    zip_dir(THEME, "perma-mind", DIST / "perma-mind.zip")
    zip_dir(PLUGIN / "free", "bw-perma-forms", DIST / "bw-perma-forms.zip")


def install(site: Site):
    for kind, file in (("themes", "perma-mind.zip"), ("plugins", "bw-perma-forms.zip")):
        data = base64.b64encode((DIST / file).read_bytes()).decode()
        r = site.call("POST", f"bw-bridge/v1/{kind}/install", {"zip_base64": data, "activate": True, "overwrite": True})
        print(f"{kind}: {r.get('stylesheet') or r.get('plugin')} {r.get('version')} aktiv={r.get('active')}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--site", default="permamindacademy")
    ap.add_argument("step", choices=["build", "install", "all"])
    a = ap.parse_args()
    if a.step in ("build", "all"):
        build()
    if a.step in ("install", "all"):
        install(Site(a.site))
