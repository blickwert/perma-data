# Änderungsprotokoll der Live-Website

Website: `https://www.perma-academy.at` (WordPress, Theme `perma-mind`, Plugin `bw-perma-forms`).

Seit 04.12.2026 liegen die Inhalte der Website (Seiten, Texte, Bilder, Navigation, Kopf- und Fußzeile, SEO-Titel, Cookie-Hinweis, Formulartexte) **nur in WordPress**. Inhaltliche Änderungen werden direkt auf der Live-Seite über die BW WP Bridge gemacht und hier protokolliert. Im Repo stehen nur Theme, Plugin und diese Dokumentation.

## So wird eingetragen

- Neueste Änderung oben, je Änderung ein Abschnitt.
- **Anlass:** wer was gewünscht hat (z. B. „David, Chat 04.12.2026“).
- **Bereich:** Seite (mit Adresse und WordPress-ID) oder Teil der Website (Kopfzeile, Fußzeile, Mediathek, Einstellung).
- **Vorher / Nachher:** den geänderten Text wörtlich (bei langen Texten den betroffenen Satz), bei Bildern Dateiname und Mediathek-ID. So lässt sich jede Änderung nachvollziehen und zurücknehmen.
- **Technisch:** womit geändert (z. B. `wp_bridge.py --site permamindacademy post wp/v2/pages/9 …`, Vorlagenteil, Einstellung) und ob der Hoster-Cache geleert werden muss.
- Zurücknehmen: WordPress-Revisionen der Seite (Seite bearbeiten › Revisionen) oder den Vorher-Text von hier wieder einsetzen.

Hinweis: Der Hoster-Cache (easyname) zeigt Änderungen erst nach dem Leeren im Kundenbereich; zum Prüfen `?x=1` an die Adresse hängen.

---

## 04.12.2026 – Kopf- und Fußbereich auf klassisches Theme umgestellt

