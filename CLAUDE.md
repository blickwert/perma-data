# PERMA Mind Academy – Projektkontext für Claude

Sprache mit dem Auftraggeber: Deutsch. Auftraggeber: David (Blickwert, Graz).

## Stand

Die Website ist live: `https://www.perma-academy.at` (WordPress 7.x, easyname, Server in Wien). Klassisches Theme `perma-mind` (PHP-Vorlagen, WordPress-Menüs, theme.json) und Formular-Plugin `bw-perma-forms` (Contact Form 7, Turnstile, Brevo) stammen aus diesem Repo. Elementor wird nicht verwendet.

## Wo was liegt (seit 04.12.2026)

- **Inhalte nur live in WordPress:** Seiten, Texte, Bilder (Mediathek), Menüs (Design › Menüs: Hauptmenü, Fußmenü, Social Media), Kontaktdaten und helles Logo im Fußbereich (Customizer, Optionen `bw_perma_contact_*`, `bw_perma_logo_light`), SEO-Titel (Yoast), Cookie-Hinweis (CookieYes), Formulartexte (Contact Form 7). Änderungen, die David vorschlägt, werden **direkt auf der Live-Seite über die BW WP Bridge** gemacht – nicht im Repo.
- **Jede Inhaltsänderung in [`docs/AENDERUNGEN.md`](docs/AENDERUNGEN.md) eintragen** (neueste oben, mit Anlass, Bereich, Vorher/Nachher wörtlich, technischem Weg). Die Doku-Änderung per Branch/Commit/PR ins Repo.
- **Im Repo nur:** Theme `wordpress/themes/perma-mind/` (Gestaltung), Plugin `wordpress/plugins/bw-perma-forms/`, Designsystem `tokens/tokens.v2.json`, Skripte zum Bauen/Installieren, Dokumentation in `docs/`.
- Letzter Repo-Stand mit Inhalten (Texte, Vorschau v2b, Seiten-Markup): Commit `f68337c` (`git show f68337c:<pfad>`).

## Live-Seite ändern (Bridge)

- Client: `python3 /home/user/bw-wp-bridge/tools/wp_bridge.py --site permamindacademy …` (Variablen `WP_PERMAMINDACADEMY_URL/USER/APP_PASSWORD/BRIDGE_KEY/BRIDGE_SITE`). Das Bridge-Repo `blickwert/bw-wp-bridge` muss in der Session eingebunden sein (sonst `add_repo` und klonen).
- Vor einer Änderung den aktuellen Inhalt live lesen (`get wp/v2/pages/<id> --query context=edit`), gezielt ändern, Blöcke und `bw-`-Klassen erhalten, danach live prüfen (Chromium/Playwright, 1440 px und 390 px, mit `?x=1` am Hoster-Cache vorbei).
- Der Hoster-Cache (easyname) muss nach Änderungen im Kundenbereich geleert werden (geht nicht über die Bridge) – David darauf hinweisen.
- WordPress-Revisionen und das Bridge-Protokoll (`history`) dienen als Sicherung.

## Theme und Plugin ändern

- Pro Änderung: Branch, Commit, Pull Request. Der Auftraggeber hat erlaubt, eigene PRs selbst zu mergen („merge meine PRs künftig selbst“). Danach Branch auf `origin/main` zurücksetzen.
- Jede Theme-Änderung erhöht die Version in `style.css` und `src/Theme.php`, jede Plugin-Änderung in `bw-perma-forms.php`.
- Bauen und installieren: `python3 scripts/wp_deploy.py --site permamindacademy all` (Theme-Tokens mit `scripts/build_theme.py`).
- Sichtbare Änderungen live prüfen (1440 px und 390 px).

## Regeln

- Skills immer anwenden:
  - `wp-theme-architecture`, `wp-plugin-architecture` und `wp-live-content` (Code im Repo, Inhalte live, Ablauf über die Bridge, Änderungsprotokoll) liegen im Repo **`blickwert/bw-wp-bridge`** (`.claude/skills/`).
  - `html-css-richtlinien` liegt hier in `.claude/skills/` (projektspezifische CSS-Regeln).
- Keine Website-Inhalte ins Bridge-Repo und keine mehr in dieses Repo (außer dem Protokoll in `docs/AENDERUNGEN.md`).
- Präfix `bw-` (CSS), `bw_` (PHP-Hooks), PHP 8.3, WordPress 7.x.
- Designwerte nur aus `tokens/tokens.v2.json` (Generator anpassen, nicht die erzeugten Dateien von Hand).
- Keine Schriften oder Skripte von fremden Servern (Ausnahme: Turnstile/Brevo in Formularen).
- Keine Schlüssel oder Passwörter ins Repo oder in den Chat.
- Texte für den Kunden nicht technisch, so geschrieben, als käme er von David.

## Wichtige Dateien

| Pfad | Zweck |
|---|---|
| `docs/AENDERUNGEN.md` | Protokoll aller Inhaltsänderungen auf der Live-Seite |
| `docs/WP-THEME.md` | Aufbau des Themes, Blockstile, Bilder/Logos, Cookie-Gestaltung |
| `docs/WP-PLUGIN.md` | Plugin bw-perma-forms: Module, Hooks, Kontakt-Datenbank, Einrichtung |
| `docs/ABNAHME.md` | Abnahme und Livegang, offene Punkte |
| `docs/WP-UMSETZUNG.md` | Ursprüngliche Arbeitsanweisung (historisch) |
| `tokens/tokens.v2.json` | Designsystem (Farben, Schriften, Größen, Abstände, Radien, Schatten) |
| `scripts/build_theme.py` | Tokens → `theme.json`, `assets/css/tokens.css` |
| `scripts/wp_deploy.py` | Theme- und Plugin-ZIP bauen und über die BW WP Bridge installieren |
