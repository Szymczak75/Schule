# PROJEKT-LANDKARTE

Diese Übersicht zeigt, welche Referenzdatei in welches reale Projekt gehört.

**Seit 16.10.2026 liegen alle Master-Kopien im Repo `Szymczak75/Schule` im Ordner
`_wartung/`.** Die Projekte binden die passenden Unterordner über die GitHub-Synchronisation
von claude.ai ein (siehe `_wartung/LIESMICH.md`). Nach einer Änderung genügt im Projekt
„Synchronisieren" – das Hochladen von Hand entfällt.

## Die realen Projekte

| Reales Projekt | GitHub-Ordner | Lernseiten-Anweisung | Fehler-Checkliste | `pruefe.py` | MathJax-Notfall | Navigationsleiste | Dach-Anweisung (.md) | Geodreieck-Baustein |
|---|---|---|---|---|---|---|---|---|
| **Unterrichtsvorbereitung** | `allgemein`, `geodreieck`, `unterrichtsvorbereitung` | ja | ja | ja | ja | ja | ja (`anweisung_C_unterrichtsvorbereitung.md`) | ja |
| **HTML erzeugen** | `allgemein`, `geodreieck` | ja | ja | ja | ja | ja | — (nicht nötig) | ja |
| **Debugging** | `allgemein`, `geodreieck` | ja | ja | ja | ja | ja | — (nicht nötig) | ja |
| **GeoGebra** (Bedienungsseiten) | `allgemein`, `geogebra` | ja | ja | ja | — (steckt in `helfer.js`; liegt über `allgemein` trotzdem mit an, schadet nicht) | ja (`bauer.py` setzt sie; Datei muss mit nach `/tmp/gg/`) | — | — (nicht nötig) |
| **WEB EXAM** (bewertete Tests, ein Chat je Test) | `allgemein`, `exam` | nur Farbschema/Anrede (2.2, 3.7) | — | ja (Regel `EXAM`) | nur bei Formeln | **nein** (EXAM-Seiten haben keine Leiste) | `anweisung_exam.md` | — |
| **Wartung Unterrichtsprojekte** | ganzer Ordner `_wartung` | alles | | | | | | |

**Allgemeine Dateien** (`_wartung/allgemein/`: Lernseiten-Anweisung, Fehler-Checkliste,
Kernkompetenzen (`kernkompetenzen.md`, seit 12.11.2026), Gruppen-Check-Baustein (`baustein_gruppencheck.html`, seit 13.11.2026), `pruefe.py`, MathJax-Notfall, Navigationsleiste, Schritt-für-Schritt-Vorlage,
Rückblick-KA-Vorlage, Story-Vorlage und Formeltool, seit 22.11.2026) sind in allen Projekten **identisch** und werden nur hier
geändert.

## Nur im Projekt „GeoGebra" (`_wartung/geogebra/`)

Die Master-Kopie liegt hier, damit eine Änderung an allgemeinen Regeln (z. B. Farbschema,
`.frac`-CSS, Notfall-Anzeige, Speicherregel) auch im Baukasten nachgezogen werden kann.

