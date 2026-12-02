# Cockpit-Regel: Stand, To-dos, Unterricht, Ideen (verbindlich, alle Projekte)

*Seit 02.12.2026. Gilt in jedem Projekt (Unterrichtsvorbereitung, HTML erzeugen, Debugging,
GeoGebra, WEB EXAM, Wartung).*

## Was das Cockpit ist
Ein **privates** Claude-Artefakt der Lehrkraft: **„Mein Cockpit“**.
- Slug: `44fd7fe0-7389-46ef-9e41-8b5f54b84c84`
- Link: https://claude.ai/artifact/9X7cibDKQaNMaJKHenJZsR

Nur die Lehrkraft kann es öffnen, deshalb darf der Slug hier im Repo stehen. Das Cockpit ist der
**einzige Ort** für offene Punkte, laufende Unterrichtsarbeiten, Ideen und Erledigtes. Das Repo
ist öffentlich, und wegen `.nojekyll` liefert die Website auch `_wartung/` aus. Deshalb:
**To-dos, Ideen und Unterrichtsvorhaben nie ins Repo schreiben** (auch nicht in den Plan) und
nichts aus dem Cockpit ins Repo kopieren.

## Zugriff
Mit den Artefakt-Datenbank-Werkzeugen und dem Slug oben: `db_query` / `db_list` / `db_get` zum
Lesen, `db_write` zum Schreiben. Eine Datenbank-Operation nach der anderen. Jede Änderung an
einem bestehenden Eintrag braucht `ifVersion`, also vorher lesen. Sind die Werkzeuge in einem
Chat nicht verfügbar, sag das in einer Zeile und nenne am Ende, was einzutragen wäre.

## Datenmodell
Sammlung `eintraege`, ein Dokument je Eintrag. Die Kennung ist frei, aber sprechend:
`u-…` Unterricht, `s-…` Seite in Arbeit, `p-…` Projekt, `i-…` Idee, `pr-<Nummer>` Pull Request.

| Feld | Werte / Bedeutung |
|---|---|
| `titel` | kurz, was zu tun ist (Pflicht) |
| `bereich` | `unterricht` · `seite` (Seite in Arbeit, noch nicht im Repo) · `projekt` · `idee` · `pr` |
| `datei` | bei `seite`: Dateiname, z. B. `integral_ds2_ls.html` |
| `status` | `offen` · `arbeit` (in Arbeit) · `bereit` (fertig zum Schreiben, nur bei `art: ka`) · `zurueck` (zurückgestellt) · `erledigt` |
| `art` | `ka` für Klassenarbeiten und Klausuren, sonst leer |
| `termin` | `JJJJ-MM-TT`: Datum der Stunde, Abgabe oder KA bzw. Erinnerung |
| `erledigt` | `JJJJ-MM-TT`, wenn erledigt; sonst leer |
| `projekt` | Unterrichtsvorbereitung · HTML erzeugen · Debugging · GeoGebra · WEB EXAM · Wartung |
| `klasse`, `fach` | z. B. `7b`, `EF`, `Mathe`, `Bio` |
| `notiz` | ein bis drei Sätze Kontext |
| `nr` | PR-Nummer (die Seite baut den Link selbst) |
| `link` | nur `https://…` |
| `erstellt` | `JJJJ-MM-TT` |
| `quelle` | `claude` oder `ich` (von der Lehrkraft angelegt) |

Dazu das Dokument `meta/stand` mit `aktualisiert` (TT.MM.JJJJ) und `von` (Projektname).

## Wann Claude das Cockpit pflegt
1. **Zu Beginn eines Chats** die offenen Einträge lesen, die zum Thema passen (gleiches
   Projekt, gleiche Klasse oder gleiches Fach). Nur erwähnen, was für die aktuelle Aufgabe zählt.
   Die Liste nicht unaufgefordert ausbreiten.
2. **Neues entsteht:** Nennt die Lehrkraft etwas „für später“, wird eine Arbeit zurückgestellt,
   bleibt ein Teil offen oder entsteht eine Idee, legst du einen Eintrag an.
3. **Unterricht:** Wird eine Stunde, Reihe, ein Test oder eine KA vorbereitet, legst du einen
   Eintrag `unterricht` mit `klasse`, `fach` und `termin` an, falls bekannt, Status `arbeit`.
   Ist die Vorbereitung fertig (PR gemergt oder Material geliefert), setzt du ihn auf `erledigt`.
   **Klassenarbeiten und Klausuren** (`art: ka`, `termin` = Tag der Arbeit) haben drei Stufen:
   `offen` (noch vorbereiten) → `arbeit` (in Arbeit) → `bereit` (fertig zum Schreiben). Wird die
   Arbeit in einem Chat erstellt, setzt du `arbeit`. Steht sie (Aufgaben, Erwartungshorizont bzw.
   EXAM-Seite fertig), setzt du `bereit`. Ist der Termin vorbei, ist sie `erledigt`: Das Cockpit
   setzt das beim Öffnen selbst (`erledigt` = Termin, `auto: true`). Liest ein Chat eine
   vergangene, noch offene KA, setzt er sie ebenso. Korrektur und Rückgabe werden nicht verfolgt.
   Neue KA-Termine, die die Lehrkraft nennt, legst du sofort an (Kennung `u-ka-…`).
   **Seiten in Arbeit:** Sobald ein Chat eine neue oder geänderte Seite im Chat zeigt
   (TEIL 0 Nr. 26: erst zeigen, nach dem OK per PR), legt er sofort einen Eintrag `seite` an:
   `titel`, `datei`, `klasse`, `fach`, `projekt`, Status `arbeit`, Kennung `s-<dateiname ohne .html>`.
   Mit dem PR trägt er dort `nr` ein; der automatische PR-Abgleich setzt den Eintrag nach dem
   Merge auf `erledigt`. Verwirft die Lehrkraft die Seite, setzt der Chat `zurueck`.
4. **Pull Requests:** Beim Öffnen `pr-<Nr>` mit Status `offen` und `projekt` anlegen. Ist er
   gemergt, Status `erledigt` und das Merge-Datum eintragen. Ein PR, der einen Eintrag
   abschließt, schließt auch diesen Eintrag (Status `erledigt`, in `notiz` „→ PR #…“).
5. **PR-Abgleich:** Eine geplante Aufgabe („Cockpit: PR-Abgleich“, 7–21 Uhr alle zwei
   Stunden) setzt gemergte PRs und die zugehörigen Seiten auf `erledigt`, trägt fehlende PRs
   nach und schließt vergangene KAs ab. Wartungs-Chats prüfen zu Beginn trotzdem kurz.
6. **Am Ende jedes Chats**, in dem sich etwas geändert hat: `meta/stand` aktualisieren und in
   der Antwort eine Zeile nennen, z. B. „Cockpit: 2 neu, 1 erledigt.“

## Grenzen
- Einträge mit `quelle: ich` nie ohne Rückfrage löschen oder umformulieren. Abhaken ist erlaubt,
  wenn die Arbeit nachweislich erledigt ist.
- Nichts löschen, was erledigt ist: Erledigtes bleibt als Verlauf stehen.
- Keine Schülernamen, Noten oder anderen personenbezogenen Daten, auch nicht privat.
- Keine Inhalte aus dem Cockpit in Dateien, Seiten oder PRs im Repo übernehmen.
