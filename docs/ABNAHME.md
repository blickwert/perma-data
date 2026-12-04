# Abnahme WordPress-Umsetzung (Phase 4)

> Seit 04.12.2026 werden Inhalte nur noch live gepflegt (siehe `CLAUDE.md`). Hier genannte Inhaltsdateien (`content/`, `scripts/v2b_content.py`, `wordpress/content/`, `design/v2b/`) sind aus dem Repo entfernt; nachschlagbar im Commit `f68337c`. Inhaltliche Änderungen stehen in `AENDERUNGEN.md`.

Stand: 23. November 2026. Dev-Installation `https://dev.blickwert.at/wp/2604-perma/`, Theme `perma-mind` 0.5.1, Plugin `bw-perma-forms` 0.3.0, WordPress 7.1.5, PHP 8.3, Contact Form 7 6.2.5, Yoast SEO, Brevo-Plugin.

## Ergebnis

| Prüfpunkt | Ergebnis |
|---|---|
| Seiten wie v2b bei 1440 px und 390 px | ✅ 6 Seiten × 2 Breiten verglichen; Seitenlängen ±2 %, Abweichungen unten |
| Keine Inline-Styles mit Rohwerten, keine freien Farben | ✅ keine `style`-Attribute in Patterns, Vorlagen, Teilen, Seiteninhalten; im Editor freie Farben, Verläufe, Schriftgrößen, Abstände aus |
| Neue Seite nur aus Patterns und Stilen | ✅ Playground: Seite aus 4 Patterns, Text geändert, Akzent Blau → Grün und Abschnitt Neutral → Mint per Stil; 0 ungültige Blöcke, Frontend richtig |
| Schriften lokal, keine fremden Server | ✅ alle Anfragen der 7 Seiten nur an die eigene Domain (Turnstile folgt auf der Live-Seite) |
| Je Seite eine H1, Hierarchie, Tastatur | ✅ 7 Seiten: genau eine H1, keine Sprünge; Akkordeon per Enter/Leertaste; Fokus sichtbar (2 px); alle Bilder mit Alt-Attribut |
| Formulare, Mails, Brevo, Spamschutz | ✅ Interessentenliste und Kontakt: Mails an bw-cms@blickwert.at angekommen; Newsletter: Double-Opt-in-Mail von Brevo, Bestätigung per Webhook zurück („Angemeldet“); Honeypot greift; Turnstile auf der Live-Seite |
| `php -l`, Tests, Debug-Log | ✅ `php -l` grün, 30 Plugin-Tests grün, Typprüfung grün; Debug-Log ohne Meldungen aus Theme/Plugin (Theme-Notice zum Button-Stil „Kontur“ behoben, 0.5.1); verbleibend nur eine Meldung aus dem WordPress-Kern (`widgets.php`, Dashboard-RSS) |
| Doku | ✅ `CLAUDE.md`, `WP-UMSETZUNG.md`, `WP-THEME.md`, `WP-PLUGIN.md`, diese Datei |
| Ladezeit (Lighthouse) | Handy 95, Desktop 98; Barrierefreiheit 100, Best Practices 100; SEO 63 nur wegen gesperrter Dev-Seite |

## Abweichungen von v2b (gewollt oder begründet)

- **Hero:** Foto statt Platzhalter; ohne Textkasten (mobil von Anfang an, Computer seit 03.12.2026), kurzer Satz statt Absatz (der lange Text steht in der Einleitung), mobil Hochformat-Bild, Hero bis zum unteren Rand mit Profilmerkmalen als Slider (Wunsch des Auftraggebers).
- **Schwebender Button:** erscheint erst nach dem Hero.
- **Etiketten auf den Angebotskarten:** dunklere Schrift (Blau, Orange) bzw. dunkleres Lila für ausreichenden Kontrast.
- **Akkordeon-Titel** sind keine Überschriften (core/details); **mobiles Menü** öffnet sich als Fläche unter der Kopfzeile (seit Theme 0.15.0, klassisches WordPress-Menü).
- **Rechtstexte:** ohne Brotkrumen; die Einleitung der Datenschutzerklärung steht über dem Text statt im Seitenkopf.
- **Newsletter-Knopf** ist ausgegraut, bis die Einwilligung angehakt ist (Verhalten von Contact Form 7).