| Datei | Zweck | Muss bei allgemeinen Änderungen mitgeprüft werden? |
|---|---|---|
| `anweisung_geogebra_projekt.md` | **die** Projektanweisung von „GeoGebra" – im Feld „Anweisungen" steht nur ein Verweis darauf (seit 21.11.2026); Änderungen wirken nach „Synchronisieren" | ja, wenn sie eine allgemeine Regel zusammenfasst („Die harten Formatregeln") |
| `css.txt` | Stylesheet des Baukastens | **ja** – Farben, Schriftgrößen, `.frac`, `svg`-Selektoren |
| `helfer.js` | JS-Helfer inkl. MathJax-Notfall-Anzeige | **ja** – Notfall-Anzeige muss mit `baustein_mathjax_notfall.js` übereinstimmen; Speicherregel |
| `bauer.py` | Seiten-Bauer (Meta-Tags, Farbschemata, T-Rex, Navigationsleiste) | **ja** – Meta-Tags, Farbschemata; liest `baustein_navigation.html`, `baustein_dino.html` und `baustein_dauerspeicher.html` aus `/tmp/gg/` |
| `koord.py` | Koordinatensystem-SVGs | ja – Regeln für Koordinatensysteme |
| `test.js` | Browsertest (Playwright) | selten |
| `LIESMICH.md` | Bedienungsanleitung des Baukastens | bei Baukasten-Änderungen |
| `geogebra_befehle_geprueft.md` | geprüfte Tastenfolgen und Befehle | nein (fachlich) – Änderungen aus dem GeoGebra-Projekt bitte melden, damit sie hier per PR landen |
| `geogebra_roadmap.md` | Stand der Reihe, Entscheidungen | nein – aber Abschnitt „Für das Wartungs-Projekt" lesen |
| `projekt_aufbau.md` | Einrichtungsanleitung des Projekts | selten |
| `beispiel_bauskript.py`, `beispiel_plan.json`, `beispielseite.html` | freiwilliges Anschauungsmaterial (liegen **nicht** in `_wartung`) | nach Baukasten-Änderung neu erzeugen |
| Stoffverteilungspläne | Lehrplan-Check (eigene Uploads im Projekt) | nein |

**Achtung Schreibrecht:** Über die GitHub-Synchronisation ist das Projektwissen
schreibgeschützt. Fachliche Funde aus dem GeoGebra-Projekt (Roadmap, geprüfte Befehle)
werden deshalb hier im Wartungs-Projekt per PR eingetragen.

**Nicht mehr gebraucht:** `ANHANG_B_neu.md` – der Text steht als ANHANG B in
`anweisung_lernseiten.txt`.

## Nur im Projekt „WEB EXAM" (`_wartung/exam/`)

| Datei | Zweck | Bei Änderungen mitprüfen |
|---|---|---|
| `anweisung_exam.md` | Regeln für EXAM-Seiten, Vorbereitung, Durchführung, Erwartungshorizont, Bewertung | bei Änderungen an Farbschema/Anrede der Lernseiten-Anweisung |
| `baustein_exam.html` | EXAM-Engine (Sperre, Code + Initialen, Teil-Typen, PDF mit `abgabe.json`) + Beispiel-Inhalt | Versionsnummer **und** `EXAM_VERSION` in `pruefe.py`; Code-Muster gleich in `intern/EXAM/vorbereitung.html` |
| `exam_bauen.py` | setzt den Block `var EXAM = {…};` und die Meta-Angaben in den Baustein | selten |
| `exam_auswerten.py` | Vorbewertung aus den Abgabe-PDFs, Excel aus der Vorlage, Gesamt-PDF mit Korrekturen | Code-Muster wie im Baustein; Zellen der Vorlage |
| `Punkteerfassung_Vorlage.xlsx` | leere Excel-Vorlage „Punkteerfassung" der Lehrkraft | bei geänderter Vorlage: Zellen in `exam_auswerten.py` prüfen |
| `projektanweisung_exam.md` | **die** Projektanweisung von „WEB EXAM" – im Feld „Anweisungen" steht nur ein Verweis darauf; Änderungen wirken nach „Synchronisieren" | bei neuer Datei oder neuem Ablaufschritt |

Auf der Website (nicht in `_wartung`): `intern/EXAM/vorbereitung.html` (Codes, Freischaltcode,
Link, QR-Code für jeden Test) und die Testseiten `intern/EXAM/<fach>/<klassenordner>/*_exam.html`.
**Erwartungshorizonte liegen nie im Repo** (öffentlich) – nur im Projekt „WEB EXAM".

