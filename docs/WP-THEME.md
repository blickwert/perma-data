# Theme `perma-mind` (Block-Theme)

Das Theme enthält nur die **Gestaltung** der Website: Farben, Schriften, Größen, Blockstile, Komponenten-CSS, Vorlagen und ein Grundgerüst für Kopf- und Fußzeile. **Alle Inhalte** (Seiten, Texte, Bilder, Navigation, Kopf- und Fußzeile, SEO, Cookie-Hinweis) liegen nur in WordPress und werden live über die BW WP Bridge geändert; jede Änderung wird in [`AENDERUNGEN.md`](AENDERUNGEN.md) protokolliert. Der letzte Stand mit Inhalten im Repo ist Commit `f68337c` (04.12.2026), nachschlagbar mit `git show f68337c:<pfad>`.

## Erzeugen und übertragen

```bash
python3 scripts/build_theme.py                                  # tokens/tokens.v2.json -> theme.json, assets/css/tokens.css
python3 scripts/wp_deploy.py --site permamindacademy all        # Theme- und Plugin-ZIP bauen und installieren
```

| Erzeugt (nicht von Hand ändern) | Quelle |
|---|---|
| `theme.json` (Palette, Verläufe, Schriften, Größen, Abstände, Schatten, Elemente) | `tokens/tokens.v2.json` |
| `assets/css/tokens.css` (`--bw-*` zeigt auf die theme.json-Presets) | `tokens/tokens.v2.json` |

Von Hand gepflegt: `style.css`, `functions.php`, `src/`, `templates/`, `parts/`, `patterns/not-found.php`, `blocks/icon/`, `assets/css/components.css`, `assets/fonts/`, `assets/icons/`, `assets/images/` (nur Logos als SVG). Jede Theme-Änderung erhöht die Version in `style.css` und `src/Theme.php`.

## Aufbau

- **Vorlagen:** `front-page`, `page`, `page-angebot` (Kopfzeile im Akzent-Verlauf), `page-rechtliches` (heller Hintergrund, „Rechtliches“ und Titel links, Fließtext darunter; Inhaltsverzeichnis ab 1001 px als stehende Spalte rechts mit Markierung des aktuellen Abschnitts, `assets/js/front.js`), `index`, `404`.
- **Vorlagenteile `header`, `header-akzent`, `footer`:** Im Theme steht nur ein Grundgerüst (Website-Logo, Navigation bzw. Website-Titel). Die tatsächlichen Fassungen mit Navigation, Kontaktdaten, Social Media und Rechtslinks liegen seit 04.12.2026 in der Datenbank (Design › Editor › Vorlagenteile) und haben Vorrang. **Nicht „Anpassungen zurücksetzen“**, sonst erscheint das Grundgerüst.
- **Pattern:** nur `not-found` (Inhalt der Fehlerseite 404).
- **Eigener Block `bw/icon`:** Symbol aus `assets/icons/`, serverseitig gerendert, Farbe aus der Akzentfarbe. Die Icons bleiben im Theme.
- **Formulare:** Block `bw/perma-form` aus dem Plugin `bw-perma-forms` (siehe `WP-PLUGIN.md`); ohne Plugin bleibt die Stelle leer.

## Blockstile (Auswahl im Editor statt Einstellungen)

| Block | Stile |
|---|---|
| Gruppe | Abschnitt Mint, Abschnitt Neutral, Abschnitt Navy, Hero-Verlauf, Seitenkopf-Verlauf, Akzent Blau/Lila/Orange/Grün/Rot |
| Button | Standard (Navy), Sekundär (Kontur), Hell, Akzent (Verlauf), Link mit Pfeil |
| Liste | Fakten (Punkt in Akzentfarbe), Schritte (nummeriert 01, 02 …), PERMA-Liste (Buchstabe fett vorne) |
| Details | immer als Akkordeon mit Plus-Symbol |
| Zitat | immer im Stil der Trainerprofile |

Der Akzent-Stil setzt `--bw-accent`, `--bw-on-accent` und `--bw-accent-deep`. Auf Angebotsseiten übernimmt der Header den Akzent des Angebotskopfs (`body:has(.bw-page-hero--offer.is-style-accent-…)`). Im Editor sind freie Farben, Verläufe, Schriftgrößen, Abstände und Rahmen abgeschaltet.

Die Inhalte nutzen die `bw-`-Klassen aus `components.css` (z. B. `bw-hero`, `bw-intro`, `bw-person`, `bw-offer-card`). Beim Bearbeiten live die Klassen der Blöcke beibehalten, sonst fehlt die Gestaltung.

