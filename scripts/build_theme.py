#!/usr/bin/env python3
"""Erzeugt die Design-Dateien des Block-Themes perma-mind aus den Tokens.

    python3 scripts/build_theme.py

Quelle (nur diese ändern, nicht die erzeugten Dateien):
  tokens/tokens.v2.json  -> theme.json, assets/css/tokens.css

Von Hand gepflegt: style.css, functions.php, src/, templates/, parts/ (Grundgerüst), patterns/not-found.php,
blocks/, assets/css/components.css, assets/fonts/, assets/icons/, assets/images/ (Logos).
Website-Inhalte (Seiten, Kopf- und Fußzeile, Bilder) liegen nur in WordPress, nicht im Repo (docs/AENDERUNGEN.md).
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

THEME = ROOT / "wordpress/themes/perma-mind"
SLUG = "perma-mind"
T = json.loads((ROOT / "tokens/tokens.v2.json").read_text("utf-8"))
k = lambda s: s.replace("_", "-")

GEN_NOTE = "AUTO-GENERIERT von scripts/build_theme.py – nicht von Hand ändern."

# ------------------------------------------------------------------ Schriften (Dateien liegen in assets/fonts)
LATIN = ("U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,"
         "U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD")
LATIN_EXT = ("U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+0304,U+0308,U+0329,U+1D00-1DBF,"
             "U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF")


def faces(family, file_prefix, variants):
    out = []
    for weight, style in variants:
        for subset, rng in (("latin", LATIN), ("latin-ext", LATIN_EXT)):
            out.append({"fontFamily": family, "fontWeight": str(weight), "fontStyle": style, "fontDisplay": "swap",
                        "src": [f"file:./assets/fonts/{file_prefix}-{subset}-{weight}-{style}.woff2"],
                        "unicodeRange": rng})
    return out


def shadow(v):
    """Schatten aus den Tokens: Variablen durch die RGB-Werte ersetzen (Presets stehen vor tokens.css)."""
    return (v.replace("var(--bw-shadow-rgb)", T["color_rgb"]["shadow"])
             .replace("var(--bw-navy-rgb)", T["color_rgb"]["navy"]))


# ------------------------------------------------------------------ theme.json
def build_theme_json():
    c = T["color"]
    palette = [{"slug": k(n), "name": n.replace("_", " ").title(), "color": v}
               for n, v in c.items() if n not in ("blue_glass", "placeholder")]
    grad = lambda deg, stops: f"linear-gradient({deg}," + ",".join(f"var(--wp--preset--color--{k(s)}) {p}" for s, p in stops) + ")"
    gradients = [
        {"slug": "hero", "name": "Hero", "gradient": grad("180deg", [("sky", "0%"), ("sky_light", "42%"), ("dawn_purple", "66%"), ("dawn_orange", "100%")])},
        {"slug": "page-head", "name": "Seitenkopf", "gradient": grad("180deg", [("sky", "0%"), ("sky_light", "60%"), ("mint", "100%")])},
    ] + [
        {"slug": f"accent-{a}", "name": f"Akzent {n}", "gradient": grad("135deg", [(f"{a}_deep", "0%"), ("navy_dark", "100%")])}
        for a, n in (("blue", "Blau"), ("purple", "Lila"), ("orange", "Orange"), ("green", "Grün"))
    ] + [
        {"slug": "footer-stripe", "name": "Footer-Streifen",
         "gradient": "linear-gradient(90deg," + ",".join(
             f"var(--wp--preset--color--{s}) {i * 20}% {(i + 1) * 20}%" for i, s in enumerate(("blue", "purple", "orange", "green", "red"))) + ")"},
    ]
    fs, fsm = T["font_size"], T["font_size_mobile"]
    names = {"xs": "XS", "base": "Normal", "lg": "L", "xl": "XL", "2xl": "2XL", "3xl": "3XL", "4xl": "4XL", "5xl": "5XL"}
    sizes = []
    for n, px in fs.items():
        e = {"slug": n, "name": names[n], "size": f"{px / 16:g}rem"}
        if n in fsm:
            e["fluid"] = {"min": f"{fsm[n] / 16:g}rem", "max": f"{px / 16:g}rem"}
        else:
            e["fluid"] = False
        sizes.append(e)
    spacing = [{"slug": n, "name": f"{n} ({v}px)", "size": f"{v / 16:g}rem"} for n, v in T["space"].items()]
    lay = T["layout"]
    data = {
        "$schema": "https://schemas.wp.org/wp/6.8/theme.json",
        "version": 3,
        "title": "PERMA Mind",
        "settings": {
            "appearanceTools": False,
            "useRootPaddingAwareAlignments": False,
            "color": {
                "custom": False, "customGradient": False, "customDuotone": False,
                "defaultPalette": False, "defaultGradients": False, "defaultDuotone": False,
                "palette": palette, "gradients": gradients, "link": False,
            },
            "typography": {
                "customFontSize": False, "defaultFontSizes": False, "dropCap": False,
                "fontStyle": False, "fontWeight": False, "letterSpacing": False, "lineHeight": False,
                "textDecoration": False, "textTransform": False, "writingMode": False,
                "fluid": {"minViewportWidth": "390px", "maxViewportWidth": "1200px"},
                "fontFamilies": [
                    {"slug": "heading", "name": "Montserrat (Überschriften)", "fontFamily": "Montserrat, sans-serif",
                     "fontFace": faces("Montserrat", "montserrat", [(500, "normal")])},
                    {"slug": "body", "name": "Roboto (Text)", "fontFamily": "Roboto, system-ui, sans-serif",
                     "fontFace": faces("Roboto", "roboto", [(300, "normal"), (400, "normal"), (500, "normal"), (300, "italic")])},
                ],
                "fontSizes": sizes,
            },
            "spacing": {
                "blockGap": False, "margin": False, "padding": False,
                "defaultSpacingSizes": False, "customSpacingSize": False,
                "spacingSizes": spacing, "units": ["px", "rem", "%"],
            },
            "border": {"color": False, "radius": False, "style": False, "width": False},
            "shadow": {"defaultPresets": False,
                       "presets": [{"slug": k(n), "name": n.title(), "shadow": shadow(v)} for n, v in T["shadow"].items()]},
            "dimensions": {"minHeight": False, "aspectRatio": False},
            "layout": {"contentSize": f"{lay['max_width']}px", "wideSize": f"{lay['max_width']}px"},
            "custom": {
                "radius": {k(n): f"{v}px" for n, v in T["radius"].items()},
                "border-width": {k(n): f"{v}px" for n, v in T["border_width"].items()},
                "font-weight": {k(n): v for n, v in T["font_weight"].items()},
                "line-height": {k(n): v for n, v in T["line_height"].items()},
                "letter-spacing": {k(n): v for n, v in T["letter_spacing"].items()},
                "gutter": f"{lay['gutter']}px",
                "gutter-mobile": f"{lay['gutter_mobile']}px",
                "color": {"blue-glass": c["blue_glass"], "placeholder": c["placeholder"]},
            },
            "blocks": {
                "core/button": {"color": {"background": False, "text": False}},
                # Bilder per Klick vergrößern (Lightbox von WordPress); Hero und Logos schalten es einzeln ab.
                "core/image": {"lightbox": {"enabled": True, "allowEditing": True}},
            },
        },
        "styles": {
            "color": {"background": "var(--wp--preset--color--white)", "text": "var(--wp--preset--color--navy)"},
            "spacing": {"blockGap": "0px", "padding": {"top": "0px", "right": "0px", "bottom": "0px", "left": "0px"}},
            "typography": {"fontFamily": "var(--wp--preset--font-family--body)", "fontSize": "var:preset|font-size|base",
                           "lineHeight": str(T["line_height"]["body"])},
            "elements": {
                "heading": {"color": {"text": "var(--wp--preset--color--navy)"},
                            "typography": {"fontFamily": "var(--wp--preset--font-family--heading)", "fontWeight": "500",
                                           "lineHeight": str(T["line_height"]["heading"])}},
                "h1": {"typography": {"fontSize": "var:preset|font-size|4xl", "lineHeight": str(T["line_height"]["tight"])}},
                "h2": {"typography": {"fontSize": "var:preset|font-size|3xl"}},
                "h3": {"typography": {"fontSize": "var:preset|font-size|xl"}},
                "h4": {"typography": {"fontSize": "var:preset|font-size|lg"}},
                "link": {"color": {"text": "currentColor"}},
                "button": {
                    "color": {"background": "var(--wp--preset--color--navy)", "text": "var(--wp--preset--color--white)"},
                    "border": {"radius": "var(--wp--custom--radius--pill)", "width": "0"},
                    "spacing": {"padding": {"top": "0", "bottom": "0", "left": "var(--wp--preset--spacing--6)", "right": "var(--wp--preset--spacing--6)"}},
                    "typography": {"fontFamily": "inherit", "fontSize": "var:preset|font-size|base", "fontWeight": "500", "lineHeight": "1.2"},
                },
            },
        },
        "templateParts": [
            {"name": "header", "title": "Header", "area": "header"},
            {"name": "header-akzent", "title": "Header Akzent (Angebotsseiten)", "area": "header"},
            {"name": "footer", "title": "Footer", "area": "footer"},
        ],
        "customTemplates": [
            {"name": "page-angebot", "title": "Angebotsseite (Header im Akzent-Verlauf)", "postTypes": ["page"]},
            {"name": "page-rechtliches", "title": "Rechtstext (Seitenkopf mit Titel)", "postTypes": ["page"]},
        ],
    }
    (THEME / "theme.json").write_text(json.dumps(data, ensure_ascii=False, indent="\t") + "\n", "utf-8")


# ------------------------------------------------------------------ tokens.css (Kurz-Variablen -> Presets)
def build_tokens_css():
    P = "bw"
    lines = [f"/* {GEN_NOTE} Quelle: tokens/tokens.v2.json */", "/* Die --bw-*-Variablen zeigen auf die theme.json-Presets, damit das Komponenten-CSS aus der Vorschau weiterläuft. */", ":root{"]
    for n, v in T["color"].items():
        if n in ("blue_glass", "placeholder"):
            lines.append(f"  --{P}-{k(n)}:var(--wp--custom--color--{k(n)});")
        else:
            lines.append(f"  --{P}-{k(n)}:var(--wp--preset--color--{k(n)});")
    lines += [f"  --{P}-{k(n)}-rgb:{v};" for n, v in T["color_rgb"].items()]
    lines += [f"  --{P}-color-{k(n)}:var(--{P}-{k(v)});" for n, v in T["role"].items()]
    lines += [f"  --{P}-font-heading:var(--wp--preset--font-family--heading);", f"  --{P}-font-body:var(--wp--preset--font-family--body);"]
    lines += [f"  --{P}-fs-{n}:var(--wp--preset--font-size--{re.sub(r'(\d)([a-z])', r'\1-\2', n)});" for n in T["font_size"]]
    lines += [f"  --{P}-fw-{k(n)}:var(--wp--custom--font-weight--{k(n)});" for n in T["font_weight"]]
    lines += [f"  --{P}-lh-{k(n)}:var(--wp--custom--line-height--{k(n)});" for n in T["line_height"]]
    lines += [f"  --{P}-ls-{k(n)}:var(--wp--custom--letter-spacing--{k(n)});" for n in T["letter_spacing"]]
    lines += [f"  --{P}-radius-{k(n)}:var(--wp--custom--radius--{k(n)});" for n in T["radius"]]
    lines += [f"  --{P}-shadow-{k(n)}:var(--wp--preset--shadow--{k(n)});" for n in T["shadow"]]
    lines += [f"  --{P}-space-{n}:var(--wp--preset--spacing--{n});" for n in T["space"]]
    lines += [f"  --{P}-border-width-{k(n)}:var(--wp--custom--border-width--{k(n)});" for n in T["border_width"]]
    lines += [f"  --{P}-max-width:{T['layout']['max_width']}px;",
              f"  --{P}-gutter:var(--wp--custom--gutter);", f"  --{P}-gutter-mobile:var(--wp--custom--gutter-mobile);", "}", ""]
    (THEME / "assets/css/tokens.css").write_text("\n".join(lines), "utf-8")


if __name__ == "__main__":
    (THEME / "assets/css").mkdir(parents=True, exist_ok=True)
    build_theme_json()
    build_tokens_css()
    print(f"theme.json, tokens.css -> {THEME.relative_to(ROOT)}")