## Nur noch EINE Lernseiten-Anweisung
Alle vier Projekte nutzen dieselbe Lernseiten-Anweisung (`anweisung_lernseiten.txt`).
Sie enthält u. a. `thema_rbka.html` (Rückblick Klassenarbeit) und den ausführlichen
Koordinatensysteme-Abschnitt – das Debugging-Projekt braucht das mit, weil es auch
rbka-Seiten korrigiert. Es gibt keine abweichende Variante mehr.

Aufbau: TEIL 0 der Anweisung ist die Kurzfassung der härtesten Pflichtregeln, TEIL 1–10 die
Ausführung (TEIL 6: Zustand im `sessionStorage`, seit 16.10.2026), TEIL 11 das Prüfwerkzeug
`pruefe.py`, ANHANG A Geodreieck, ANHANG B „GeoGebra in diesen Projekten".

**Achtung Dateiname:** Die Anweisung heißt überall `anweisung_lernseiten.txt` (nicht `.md`).

## Fehler-Checkliste
`wiederkehrende_fehler_checkliste.md` gehört in **alle** Projekte. Sie enthält den
achtstufigen Prüf-Ablauf und die real wiederholt aufgetretenen Fehler. Sie ersetzt die
Anweisung nicht, sondern ist die Prüf-Brille davor – bei Widerspruch gilt
`anweisung_lernseiten.txt`.

Damit sie in jedem Chat auch wirklich gelesen wird, muss sie in den **Projektanweisungs-
Texten** der realen Projekte namentlich genannt werden (Textbausteine siehe unten). Das
kann nur der Nutzer selbst in den Projekteinstellungen auf claude.ai eintragen.

### Textbaustein für die Projektanweisung „Debugging"
> Vor jeder Korrektur lese ich `wiederkehrende_fehler_checkliste.md`, lasse `pruefe.py` über
> die gemeldete Datei laufen und prüfe sie gegen die dort gesammelten wiederkehrenden Fehler –
> auch wenn der Nutzer nur einen einzelnen Bug gemeldet hat.

### Textbaustein für „HTML erzeugen" und „Unterrichtsvorbereitung"
> Vor der Ausgabe jeder Seite gehe ich `wiederkehrende_fehler_checkliste.md` durch
> (Prüf-Ablauf in acht Durchgängen), lasse `pruefe.py` darüber laufen und stelle sicher, dass
> keiner der dort gelisteten wiederkehrenden Fehler in der neuen Seite steckt. Seiten mit
> Formeln bekommen am Skriptende die Notfall-Anzeige aus `baustein_mathjax_notfall.js`.

### Textbaustein „Schritt für Schritt" für „HTML erzeugen" und „Unterrichtsvorbereitung"
> Steht „Schritt für Schritt" in der Anfrage, baue ich eine `_sfs`-Seite
> (`typ="Schritt für Schritt"`) aus `baustein_schritt_fuer_schritt.html` und ersetze nur die
> mit ANPASSEN markierten Teile (Lernseiten-Anweisung TEIL 2.7).

### Textbaustein „Rückblick Klassenarbeit" für „HTML erzeugen" und „Unterrichtsvorbereitung"
> Lädt der Nutzer eine Klassenarbeit hoch und wünscht einen Rückblick bzw. eine Nacharbeit,
> baue ich eine `_rbka`-Seite (`typ="Rückblick KA"`) aus
> `baustein_rueckblick_klassenarbeit.html` und schreibe nur den Datenblock `ANPASSEN`
> (Lernseiten-Anweisung TEIL 2.8). Vorbereitung auf eine Arbeit ist `_kavb`.

### GeoGebra
Die Projektanweisung `anweisung_geogebra_projekt.md` (synchronisierte Datei, im Feld nur ein
Verweis) nennt beide Dateien und `pruefe.py` bereits – kein zusätzlicher Textbaustein nötig.

## Prüfwerkzeug `pruefe.py`
Ein Programm, das die maschinell prüfbaren Punkte der Fehler-Checkliste über fertige Seiten
laufen lässt. **Identisch in allen Projekten**, geändert wird es nur hier. Im
GeoGebra-Projekt ist es Teil des Baukastens (`/tmp/gg/pruefe.py`), in den anderen Projekten
wird es einfach ins Arbeitsverzeichnis geschrieben (Lernseiten-Anweisung TEIL 11).

