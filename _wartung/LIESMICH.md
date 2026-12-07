# _wartung – Master-Kopien aller Unterrichts-Standards

Dieser Ordner ist die **eine Quelle** für alle Regeln, Bausteine und Werkzeuge der vier
claude.ai-Projekte. Geändert wird nur hier (per Pull Request aus dem Wartungs-Projekt).
Die Projekte holen sich die Dateien über die GitHub-Synchronisation von claude.ai.

> Der Ordner ist öffentlich abrufbar (GitHub Pages mit `.nojekyll`), erscheint aber nicht
> auf der Startseite. Er enthält nur Anweisungen und Werkzeuge – keine Schülerdaten,
> keine Passwörter.

## Aufbau

| Ordner | Inhalt |
|---|---|
| `allgemein/` | `anweisung_lernseiten.txt`, `wiederkehrende_fehler_checkliste.md`, `kernkompetenzen.md`, `baustein_gruppencheck.html`, `pruefe.py`, `baustein_mathjax_notfall.js`, `baustein_navigation.html`, `baustein_schritt_fuer_schritt.html`, `baustein_rueckblick_klassenarbeit.html`, `baustein_story.html`, `baustein_formeltool.html`, `baustein_dauerspeicher.html` |
| `geodreieck/` | `geodreieck_baustein.html` |
| `unterrichtsvorbereitung/` | `anweisung_C_unterrichtsvorbereitung.md` |
| `geogebra/` | Baukasten (`css.txt`, `helfer.js`, `bauer.py`, `koord.py`, `test.js`, `LIESMICH.md`) und `anweisung_geogebra_projekt.md`, `geogebra_befehle_geprueft.md`, `geogebra_roadmap.md`, `projekt_aufbau.md` |
| `exam/` | `anweisung_exam.md`, `baustein_exam.html` (EXAM-Engine), `exam_bauen.py`, `projektanweisung_exam.md` |
| `plan/` | Entscheidungen und Versionen (`plan_navigation_impressum.md`) und Entwürfe. Offene Punkte, Ideen und Erledigtes stehen im privaten Cockpit (`allgemein/cockpit_regel.md`), nicht im öffentlichen Repo |
| `PROJEKT-LANDKARTE.md` | welche Datei in welches Projekt gehört |
| `anweisung_wartung_projekt.md` | **die** Projektanweisung des Wartungs-Projekts (im Feld „Anweisungen" nur ein Verweis darauf) |
| `projektanweisungen.md` | Texte für das Feld „Projektanweisungen" der übrigen Projekte (kurzer Verweis auf `_wartung/`) |

## Welches Projekt synchronisiert welche Ordner?

| claude.ai-Projekt | Ordner auswählen |
|---|---|
| **Unterrichtsvorbereitung** | `allgemein`, `geodreieck`, `unterrichtsvorbereitung` |
| **HTML erzeugen** | `allgemein`, `geodreieck` |
| **Debugging** | `allgemein`, `geodreieck` |
| **GeoGebra** | `allgemein`, `geogebra` |
| **WEB EXAM** | `allgemein`, `exam` |
| **Wartung Unterrichtsprojekte** | ganzer Ordner `_wartung` |

Stoffverteilungspläne und Lehrpläne liegen **nicht** hier – sie bleiben als eigene Uploads
in den Projekten.

## Einrichten (einmal pro Projekt)

1. Im Projekt die alten, von Hand hochgeladenen Kopien dieser Dateien löschen
   (sonst gibt es zwei Fassungen nebeneinander).
2. Projektwissen → „+" → **GitHub** → Repo `Szymczak75/Schule` → die Ordner aus der Tabelle
   oben anhaken → hinzufügen.

## Nach jeder Änderung

Pull Request mergen → in jedem betroffenen Projekt im Projektwissen auf
**„Synchronisieren"** tippen. Welche Projekte betroffen sind, steht in der Abschluss-
Checkliste jeder Änderung.

Die **Projektanweisungs-Texte** (das Feld „Projektanweisungen") synchronisieren sich nicht.
Bei GeoGebra, WEB EXAM und dem Wartungs-Projekt steht dort deshalb nur ein Verweis auf die Datei im Repo
(`anweisung_geogebra_projekt.md`, `projektanweisung_exam.md`, `anweisung_wartung_projekt.md`) – deren Änderungen wirken nach
„Synchronisieren". Von Hand eingesetzt werden muss nur noch ein geänderter Verweistext
(`projektanweisungen.md`).
