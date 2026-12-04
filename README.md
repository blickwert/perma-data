# PERMA Mind Academy – WordPress-Theme und Formular-Plugin

Website der **PERMA Mind Academy** („We create wellbeing“), live unter `https://www.perma-academy.at`.

Dieses Repo enthält nur den Code und die Dokumentation:

| Pfad | Inhalt |
|---|---|
| `wordpress/themes/perma-mind/` | Klassisches Theme (Gestaltung, Kopf- und Fußbereich in PHP, WordPress-Menüs), Aufbau: `docs/WP-THEME.md` |
| `wordpress/plugins/bw-perma-forms/` | Formular-Plugin mit Kontakt-Datenbank, Aufbau: `docs/WP-PLUGIN.md` |
| `tokens/tokens.v2.json` | Designsystem (Farben, Schriften, Größen, Abstände, Radien, Schatten) |
| `scripts/build_theme.py` | Tokens → `theme.json`, `assets/css/tokens.css` |
| `scripts/wp_deploy.py` | Theme und Plugin bauen und über die BW WP Bridge installieren |
| `docs/` | Dokumentation, Abnahme, **Änderungsprotokoll der Live-Inhalte** (`AENDERUNGEN.md`) |
| `.claude/skills/` | CSS-Regeln (`html-css-richtlinien`); Theme- und Plugin-Skills liegen in `blickwert/bw-wp-bridge` |

Die **Inhalte** der Website (Seiten, Texte, Bilder, Menüs, Kontaktdaten) werden seit 04.12.2026 nur in WordPress gepflegt und nicht mehr im Repo. Der letzte Stand mit Inhalten und den statischen Vorschauen (v1, v2, v2b) ist Commit `f68337c`.

```bash
python3 scripts/build_theme.py
python3 scripts/wp_deploy.py --site permamindacademy all
```

Arbeitsweise für Claude-Sessions: [`CLAUDE.md`](CLAUDE.md).