## MathJax-Notfall-Anzeige
`baustein_mathjax_notfall.js` wird in jede Seite mit Formeln **hineinkopiert** (nicht
verlinkt). Im GeoGebra-Projekt steckt derselbe Code am Ende von `helfer.js` – bei einer
Änderung **beide** Stellen nachziehen.

## Navigationsleiste
`baustein_navigation.html` (Ordner `allgemein`) wird in jede Seite **hineinkopiert**, vor den
T-Rex (Lernseiten-Anweisung TEIL 3.6). Im GeoGebra-Projekt setzt `bauer.py` sie automatisch.
`pruefe.py` erkennt den Block an den Kommentarzeilen und kennt die aktuelle Fassung
(`NAV_VERSION`). Bei einer Änderung am Baustein: Versionsnummer im Kopfkommentar **und**
`NAV_VERSION` erhöhen, danach die Website-Seiten per Nachrüst-Skript aktualisieren.
Feedback-Adresse und Startseiten-Adresse stehen nur im Baustein.

## Schritt-für-Schritt-Vorlage
`baustein_schritt_fuer_schritt.html` (Ordner `allgemein`) ist eine vollständige Vorlage für
`_sfs`-Seiten (Lernseiten-Anweisung TEIL 2.7): BAUSTEIN-CSS, Schritt-für-Schritt-Engine,
MathJax-Notfall und Navigationsleiste sind darin enthalten. `pruefe.py` kennt die
Engine-Fassung (`SFS_VERSION`). Bei einer Änderung an CSS oder Engine: Versionsnummer in
beiden Kopfkommentaren **und** `SFS_VERSION` erhöhen, danach die `_sfs`-Seiten nachziehen
(derzeit `steckbrief_sfs`, `extrempunkte_berechnen_sfs`, `wendepunkte_berechnen_sfs`).
Der Hub (`build_hub.py`) zeigt `typ="Schritt für Schritt"` mit 🪜 in der Spalte Übung.
Im GeoGebra-Projekt gibt es diese Seitenart nicht.

## Rückblick-KA-Vorlage
`baustein_rueckblick_klassenarbeit.html` (Ordner `allgemein`) ist eine vollständige Vorlage für
`_rbka`-Seiten (Nacharbeit einer zurückgegebenen Klassenarbeit, Lernseiten-Anweisung TEIL 2.8):
BAUSTEIN-CSS, Schreibhilfen, Rückblick-KA-Engine, MathJax-Notfall und Navigationsleiste sind
darin enthalten; pro Klassenarbeit wird nur der Datenblock `ANPASSEN` geschrieben.
`pruefe.py` kennt die Engine-Fassung (`RBKA_VERSION`). Bei einer Änderung an CSS oder Engine:
Versionsnummer in den Kopfkommentaren **und** `RBKA_VERSION` erhöhen, danach die
`_rbka`-Seiten nachziehen (derzeit `bruch_dezimal_rbka` und `rueckblick_KA/rationale_zahlen_rbka`, beide v4; `rationale_zahlen_ka1_rbka` ist seit 13.11.2026 nur noch Weiterleitung). Oberstufen-Klausurnacharbeit mit eigenem Aufbau (`klausur1_q1_lk_rbka`, `klausur_fehler_rbka`) behält `typ="Rückblick"`. Der Hub (`build_hub.py`) zeigt
`typ="Rückblick KA"` mit 📋 und `typ="KA-Vorbereitung"` (`_kavb`) mit 🎯.