Details: `docs/WP-THEME.md`.

## Vor dem Livegang

1. **Hoster:** Seiten-Cache (Antwortzeit derzeit 0,7 s), HTTP/2, Cache-Dauer für Bilder, CSS, JS.
2. **Turnstile-Schlüssel** in Contact Form 7 › Integration (Auftraggeber).
3. **Empfänger** der Formular-Mails auf `info@perma-academy.at` umstellen (PERMA Kontakte › Einstellungen).
4. **Rechtstexte:** Entwürfe sind vorgeschrieben (`content/rechtstexte/impressum.html`, `datenschutz.html`, abgestimmt auf die Technik der Website: Kontaktdatenbank, Brevo, Turnstile, lokale Schriften, keine Tracking-Cookies). Offen: gelb markierte Angaben (Rechtsform, Firmenbuch, UID, Gewerbe, Speicherfristen, Brevo-Öffnungsstatistik, Bildnachweis) ergänzen und rechtlich prüfen lassen.
   - **AGB** (`content/rechtstexte/agb.html`, Seite `/agb/`): Arbeitsfassung vom 22.11.2026 (ohne internen Vermerk). Ursprünglich sollten sie erst nach Freigabe und OG-Eintragung erscheinen; der Auftraggeber hat am 03.12.2026 entschieden, sie veröffentlicht zu lassen.
   - Datenschutz: Hosting bei easyname GmbH, Serverstandort Wien (eingetragen 03.12.2026).
   - Datenschutz: gemeinsame Verantwortung (Art. 26 DSGVO) eingetragen, gilt nach beiderseitiger Bestätigung der Vereinbarung.
   - Impressum: Websitebetreiber Mag. Michael Wohlkönig bis zur OG-Eintragung.
   - Formular-Empfänger seit 24.11.2026 info@perma-academy.at.
   - Offen: Bildnachweis für Michis Porträt, Titelbild und Kongressfotos.
   - AGB: Ratenregel Clinical Expert am 03.12.2026 angepasst (2.590 € statt 2.960 € für alle acht Module, vier Raten zu je 647,50 €). AGB bleiben veröffentlicht (Entscheidung Auftraggeber).
   - Löschfristen der Interessentenliste: Die Academy löscht von Hand innerhalb der vereinbarten Fristen (keine automatische Löschung).
   - ECQA-Logo: erst nach Freigabe durch die ECQA einbinden.
   - Zugänge: martin.wammerl und michael.wohlkoenig als Redakteur (Seiten, Bilder, Kontaktliste mit Export; keine Einstellungen). Angelegt ohne Benachrichtigung; das Passwort setzt Blickwert und gibt es selbst weiter.
   - Bis zur Gründung der OG muss im Impressum eine verantwortliche Person stehen (Platzhalter angepasst).
   - Social Media: Instagram, Facebook und LinkedIn im Footer (`SOCIAL` in `scripts/v2b_content.py`).
5. **Offene Inhalte:** Trainerfotos, ECQA-Logo, Termine, Orte, Fristen, Zertifizierungsgebühren.
6. **Live-Seite:** Suchmaschinen zulassen (Einstellungen › Lesen), Brevo-Webhook auf die Live-Adresse („Brevo einrichten“ erneut ausführen), `WP_DEBUG` aus.
7. **Cookie-Hinweis:** CookieYes eingerichtet (03.12.2026, siehe `WP-THEME.md`); Datenschutzerklärung beschreibt das Cookie `cookieyes-consent`.

## Livegang (03./04.12.2026)

Website läuft unter `https://www.perma-academy.at` (easyname, Server in Wien). BW WP Bridge als `--site permamindacademy` (Variablen `WP_PERMAMINDACADEMY_*`).