## Bewusste Abweichungen von der Vorschau v2b

| Stelle | v2b | Theme | Grund |
|---|---|---|---|
| Akkordeon-Titel | `h3` im `summary` | Text im `summary` (core/details) | core/details erlaubt keine Überschrift im Titel |
| Profilmerkmale, Kontaktliste, Eckdaten | `ul`/`dl` | Gruppen mit Absätzen | Symbol pro Eintrag; `dl` gibt es als Block nicht |
| Schritte | `h3` je Schritt | Listenpunkte, Nummer per CSS | als Liste bearbeitbar |
| Mobile Navigation | Aufklappfeld unter dem Header | Vollbild-Menü von core/navigation (bis 1000 px) | Core-Block, per Tastatur bedienbar |
| Rechtstexte | Brotkrumen, Seitenkopf mit Verlauf | ohne; gestaltet wie „Über uns“ der Startseite (seit 0.6.1) | Wunsch des Auftraggebers |
| Komponenten-CSS | eine Datei | eine Datei (`components.css`) statt CSS pro Block | einfacher zu pflegen |
| Breakpoints | 561/821/1001 px | gleich (Media Queries) | Übereinstimmung mit v2b |

## Hero (Gestaltung)

- Zwei Bild-Blöcke (`bw-hero__image--desktop` ab 821 px, `bw-hero__image--mobile` darunter, im Editor über die Listenansicht erreichbar). `src/HeroImage.php` fasst sie beim Ausgeben zu einem `<picture>` zusammen (mit `srcset` aus den Bildgrößen der Mediathek, `fetchpriority="high"`, `width`/`height`).
- Ohne Textkasten (seit 0.12.0): Überschrift, ein Satz (`bw-hero__lead`) und Buttons in Weiß mit leichtem Schatten. Verlauf in Navy-Dunkelblau über dem Bild (`.bw-hero::after`, seit 0.12.3 dezent: oben 45 % Deckkraft, bei zwei Dritteln ausgelaufen).
- Einleitung darunter: `bw-intro__lead` (groß) über `bw-intro__text` (kleiner), seit 0.12.4.
- Höhe mobil: `100svh` minus Header (68 px) minus Balken der Profilmerkmale (64 px), mindestens 420 px.
- Profilmerkmale mobil als Slider (Scroll-Snap, alle 4 s, stillstehend bei „Bewegung reduzieren“); schwebender Button „Zur Interessentenliste“ mobil erst nach dem Hero (`assets/js/front.js`).
- Neue Bilder: Querformat mindestens 2000 px breit, Mitte oben ruhig (Text); Hochformat mit ruhigem Himmel im oberen Drittel.

## Bilder und Logos

- **Fotos** liegen in der Mediathek (seit 04.12.2026) und werden im Editor über „Ersetzen“ getauscht. WordPress erzeugt Bildgrößen und `srcset`.
- **Website-Logo** (Kopfzeile, Block `core/site-logo`) und **Website-Icon** (Favicon) kommen aus Einstellungen › Allgemein bzw. dem Website-Editor (Mediathek: `perma-mind-logo.png`, `perma-mind-icon.png` mit der Bildmarke).
- **Weißes Logo** (Kopfzeile der Angebotsseiten, Fußzeile) bleibt als `assets/images/logo-white.svg` im Theme; im Website-Editor über „Ersetzen“ änderbar. `src/ThemeImages.php` ergänzt bei Theme-Bildern `width`/`height` und lädt das Footer-Logo nach.

## Cookie-Hinweis (CookieYes)

Texte und Einstellungen von CookieYes werden live gepflegt (CookieYes › Cookie-Banner). Das Theme liefert nur die Gestaltung: Abschnitt „Cookie-Hinweis“ in `assets/css/components.css` (Schrift, Rundungen, Schatten; eigenes CSS ist in CookieYes nur in der Bezahlversion möglich). Farben im Banner aus den Tokens: Navy, Weiß, Mist, Silver, Off-White, Green Deep.

## Ladezeit

Lighthouse 04.12.2026 (Live, mit Hoster-Cache): Startseite mobil Leistung 97–98, sonst überall 100. Maßnahmen: Hero-Bild priorisiert mit passenden Größen, `tokens.css` direkt in der Seite, Brevo-Skripte im Frontend entfernt (Plugin), Kontraste der Etiketten ≥ 4,5:1.