## Story-Vorlage
`baustein_story.html` (Ordner `allgemein`) ist eine vollständige Vorlage für `_story`-Seiten
(Escape Room, Adventskalender, Detektivgeschichte, Lernseiten-Anweisung TEIL 2.11): BAUSTEIN-CSS,
Formeltool, Schreibhilfen, Story-Engine, MathJax-Notfall und Navigationsleiste sind darin
enthalten; pro Story wird nur der Datenblock `ANPASSEN` geschrieben. `pruefe.py` kennt die
Engine-Fassung (`STORY_VERSION`). Bei einer Änderung: Versionsnummer im Kopfkommentar **und**
`STORY_VERSION` erhöhen, danach die `_story`-Seiten nachziehen (derzeit keine). Der Hub
(`build_hub.py`) zeigt `typ="Story"` mit 🗝️ in der Spalte Übung.

## Formeltool
`baustein_formeltool.html` (Ordner `allgemein`) kommt unverändert in den `<head>` jeder Seite, auf
der Brüche oder Terme eingegeben werden (Lernseiten-Anweisung TEIL 4.7) – als getrennte
Zähler/Nenner-Felder oder als Formeltool. Er steckt auch in `baustein_story.html`. Bei einer
Änderung: Versionsnummer **und** `FT_VERSION` in `pruefe.py` erhöhen und den Block in der
Vorlagen mitziehen, die ihn enthalten: `baustein_story.html`, `baustein_rueckblick_klassenarbeit.html`
(ab v6), `baustein_schritt_fuer_schritt.html` (ab v3) und `exam/baustein_exam.html` (ab v1.3).

## Dauer-Speicher
`baustein_dauerspeicher.html` (Ordner `allgemein`, seit 07.12.2026) steht unverändert direkt nach
`<meta charset>` in jeder Seite, die `sessionStorage` benutzt (Lernseiten-Anweisung TEIL 6.2): Er
hält den Stand 7 Tage im `localStorage` des iPads, damit nichts verloren geht, wenn iPadOS Safari
im Hintergrund beendet. Nie in EXAM-Seiten. Enthalten in `baustein_story.html`,
`baustein_rueckblick_klassenarbeit.html`, `baustein_schritt_fuer_schritt.html`; der GeoGebra-
Baukasten (`bauer.py`) liest ihn aus `/tmp/gg/`. Bei einer Änderung: Versionsnummer **und**
`DS_VERSION` in `pruefe.py` und `nachruesten_dauerspeicher.py` erhöhen, Vorlagen mitziehen,
Website per `nachruesten_dauerspeicher.py` aktualisieren.

## Geodreieck
Der Baustein ist für die drei Unterrichts-Projekte identisch. Er heißt jetzt überall
**`geodreieck_baustein.html`** – so, wie ANHANG A der Anweisung ihn nennt (die frühere
Wartungs-Kopie hieß `baustein_geodreieck.html`; die Namensabweichung ist damit erledigt).
Das GeoGebra-Projekt braucht ihn nicht. Der Baustein hält den Zustand bewusst nur im
JS-Speicher (Entscheidung 16.10.2026).

> Offener Punkt (nicht dringend): Die Demo-Seite des Bausteins selbst hält die heutigen
> Regeln nicht ein (eigene Blautöne, `font-size` .85em/.9rem, veralteter Beschreibungstext
> „Dreh-Griff" im Abschnitt 2). Der Baustein-Code (`mountGeodreieck`, `.geo-*`) ist davon
> nur bei `.geo-hint`/`.geo-rot-hint` (Schrift unter 1rem) betroffen. Bei der nächsten
> Geodreieck-Änderung mit bereinigen.

## Dach-Anweisung (.md)
Nur das Projekt „Unterrichtsvorbereitung" hat zusätzlich die übergeordnete
Dach-Anweisung `anweisung_C_unterrichtsvorbereitung.md` (Lehrer-Website /
Schüler-Website / Planungs-Docx). Die anderen Projekte brauchen sie nicht.

## Erinnerung nach jeder Änderung
PR mergen → in den betroffenen Projekten „Synchronisieren". Geänderte
Projektanweisungs-Texte weiterhin von Hand ins Feld „Projektanweisungen" kopieren.
