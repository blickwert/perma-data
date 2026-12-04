#!/usr/bin/env python3
"""Überträgt Theme, Plugin und Seiten auf eine WordPress-Installation mit BW WP Bridge (ab 1.10).

    python3 scripts/wp_deploy.py --site perma build      # ZIPs bauen (Theme, Plugin inkl. Admin-App)
    python3 scripts/wp_deploy.py --site perma install    # ZIPs installieren und aktivieren (überschreibt)
    python3 scripts/wp_deploy.py --site perma pages      # Seiten aus wordpress/content anlegen/aktualisieren, Startseite setzen
                                                         # (Bilder in die Mediathek; im Backend geänderte Seiten bleiben, außer --force)
    python3 scripts/wp_deploy.py --site perma seo        # Seitentitel und Meta-Beschreibungen für Yoast SEO setzen
    python3 scripts/wp_deploy.py --site perma cookies    # Cookie-Hinweis (CookieYes): Texte, Farben, Cookie-Liste
    python3 scripts/wp_deploy.py --site perma branding   # Website-Logo und Website-Icon (PNG aus wordpress/content/branding)
    python3 scripts/wp_deploy.py --site perma all

Zugangsdaten aus Umgebungsvariablen (nie ins Repo): WP_<SITE>_URL, WP_<SITE>_USER, WP_<SITE>_APP_PASSWORD,
WP_<SITE>_BRIDGE_KEY. Seiteninhalte enthalten {{home:/pfad}}; das Skript setzt die Adresse der Installation ein.
"""
import argparse
import base64
import hashlib
import html
import json
import os
import re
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
CONTENT = ROOT / "wordpress/content"
HASH_KEY = "_bw_deploy_hash"  # Prüfwert des zuletzt übertragenen Seiteninhalts (Post-Meta)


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