- **Geprüft:** Bridge-Zugriff, alle Adressen auf der Live-Domain, Suchmaschinen zugelassen (Seiten mit „index, follow“), ACF Pro gelöscht (04.12.2026), `WP_DEBUG` aus, Permalinks `/%postname%/`, SSL für `www` und ohne `www` (gültig bis 02.01.2027), HSTS, HTTP/2, Zeitzone Wien.
- **Formulare:** Interessentenliste, Kontakt und Newsletter am 03.12.2026 live getestet: Versand an info@perma-academy.at, Eintrag in „PERMA Kontakte“, Double-Opt-in-Mail. Testeintrag gelöscht. Brevo-Webhook zeigt auf die Live-Adresse (IP des Servers in Brevo freigegeben).
- **E-Mail-Adressen** (bei easyname, als Weiterleitungen eingerichtet am 04.12.2026): `info@perma-academy.at`, `martin@perma-academy.at`, `michael@perma-academy.at`. Ziele der Weiterleitungen stehen im easyname-Kundenbereich.
- **Lighthouse** (04.12.2026, nach Leeren des Hoster-Caches): Startseite mobil Leistung 97–98, alle anderen Werte 100; AGB mobil und beide Seiten am Computer überall 100. LCP mobil 2,2–2,4 s, Serverantwort aus dem Cache etwa 0,25 s.
- **Hoster-Cache:** easyname hält Seiten teils mehrere Stunden; nach Änderungen im Kundenbereich leeren (über die Bridge nicht möglich). Zum Prüfen ohne Cache `?x=1` an die Adresse hängen.
- **Offen beim Hoster:** Adresse ohne `www` leitet vorläufig (302) über `http://www…` weiter statt dauerhaft (301) direkt auf `https://www.perma-academy.at`; Schriften ohne Cache-Dauer, Bilder nur ein Tag.
- **Turnstile:** Schlüssel am 04.12.2026 eingetragen. Formulare ohne gültige Turnstile-Prüfung werden abgewiesen (Test aus der Cloud-Umgebung: „spam“, weil Cloudflare von dort nicht erreichbar ist). Der Versand mit Turnstile wird im normalen Browser geprüft.
- **Website-Logo und Website-Icon, Fotos** (04.12.2026): in der Mediathek, die Kopfzeile zeigt das Website-Logo, das Icon ist die Bildmarke (fünf Bögen). Der Kunde kann Bilder selbst tauschen (siehe `WP-THEME.md`, „Bilder und Logos“). Icons bleiben im Theme.
- **Offen sonst:** Datei `uploads/uichemy/chat/index.php` (Überbleibsel der Dev-Seite) per FTP löschen, Bridge-Freigaben „Theme-Dateien schreiben“ und „Plugins installieren“ nach der Arbeit ausschalten, Impressum-Angaben.
- **Klassisches Theme** (04.12.2026, Theme 0.15.0): Kopf- und Fußbereich im PHP-Code, Navigation über Design › Menüs, Kontaktdaten im Customizer; vorab in Playground getestet, live bei 1440 und 390 px geprüft (alle 9 Seiten, Seitenlängen unverändert). Details in `AENDERUNGEN.md`.
- **Lighthouse und SEO nach Umstellung** (04.12.2026, Theme 0.15.1): SEO, Barrierefreiheit, Best Practices auf allen 8 Seiten 100 (Handy und Computer); Leistung 90–100. Fotos laden jetzt verzögert. Alle Seiten mit eigenem Titel, Beschreibung, Canonical, „index, follow“, Open Graph, strukturierten Daten; Sitemap und robots.txt von Yoast. Hinweise: Seite „Newsletter bestätigt“ steht in der Sitemap und ist indexierbar (besser „noindex“); Turnstile kostet auf Seiten mit Formular Ladezeit; der Hoster-Cache lieferte bei der Messung noch eine alte Fassung (Theme 0.12.6) aus und muss geleert werden.