- **Anlass:** David, Chat 04.12.2026: klassisches Theme mit Kopf- und Fußbereich im Template, Navigation über WordPress-Menüs; Kontaktdaten im Customizer, Button als Menüpunkt.
- **Bereich:** Kopfzeile, Kopfzeile Angebotsseiten, Fußzeile, Menüs, Seitenvorlagen.
- **Vorher:** Theme 0.14.0 (Block-Theme). Kopf- und Fußzeile als Vorlagenteile in der Datenbank (IDs 83, 84, 85), Navigation als Block (Navigation #7). Seitenvorlagen `page-angebot` (#10, #11, #12) und `page-rechtliches` (#13, #14, #41).
- **Nachher:** Theme 0.15.0 (klassisch). Gleiche Texte und Links, sichtbar gleich (Seitenlängen bei 1440 und 390 px unverändert); das Handy-Menü öffnet sich jetzt unter der Kopfzeile statt als Vollbild.
  - Menüs: „Hauptmenü“ (#6, Position Hauptmenü): Ausbildungen (`/#ausbildungen`) mit Positive Psychology Basic, Positive Psychology Advanced, PERMA Clinical Expert; Über uns; Zertifizierung; Fragen; Kontakt; „Zur Interessentenliste“ (`#interessentenliste`, Klasse `bw-nav__cta`, wird zum Button). „Social Media“ (#7): Instagram, Facebook, LinkedIn. „Fußmenü“ (#8): Kontakt, Newsletter, Impressum, Datenschutz, AGB.
  - Customizer › PERMA: Kontaktdaten: „Plüddemanngasse 104, 8042 Graz, Österreich“, „+43 676 511 2763“, „info@perma-academy.at“.
  - Seitenvorlagen: `page-angebot.php` (#10, #11, #12), `page-rechtliches.php` (#13, #14, #41).
  - Vorlagenteile 83, 84, 85 gelöscht (nicht mehr verwendet). Der alte Navigationsblock #7 (Beitragstyp `wp_navigation`) bleibt ungenutzt liegen.
- **Technisch:** vorab in WordPress Playground mit einer Kopie der Live-Seiten getestet. `wp_deploy.py --site permamindacademy all`; Menüs über `wp/v2/menus` und `wp/v2/menu-items`, Positionen über `wp/v2/menus/<id>` (`locations`), Kontaktdaten über `wp/v2/settings`, Vorlagen über `wp/v2/pages/<id>` (`template`), Vorlagenteile über `DELETE wp/v2/template-parts/perma-mind//header` (bzw. `header-akzent`, `footer`). Hoster-Cache leeren.

## 04.12.2026 – Inhalte aus dem Repo gelöst

- **Anlass:** David, Chat 04.12.2026: Inhalte künftig nur noch live über die Bridge ändern, im Repo nur Theme und Plugin.
- **Bereich:** Kopfzeile, Kopfzeile Angebotsseiten, Fußzeile (Vorlagenteile `header`, `header-akzent`, `footer`).
- **Vorher:** Inhalt kam aus Patterns des Themes (`perma-mind/header-bar`, `header-bar-accent`, `footer`).
- **Nachher:** gleicher Inhalt, als eigene Fassung in der Datenbank gespeichert (Beitrags-IDs 83, 84, 85); im Website-Editor bearbeitbar. Sichtbar ändert sich nichts.
- **Technisch:** `POST wp/v2/template-parts/perma-mind//header` (bzw. `header-akzent`, `footer`) mit dem aufgelösten Inhalt. Theme 0.14.0 enthält danach nur noch ein Grundgerüst; die Seiten-Patterns und Fotos sind aus dem Theme entfernt. Letzter Repo-Stand mit Inhalten: Commit `f68337c`.

## 04.12.2026 – Fotos und Logo in der Mediathek

- **Anlass:** David, Chat 04.12.2026: Kunde soll Bilder selbst ändern können; Icons bleiben im Theme.
- **Bereich:** Startseite (#9), Kopfzeile, Mediathek.
- **Vorher:** Fotos und Logo als Dateien des Themes.
- **Nachher:** Mediathek-IDs: 72 Logo (`perma-mind-logo.png`, Website-Logo in der Kopfzeile), 73 Website-Icon (`perma-mind-icon.png`), 74 Titelbild Handy, 75 Titelbild Computer, 76 Porträt Martin Wammerl, 77 Martin Wammerl mit Martin Seligman, 78 Porträt Michael Wohlkönig, 79 Michael Wohlkönig mit Mihály Csíkszentmihályi, 80 IPPA Orlando 2015, 81 IPPA Vancouver 2023.

## 04.12.2026 – Einstellungen

- **Anlass:** Livegang.
- **Nachher:** Zeitzone Europe/Vienna (vorher Europe/Berlin); ACF Pro gelöscht (war inaktiv); Website-Logo und Website-Icon gesetzt; Turnstile-Schlüssel (von David eingetragen).

## 03.12.2026 – Datenschutzerklärung: Hosting

- **Anlass:** Livegang.
- **Bereich:** `/datenschutz/` (#14), Abschnitt „Hosting und Server-Logfiles“.
- **Vorher:** „Die Website wird bei [Hostinganbieter, Sitz, Serverstandort – z. B. Österreich] betrieben …“
- **Nachher:** „Die Website wird bei easyname GmbH (Wien, Österreich) mit Serverstandort in Wien betrieben …“

## 03.12.2026 – AGB: Ratenregel Clinical Expert

- **Anlass:** David, Chat 03.12.2026 (AGB bleiben veröffentlicht, Raten bestätigt).
- **Bereich:** `/agb/` (#41), „Teilnahmegebühren und Zahlung“.
- **Vorher:** „Bei gemeinsamer Buchung aller acht Clinical-Expert-Module zum Seminarpreis von 2.960 € sind vier Raten zu je 740 € möglich. Die Zahlungstermine werden vor der Anmeldung vereinbart.“
- **Nachher:** „Bei gemeinsamer Buchung aller acht Clinical-Expert-Module beträgt der Seminarpreis 2.590 € statt 2.960 €, das achte Modul ist damit kostenlos. Dieser Betrag kann in vier gleich hohen Raten zu je 647,50 € bezahlt werden. Die Zahlungstermine werden vor der Anmeldung vereinbart.“

## 03.12.2026 – Startseite: Hero und Einleitung

- **Anlass:** David, Chat 03.12.2026.
- **Bereich:** Startseite (#9).
- **Nachher:** Hero ohne blaue Box, mit dunklem Verlauf (dezent); der lange Hero-Text steht in der Einleitung, und zwar unter „Lerne bei Dr. Martin Wammerl …“ (groß) in kleinerer Schrift.

## 03.12.2026 – Cookie-Hinweis

- **Anlass:** David, Chat 03.12.2026.
- **Bereich:** Plugin CookieYes, Datenschutzerklärung (#14).
- **Nachher:** CookieYes aktiv, nur Hinweis („Verstanden“, „Details“), deutsche Texte, Farben aus dem Corporate Design; Datenschutzerklärung beschreibt das Cookie `cookieyes-consent`.