def content_hash(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def pages(site: Site, force: bool = False):
    """Seiten anlegen/aktualisieren. Eine Seite, die seit der letzten Übertragung im Backend geändert wurde
    (Inhalt passt nicht mehr zum gespeicherten Prüfwert), wird übersprungen, außer mit --force."""
    index = json.loads((CONTENT / "pages.json").read_text("utf-8"))["pages"]
    front = 0
    cache = {}
    for p in index:
        markup = (CONTENT / p["file"]).read_text("utf-8")
        markup = re.sub(r"\{\{home:([^}]*)\}\}", lambda m: site.url + m.group(1), markup)
        markup = media_images(site, markup, cache)
        markup = re.sub(r"\{\{asset:([^}]*)\}\}", lambda m: f"{site.url}/wp-content/themes/perma-mind/{m.group(1)}", markup)
        found = site.call("GET", "wp/v2/pages", query={"slug": p["slug"], "status": "publish,draft,private", "context": "edit", "_fields": "id,content"})
        body = {"title": p["title"], "slug": p["slug"], "content": markup, "status": "publish", "template": p["template"]}
        if found:
            pid = found[0]["id"]
            stored = site.call("GET", f"bw-bridge/v1/meta/{pid}", query={"keys": HASH_KEY})["meta"].get(HASH_KEY)
            if stored and stored != content_hash(found[0]["content"]["raw"]) and not force:
                print(f"{p['slug']:34} #{pid} im Backend geändert – übersprungen (--force überschreibt)")
                if p["front_page"]:
                    front = pid
                continue
            r = site.call("POST", f"wp/v2/pages/{pid}", body)
            state = "aktualisiert"
        else:
            r = site.call("POST", "wp/v2/pages", body)
            state = "angelegt"
        site.call("POST", f"bw-bridge/v1/meta/{r['id']}", {"set": {HASH_KEY: content_hash(r["content"]["raw"])}, "delete": [], "dry_run": False})
        print(f"{p['slug']:34} #{r['id']} {state}")
        if p["front_page"]:
            front = r["id"]
    if front:
        site.call("POST", "wp/v2/settings", {"show_on_front": "page", "page_on_front": front})
        print(f"Startseite: #{front}")


def seo(site: Site):
    """Seitentitel und Beschreibungen aus pages.json in die Felder von Yoast SEO schreiben."""
    for p in json.loads((CONTENT / "pages.json").read_text("utf-8"))["pages"]:
        found = site.call("GET", "wp/v2/pages", query={"slug": p["slug"], "_fields": "id"})
        if not found:
            print(f"{p['slug']:34} fehlt (zuerst 'pages')")
            continue
        site.call("POST", f"bw-bridge/v1/meta/{found[0]['id']}",
                  {"set": {"_yoast_wpseo_title": p["seo_title"], "_yoast_wpseo_metadesc": p["seo_description"]}})
        print(f"{p['slug']:34} {p['seo_title']}")


def cookies(site: Site):
    """CookieYes (ohne Konto, lokal) einrichten: Deutsch, Hinweis ohne Auswahl, Farben aus den Tokens, Cookie-Liste.

    Die Website setzt nur technisch notwendige Cookies. Daher: nur „Verstanden“ und „Details“, keine Ablehnen-Schaltfläche,
    keine Einwilligungsprotokolle, kein Symbol zum erneuten Öffnen, ungenutzte Kategorien ausgeblendet.
    """
    sys.path.insert(0, str(ROOT / "scripts"))
    import v2b_content as C
    t = C.COOKIES
    col = json.loads((ROOT / "tokens/tokens.v2.json").read_text("utf-8"))["color"]
    navy, white, mist, silver = col["navy"], col["white"], col["mist"], col["silver"]
    lang = "de"
    # CookieYes prüft bei Änderungen ein REST-Nonce (X-WP-Nonce) wie im Browser; die Bridge stellt es für Administratoren aus.
    try:
        site.headers["X-WP-Nonce"] = site.call("GET", "bw-bridge/v1/rest-nonce")["nonce"]
    except SystemExit:
        sys.exit("cookies: Bridge ohne Route rest-nonce – CookieYes lässt sich so nicht einstellen (Bridge aktualisieren).")
    link = '<a href="/datenschutz/#cookies">Datenschutzerklärung</a>'

    # Einstellungen: Sprache Deutsch, keine Einwilligungsprotokolle (es gibt nichts einzuwilligen)
    st = site.call("GET", "cky/v1/settings")
    st["languages"] = {"selected": [lang], "default": lang}
    st["consent_logs"] = {"status": False}
    site.call("POST", "cky/v1/settings", st)

    # Kategorien: Namen und Beschreibungen, ungenutzte ausblenden
    cats = {c["slug"]: c for c in site.call("GET", "cky/v1/cookies/categories")}
    for slug, (name, desc) in t["categories"].items():
        c = cats[slug]
        c.update({"name": {lang: name}, "description": {lang: f"<p>{desc}</p>"}, "visibility": slug == "necessary"})
        c.pop("cookie_list", None)
        site.call("POST", f"cky/v1/cookies/categories/{c['id']}", c)

    # Cookie-Liste: vorhandene Einträge gleichen Namens ersetzen
    existing = {k["name"]: k for k in site.call("GET", "cky/v1/cookies")}
    for k in t["list"]:
        body = {"name": k["name"], "slug": k["name"], "category": cats[k["category"]]["id"], "domain": urllib.parse.urlparse(site.url).hostname,
                "duration": {lang: k["duration"]}, "description": {lang: k["description"]}, "language": lang, "type": 0, "discovered": False}
        if k["name"] in existing:
            site.call("POST", f"cky/v1/cookies/{existing[k['name']]['id']}", body)
        else:
            site.call("POST", "cky/v1/cookies", body)

    # Banner (DSGVO): Aufbau und Farben
    b = next(x for x in site.call("GET", "cky/v1/banners") if x["properties"]["settings"]["applicableLaw"] == "gdpr")
    p = b["properties"]
    p["settings"].update({"type": "box", "position": "bottom-left", "theme": "light", "languages": {"default": lang, "selected": [lang]},
                          "consentExpiry": {"status": True, "value": "365"}})
    cfg = p["config"]
    btn = lambda solid: {"color": white if solid else navy, "background-color": navy if solid else "transparent", "border-color": navy}
    n = cfg["notice"]
    n["styles"] = {"background-color": white, "border-color": mist}
    n["elements"]["title"]["styles"] = {"color": navy}
    n["elements"]["description"]["styles"] = {"color": navy}
    nb = n["elements"]["buttons"]["elements"]
    nb["accept"]["styles"] = btn(True)
    nb["reject"]["status"] = False
    nb["settings"]["styles"] = btn(False)
    nb["readMore"]["status"] = False
    n["elements"]["closeButton"]["status"] = False
    pc = cfg["preferenceCenter"]
    pc["styles"] = {"color": navy, "background-color": white, "border-color": mist}
    for k in ("title", "description"):
        pc["elements"][k]["styles"] = {"color": navy}
    for k in ("title", "description"):
        pc["elements"]["categories"]["elements"][k]["styles"] = {"color": navy}
    pc["elements"]["categories"]["elements"]["toggle"]["states"] = {"active": {"styles": {"background-color": navy}}, "inactive": {"styles": {"background-color": silver}}}
    pb = pc["elements"]["buttons"]["elements"]
    pb["accept"]["styles"] = btn(True)
    pb["reject"]["status"] = False
    pb["save"]["status"] = False
    pc["elements"]["poweredBy"]["status"] = False
    cfg["categoryPreview"]["status"] = False
    cfg["revisitConsent"]["status"] = False
    cfg["auditTable"]["styles"] = {"color": navy, "background-color": col["off_white"], "border-color": mist}
    ao = cfg["accessibilityOverrides"]["elements"]
    ao["preferenceCenter"]["elements"]["alwaysActive"]["styles"] = {"color": col["green_deep"]}
    for k in ("showMore", "showLess"):
        ao["preferenceCenter"]["elements"][k]["styles"] = {"color": navy}
    ao["manualLinks"]["styles"] = {"color": navy}
    p["meta"]["customCSS"] = ""  # nur Bezahlversion; Schrift, Rundungen, Schatten stehen im Theme (components.css)
    b["contents"] = {lang: {
        "notice": {"elements": {"title": t["title"], "description": "<p>" + t["text"].format(link=link) + "</p>", "privacyLink": "",
                                "buttons": {"elements": {"accept": t["accept"], "reject": "", "settings": t["details"], "readMore": "", "donotSell": ""}},
                                "closeButton": t["close"]}},
        "categoryPreview": {"elements": {"buttons": {"elements": {"save": ""}}}},
        "preferenceCenter": {"elements": {"title": t["detail_title"], "description": "<p>" + t["detail_text"] + "</p>",
                                          "showMore": t["show_more"], "showLess": t["show_less"],
                                          "category": {"elements": {"alwaysEnabled": t["always_active"], "enable": "", "disable": ""}},
                                          "buttons": {"elements": {"accept": t["accept"], "save": "", "reject": ""}}, "closeButton": t["close"]}},
        "optoutPopup": b["contents"].get("en", {}).get("optoutPopup", {}),
        "revisitConsent": {"elements": {"title": t["details"]}},
        "auditTable": {"elements": {"headers": {"elements": {k: t["table"][k] for k in ("id", "duration", "description")}}, "message": t["table"]["empty"]}},
        "videoPlaceholder": {"elements": {"title": ""}},
    }}
    site.call("PUT", f"cky/v1/banners/{b['id']}", b)
    print(f"CookieYes: Banner #{b['id']} ({lang}), {len(t['list'])} Cookie(s), Kategorien {', '.join(t['categories'])}")


def upload_media(site: Site, file: Path, title: str, alt: str) -> int:
    """Lädt eine Datei in die Mediathek, sofern es sie (gleicher Dateiname) noch nicht gibt; gibt die ID zurück."""
    slug = file.stem
    found = site.call("GET", "wp/v2/media", query={"slug": slug, "_fields": "id"})
    if found:
        return found[0]["id"]
    mime = {".png": "image/png", ".webp": "image/webp", ".jpg": "image/jpeg", ".jpeg": "image/jpeg"}[file.suffix.lower()]
    headers = dict(site.headers, **{"Content-Type": mime, "Content-Disposition": f'attachment; filename="{file.name}"'})
    req = urllib.request.Request(site.url + "/?" + urllib.parse.urlencode({"rest_route": "/wp/v2/media"}), method="POST",
                                 headers=headers, data=file.read_bytes())
    with urllib.request.urlopen(req, timeout=300) as r:
        media = json.loads(r.read())
    site.call("POST", f"wp/v2/media/{media['id']}", {"title": title, "alt_text": alt})
    return media["id"]


IMAGE_BLOCK = re.compile(r'<!-- wp:image (\{.*?\}) -->(\s*<figure[^>]*>\s*(?:<a [^>]*>)?\s*)<img src="\{\{asset:assets/images/([^}]+\.(?:webp|png|jpe?g))\}\}"([^>]*?)/?>')


def media_images(site: Site, markup: str, cache: dict) -> str:
    """Bilder der Seiten (Theme-Dateien) in die Mediathek laden und die Bildblöcke darauf umstellen,
    damit der Kunde sie im Editor austauschen kann. Icons und SVG-Logos bleiben im Theme."""
    def repl(m):
        attrs, head, name, rest = json.loads(m.group(1)), m.group(2), m.group(3), m.group(4)
        alt = (re.search(r'alt="([^"]*)"', rest) or [None, ""])[1]
        if name not in cache:
            mid = upload_media(site, THEME / "assets/images" / name, Path(name).stem.replace("-", " ").capitalize(), html.unescape(alt))
            cache[name] = (mid, site.call("GET", f"wp/v2/media/{mid}", query={"_fields": "source_url"})["source_url"])
        mid, url = cache[name]
        attrs = {"id": mid, **{k: v for k, v in attrs.items() if k != "id"}}
        body = json.dumps(attrs, ensure_ascii=False, separators=(",", ":")).replace("--", "\\u002d\\u002d")
        return f'<!-- wp:image {body} -->{head}<img src="{url}"{rest} class="wp-image-{mid}"/>'
    return IMAGE_BLOCK.sub(repl, markup)


def branding(site: Site):
    """Website-Logo und Website-Icon (Favicon) in den Einstellungen setzen."""
    src = CONTENT / "branding"
    logo = upload_media(site, src / "perma-mind-logo.png", "PERMA Mind Academy – Logo", "PERMA Mind Academy – We create wellbeing")
    icon = upload_media(site, src / "perma-mind-icon.png", "PERMA Mind Academy – Website-Icon", "PERMA Mind Academy")
    r = site.call("POST", "wp/v2/settings", {"site_logo": logo, "site_icon": icon})
    print(f"Branding: Website-Logo #{r.get('site_logo')}, Website-Icon #{r.get('site_icon')}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--site", default="perma")
    ap.add_argument("--force", action="store_true", help="pages: auch im Backend geänderte Seiten überschreiben")
    ap.add_argument("step", choices=["build", "install", "pages", "seo", "cookies", "branding", "all"])
    a = ap.parse_args()
    if a.step in ("build", "all"):
        build()
    if a.step in ("install", "all"):
        install(Site(a.site))
    if a.step in ("pages", "all"):
        pages(Site(a.site), a.force)
    if a.step in ("seo", "all"):
        seo(Site(a.site))
    if a.step in ("cookies", "all"):
        cookies(Site(a.site))
    if a.step in ("branding", "all"):
        branding(Site(a.site))
