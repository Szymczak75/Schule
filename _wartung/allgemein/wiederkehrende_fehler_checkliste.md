# Wiederkehrende Fehler auf Lernseiten – Prüf-Ablauf & Checkliste

**Gilt für alle vier Projekte** (Unterrichtsvorbereitung, HTML erzeugen, Debugging, GeoGebra).
Ergänzt `anweisung_lernseiten.txt` – bei Widerspruch gilt die Anweisung, diese Datei
ist die Prüf-Brille davor. Das Programm `pruefe.py` prüft die maschinell prüfbaren Punkte
dieser Liste automatisch (Lernseiten-Anweisung TEIL 11); die übrigen bleiben Handarbeit.

Grundlage: Vollständigkeits-Check von 13 EF-Seiten zur Analytischen Geometrie
(`besondere_figuren_ls/_ue`, `vektoren_punkte_laenge_kollinear_ls/_ue`,
`punkt_D_eines_besonderen_Vierecks_ue`, `koordinatensystem_3d_ue`,
`parameterform_gerade_ls`, `geraden_lagebeziehung_ls/_ue`, `geraden_lage_raum_ls`,
`bewegungen_modellieren_ls/_ue`, `koordinatengeometrie_rueckblick_ls`) am 04.09.2026,
ergänzt um die Funde aus dem Aufbau der GeoGebra-Reihe (Klasse 7 bis Q1, 37 Seiten,
September 2026).
Die Punkte unter „Auf praktisch jeder Seite" waren auf mehreren Seiten gleichzeitig verletzt.

**Wann diese Datei zu lesen ist:** vor jeder Korrektur und vor jeder Abgabe einer neuen
Seite – auch dann, wenn nur ein einzelner Bug gemeldet wurde.

---

## TEIL 1 – Prüf-Ablauf (in dieser Reihenfolge durchgehen)

**Schritt 0:** `python3 pruefe.py seite.html` laufen lassen. Alles, was als FEHLER kommt,
landet direkt auf der Korrekturliste. Danach die acht Durchgänge von Hand – das Programm
ersetzt sie nicht.

Jede Seite wird in acht Durchgängen geprüft. Erst wenn ein Durchgang sauber ist, kommt
der nächste. Gefundene Fehler werden gesammelt und am Ende gemeinsam korrigiert – nicht
nach jedem Fund einzeln umgebaut.

**1. Kopf & Meta**
Alle sieben Pflicht-Meta-Tags gesetzt und gefüllt (`description`, `keywords`, `typ`,
`klasse`, `fach`, `oberthema`, `thema`)? Passt `typ` zum Dateinamen-Suffix (`_sfs` ↔
`Schritt für Schritt`, `_rbka` ↔ `Rückblick KA`, `_kavb` ↔ `KA-Vorbereitung`, `_story` ↔ `Story`)? Passt `klasse`
zur restlichen Reihe? In Mathematik: Meta-Tag `kernkompetenzen` mit allen genutzten Kürzeln
aus `kernkompetenzen.md`, keins aus einem späteren Jahrgang? Bei `_story` (jedes Fach):
`kernkompetenzen` und `voraussetzungen` (was für die Rätsel gebraucht wird, Semikolon),
bei Adventskalendern auch `jahr` (TEIL 2.11)? MathJax-Block exakt wie vorgeschrieben eingebunden? Keine weitere
externe Ressource außer MathJax – auch kein Google Fonts (Links `<a href>` zählen nicht)?

**2. Farbschema & Typografie**
Sind exakt die verbindlichen Hex-Werte verwendet (kein eigener Orange-/Blauton)? Passt das
Farbschema zum Aufgabentyp (Erarbeitung orange, Übung blau, Wissenstest grau/dunkelblauer
Rand)? Sind Tipps und Musterlösungen in Amber? Gibt es irgendwo eine `font-size` unter
`1rem` – auch in Tabs, Tipp-Boxen, MC-Buttons, Feedback-Zeilen und Badges?

**3. Kartengerüst**
Sind die Aufgabentypen auf getrennten, umschaltbaren Karten? Hat die Übung/der Wissenstest
eine Auswertungskarte **und** eine Wiederholungskarte (vorletzte Karte) – in Mathematik
bevorzugt zu einer Kernkompetenz? Braucht mindestens eine normale Aufgabe eine Kernkompetenz
als Rechenschritt? Haben `_rb`/`_kavb` die Karte „Wiederholung · Kernkompetenzen" (mindestens
drei Kürzel) und `_rbka` die Karte „🧠 Fit bleiben" (`KA.kern`)? Hat eine `_story` je Karte
Haupträtsel, genau zwei Umwege und ein eindeutiges Codewort, einen Freischaltcode für die
Lehrkraft, und tragen – bei „Ja“ zur Kernkompetenz-Abfrage (TEIL 2.9) – mindestens ein Drittel
der Haupträtsel eine Kernkompetenz (`kk`) – ohne
dass sie den SuS angezeigt wird? Hat jede
Oberstufen-Aufgabenkarte unter dem Titel die `.op-tags`-Zeile mit Hilfsmittel- und
Lösungsart-Kennzeichnung? Beginnt jede Aufgabe mit einem Operator der NRW-Liste, und passt
er zum Badge (Anweisung 3.2a)? Gibt es einen „Weiter"-Button – und wenn ja, mit echtem Ziel?
Beginnt jede Karte, die auf der vorigen aufbaut, mit „Wo wir gerade stehen"? Sind alle
Aufgaben ausformuliert (keine Tabellen-Stichworte)? Steht die Navigationsleiste
(`baustein_navigation.html`) unverändert vor dem T-Rex, außerhalb von `<main>`? Steht ein
Ablaufplan als eingeklappter `<details class="plan">`-Block über der Reiterleiste – nicht
unten auf einer Karte? Trägt er `data-stunde` und je Zeile `data-min`, und bleiben die
Phasen bis zur Präsentation bei höchstens 70 % (Anweisung 2.12, 3.8)? Hat jede vereinbarte
Zielvorgabe eine Karte? Gibt es auf der Lernseite 🪜 Umweg, ⏩ Abkürzung und 🚀 Profi-Material?
Sind EA- und PA-Ersatz eigene Aufträge?

**4. Aufgaben- und Antwortlogik**
Hat jede Eingabe einen erreichbaren Prüfen-Button? Werden MC-Optionen beim Laden einmal
gemischt, und zwar **vor** den Klick-Bindungen? Sind `data-ok`/`data-c` wahrheitsgemäß
gesetzt (nie invertiert und im Prüf-Code kompensiert)? Hängt keine Auswertung an einem
festen Index? Bleiben Zuordnungen nach dem Prüfen sichtbar und gesperrt? Werden Dezimalzahl
und gleichwertiger Bruch akzeptiert, haben gerundete Werte eine Toleranz? Ist keine
JS-Funktion doppelt definiert? Werden Brüche oder Terme eingegeben – dann wie beim Erstellen
abgefragt (getrennte Felder oder Formeltool) und aus `baustein_formeltool.html`, nicht
nachgebaut (Anweisung 4.7)? Bei Bruchrechnung Klasse 5–10: kein einfaches Textfeld, in das ein
Bruch getippt werden kann – nur Formeltool oder getrennte Felder (`FTBRUCH`)?

**5. Feedback, Tipps, Musterlösung**
Sattes Grün/Rot mit weißer Schrift statt Pastell? Verrät die Rückmeldung nicht sofort die
Lösung? Ist der Tipp-/Musterlösungs-Block vor dem ersten Prüfen `display:none`? Nehmen die
gestuften Tipps die Rechnung nicht vorweg? Gibt es nach einem Fehler einen Leeren-Button –
bleibt keine Aufgabe dauerhaft gesperrt? Verrät kein Beispiel, kein Platzhalter und kein
Kontrollbild die Lösung (die vier Varianten, Teil 2 Nr. 14)?

**6. Formeln & Rendering**
Wird Feedback mit Formeln per `innerHTML` **plus** `MathJax.typesetPromise()` gesetzt (nie
`textContent`), und ist der Aufruf abgesichert (`if (window.MathJax && …)` + `try/catch`)?
Ist die Notfall-Anzeige (`MATHJAX-FALLBACK`) am Skriptende? Stehen keine literalen
LaTeX-Reste (`\;`, `\quad`, `\\`) außerhalb von `\(…\)`? Kein `\color{…}` in Formeln? Keine
globale `svg`-Regel, keine Nachfahren-Regel `.xyz svg`, keine Größenregel auf
`mjx-container`, keine `em`-Ketten? `.frac` nur mit Kind-Selektoren?

**7. Grafiken**
Ist jede Grafik ein eigenes SVG, angesprochen über den Kind-Selektor (`.kos > svg`,
`.figur > svg`)? Haben Koordinatensysteme Achsenbeschriftung, mindestens eine Einheit je
Achse und Pfeilspitzen? Werden keine externen Dateien referenziert, die neben der HTML gar
nicht existieren?

**8. Layout & Abschluss**
Bei 768px kein horizontales Scrollen, keine Überläufe? Flip-Cards mit `min-height` an der
längeren Seite? Zustand in einem Status-Objekt und per `sessionStorage` mit eigenem
Seitenschlüssel gesichert? Nach Neuladen vollständig wiederhergestellt (inkl.
MC-Reihenfolge und Timer)? Zugriffe in `try/catch`? Dauer-Speicher (`baustein_dauerspeicher.html`)
direkt nach `<meta charset>`, außerhalb davon kein `localStorage` (TEIL 6.2)? Neue oder
überarbeitete Seite mit vollem Schutz (Stufe 2), nicht mit dem Stufe-1-Baustein (TEIL 6.1)? Dino aus
`baustein_dino.html` vorhanden (nicht das 🦖-Emoji)? Lehrplan-Check gemacht – auch für falsche Antwortoptionen? Zum Schluss die
Fehlerliste in Teil 2 einmal komplett gegenlesen.

---

## TEIL 2 – Fehlerliste

### Auf praktisch jeder Seite verletzt

**1. MC-Optionen nicht gemischt.** Die richtige Antwort stand fast immer an erster Stelle.
Lösung: Fisher-Yates einmal beim Laden – und zwar **vor** allen Klick-Bindungen –,
Reihenfolge danach stabil halten; die Auswertung nie an einem festen Index festmachen,
sondern am `data-ok`/`data-c`-Attribut bzw. am Wahrheitswert im `onclick`.

**2. Schriftgrößen unter 16px** (0.72–0.95rem in Tabs, Tipps, MC-Buttons, Feedback).
Faustregel: keine `font-size` unter `1rem`.

**3. Kennzeichnung „mit/ohne Hilfsmittel" und „rechnerisch/grafisch" fehlte** auf allen
EF-Seiten komplett. Umgesetzt als `.op-tags`-Zeile unter jedem Aufgaben-Kartentitel.

**4. Amber-Farben für Tipps und Musterlösungen** (`#b8860b` / `#fdf3d9` / `#96690a`) wurden
nirgends verwendet – stattdessen Orange, Blau oder Grau.

**5. Freie Farbwahl statt der verbindlichen Hex-Werte.** Jede Seite hatte einen eigenen
Orange- bzw. Blauton (z. B. `#e07b1a`, `#d98324`, `#e8943c`, `#1565c0`, `#1976d2`).
Verbindlich sind Erarbeitung `#c97a2e`/`#a5611e`/`#fbeee0` und Übung
`#2f5fa6`/`#1f4680`/`#e6eefb`; dazu `--ink:#22303f`, Grün `#1e7d32`, Rot `#c1272d`.

### Häufig

**6. Toter „Weiter"-Button** (`href="#"`, `location.href='#'`) – auf neun Seiten. Entweder
ganz weglassen oder auf ein echtes Ziel legen (z. B. die Auswertungskarte).

**7. Pastellfeedback** statt sattem Grün/Rot mit weißer Schrift.

**8. Rückmeldung verrät die Lösung sofort** statt gestufter Tipps. Bewährtes Muster: kurzer
Hinweis im roten Feld + aufklappbare Musterlösung mit nachvollziehbarem Lösungsweg, die
erst nach einem Fehler erscheint.

**9. Musterlösung schon vor dem ersten Versuch aufklappbar** (Tipp-Block ohne
`display:none`). Immer erst nach dem Prüfen freigeben.

**10. Kein Leeren-Button**, Aufgaben nach einer falschen Antwort dauerhaft gesperrt.

**10a. Story: Umweg-Rätsel schlicht gestaltet** (nur `wahl`-Knöpfe), obwohl das Haupträtsel ein Gerät hat –
Umwege genauso schön gestalten wie das Haupträtsel (TEIL 3, Story-Engine v12).

**11. Aufklappbare Tipps nehmen die Rechnung vorweg** (z. B. bereits ausgerechnete
Teilvektoren, oder das Ergebnis des vorherigen Schritts im Tipp des nächsten).

**12. Literale LaTeX-Reste** wie `\;` oder `\quad` zwischen zwei `\(…\)`-Blöcken – stehen
außerhalb des Mathe-Modus und erscheinen als Text.

**13. Feedback per `textContent`** statt `innerHTML` + `MathJax.typesetPromise` – Formeln
bleiben ungerendert.

### Aus der GeoGebra-Reihe (September 2026) – gilt für alle Projekte

**14. Lösung im Beispiel, im Platzhalter oder im Kontrollbild verraten** – die häufigste
Rückmeldung der ganzen Reihe, in vier Varianten:
- **Beispiel:** Ein Eingabebeispiel war genau das Ergebnis der danebenstehenden Aufgabe
  („Tippe dein Ergebnis ein, z. B. `h(x)=3x^2-10x+2`" – bei genau dieser Aufgabe).
- **Formathinweis/Platzhalter:** „Ein Bruch wie 5/3 wird auch akzeptiert" – und 5/3 *war*
  die Lösung. Format abstrakt angeben („in der Form a/b").
- **Rechenregel-Erklärung** am Term der aktuellen Aufgabe statt an einem neutralen Beispiel.
- **Rückverweis** („mit \(f'(x)=3x^2\) von Karte 2 …") nennt das Ergebnis einer früheren
  Karte im Klartext. Stattdessen „nimm deine Ableitung von Karte 2".
- **Kontrollbild** markiert den Punkt, nach dem auf derselben Karte gefragt wird.

Faustregel: Jedes „z. B.", jeden Beispielwert, jeden Platzhalter und jedes Kontrollbild vor
der Abgabe darauf prüfen, ob es zufällig eine Antwort auf der Seite ist.

**15. `.kontrollbild svg{…}` / `.kos svg{…}` als Nachfahren-Selektor.** Traf die
MathJax-Formel in der Bildunterschrift mit – aus `\(r\)` wurde ein bildschirmhohes „r".
Richtig: `.kontrollbild > svg{…}`. (Die alte Anweisung schrieb `.kos svg` sogar vor – seit
September 2026 korrigiert.)

**16. `.frac span{…}` als Nachfahren-Selektor.** Bei verschachtelten Brüchen bekamen auch die
inneren Spans einen Bruchstrich – mehrere Linien übereinander, unlesbar. Richtig:
`.frac > span`, `.frac > span:first-child`, `.frac > span:last-child`. Dazu: keine
gestapelten Doppelbrüche, sondern einzeilig mit Doppelpunkt.

**17. Formeln standen auf dem Gerät als Rohtext** (`\(c(3,4)\)`). Ursache war nicht die
Datei, sondern ein im Schul-WLAN blockiertes MathJax-CDN. Abhilfe: Notfall-Anzeige
(`baustein_mathjax_notfall.js`) ans Skriptende, und `typesetPromise` nur abgesichert
aufrufen – ein ungeschützter Aufruf riss das ganze Skript mit, sodass auch Karten und
Prüfen-Buttons tot waren.

**18. Lehrplan-Verstoß durch Planen aus dem Gedächtnis.** Kreisumfang/-fläche und Zylinder
auf einer Klasse-8-Seite (gehört in Klasse 9), „Wurzeln" als Nebensatz auf einer
Klasse-7-Seite. Stoffverteilungsplan aufschlagen; auch falsche Antwortoptionen prüfen; ein
kurzer Begriffs-Scan über den sichtbaren Text findet solche Reste in Sekunden.

**19. Richtige Bruch-Eingabe als falsch gewertet.** Das Ergebnis 17,25 wurde nur dezimal
akzeptiert, `69/4` galt als falsch. Dezimal und Bruch gleichwertig prüfen; bei gerundeten
Werten Toleranz; Rundung in der Aufgabe nennen.

**20. Begriffe auf derselben Seite widersprüchlich.** Eine MC-Option sprach von „allen
Extrempunkten", zwei Fragen weiter stand richtig, dass es nur Kandidaten sind. Einen Begriff
wählen und durchhalten.

**21. Aufgaben als Tabellen-Stichworte.** „Zurück auf 1200 €: nach 3 Jahren" – für die
Lehrkraft klar, für die SuS nicht. Jede Aufgabe als eigener Block mit Überschrift, Kontext,
Arbeitsanweisung und vollständig formulierter Frage.

**22. Karte setzt die vorige voraus.** Karten sind frei umschaltbar; ohne „Wo wir gerade
stehen"-Kasten wusste niemand, woher die eingesetzte Zahl kam.

**23. Paare verbinden ohne sichtbare Zugehörigkeit.** Nach der Auswahl war nur eine
Markierung zu sehen, nicht, was mit was verbunden ist. Linke Elemente nummerieren,
verbundene rechte zeigen dieselbe Nummer.

**24. JS-Funktion doppelt definiert.** Im GeoGebra-Baukasten standen `pruefeFortschritt`,
`toggleStufe` und `toggleTipp` zwei- bzw. dreimal im Skript. Die letzte, fest verdrahtete
Fassung gewann stillschweigend – Wissenstests zeigten ✅ statt ●, eine fünfte Karte bekam nie
eine Marke. `pruefe.py` meldet das seitdem als `DOPPELT`.

**25. Bedienangabe falsch** (nur Seiten, die GeoGebra-Bedienung nennen): „Schieberegler über
den Kreis links vor der Zeile" – falsch, der Kreis blendet nur ein/aus. Richtig sind die
**drei Punkte am rechten Zeilenrand**. Bedienangaben nicht raten, sondern nachschlagen.

**26. Gesperrte Zahlenfelder am iPad unsichtbar** (November 2026, rund 240 Seiten). Nach
„Prüfen“ wurden Eingabefelder per `disabled` gesperrt. Safari auf dem iPad zeichnet solche
Felder nach dem Wieder-Einblenden einer Karte fast durchsichtig – die Zahlen schienen weg,
erst Neuladen zeigte sie wieder. Felder deshalb per `readOnly` + Klasse `.zu` sperren, nie per
`disabled` (Buttons dürfen `disabled` bleiben). Bestandsseiten tragen dafür
`baustein_ipad_feldsperre.html` im `<head>`; der SFS-Baustein macht es seit v2 selbst.
`pruefe.py` meldet `disabled`-gesperrte Felder ohne Baustein als `IPADSPERRE`.

### Einzelfälle mit Signalwirkung

- **Externe Bibliothek eingebunden** (GeoGebra `deployggb.js`) und dazu eine `.ggb`-Datei
  referenziert, die neben der HTML gar nicht existiert. Erlaubt ist nur MathJax; Grafiken als eigenes SVG bauen, angesprochen über den Kind-Selektor
  (`.kos > svg`, nie global `svg`, nie `.kos svg`).
- **Zuordnung wurde nach dem Prüfen zurückgesetzt.** Pflicht ist das Gegenteil: gesetzte
  Paare bleiben sichtbar, werden grün/rot markiert und gesperrt; nur der Leeren-Button gibt
  sie wieder frei. Beim Prüfen nur Statusklassen setzen, nie neu rendern.
- **Übung ohne Auswertungskarte** (`punkt_D`) und **Übung ohne Wiederholungskarte**
  (`bewegungen_modellieren_ue`) – beides ist bei Übung und Wissenstest Pflicht.
- **Erarbeitung im falschen Farbschema** (dunkelblauer Kopf statt Orange).
- **Koordinatensystem ohne Achsenbeschriftung, Einheiten und Pfeile**
  (`parameterform_gerade_ls`). Pflicht sind Achsennamen, mindestens eine Einheit je Achse
  und Pfeilspitzen.
- **`data-ok` invertiert gesetzt** und im Prüf-Code mit `dataset.ok==='0'` kompensiert
  (`geraden_lage_raum_ls`). Das bricht jede spätere Mischlogik – Attribute immer
  wahrheitsgemäß setzen.
- **`\color{…}` in MathJax** zieht eine zusätzliche Extension vom CDN nach. Farbe besser
  außerhalb der Formel über CSS-Klassen setzen.
- **Flip-Cards mit absolut positionierten Seiten und zu kleiner `min-height`**
  (`koordinatengeometrie_rueckblick_ls`: 120px bei zweizeiligen Rückseiten).
- **Interaktives Widget ersetzte die Arbeit in GeoGebra** (ziehbarer Scheitelpunkt und
  Regler auf einer Bedienungsseite – die SuS hätten die App nie geöffnet). Wo „mit GeoGebra"
  gearbeitet wird: Anleitung + Zielvorgabe + statisches Kontrollbild, kein Ersatz-Widget.
- **Think–Pair–Share ohne Lösung für ungerade Gruppen** („wer übrig bleibt, schließt sich
  einem Paar an“, `brueche_addieren_subtrahieren_ls`, 02.12.2026). Pflicht: Kasten „Wer
  arbeitet mit wem?“ je Gruppengröße (3 → Trio, 5 → Paar + Trio, 7 → zwei Paare + Trio) und
  im Pair-Auftrag eine echte dritte Rolle für das Trio (TEIL 2.10 der Lernseiten-Anweisung).
- **Erarbeitung hing an einem Klassenmaterial**, das im Vertretungsfall fehlt
  (`brueche_addieren_subtrahieren_ls`, 02.12.2026). Wird Material eingesetzt, wählen die SuS
  am Seitenanfang „mit“ oder „ohne“, und ohne Material ist die Erarbeitung vollständig
  (Darstellung auf der Seite, Skizze im Heft).

---

## TEIL 3 – Geklärte Grundsatzfragen

Diese Punkte standen offen und sind inzwischen als Regel in
`anweisung_lernseiten.txt` festgeschrieben:

- **Oberstufe wird gesiezt** (November 2026). EF, Q1 und Q2 sprechen mit „Sie" an, Sek I
  mit „du" – auch in Tipps, Lösungswegen, Platzhaltern und allen Rückmeldungen aus dem
  Skript; keine Mischformen. Viele ältere EF-Seiten duzen noch (Fall
  `potenzfunktionen_transformation_ls/_ue`). `pruefe.py` meldet das als `ANREDE`.
- **Einstufige geführte Aufgabenkarten sind erlaubt.** Wenn sich Grundlagen /
  Fortgeschritten / Profi bei einer geführten Aufgabe nicht sinnvoll unterscheiden lassen,
  werden dort keine Stufen angeboten; die Niveaustufen liegen dann in der
  Wiederholungskarte bzw. den freien Übungskarten (Fall `punkt_D_eines_besonderen_Vierecks_ue`).
- **Rückblick-Seiten heißen `_rb`** und tragen `typ="Rückblick"`. Bestandsdateien mit
  falschem Suffix werden nur umbenannt, wenn gleichzeitig alle Seiten mitgezogen werden,
  die darauf verlinken (Fall `koordinatengeometrie_rueckblick_ls`).
- **`klasse` muss zur Reihe passen.** Eine EF-Reihe trägt durchgehend `klasse="EF"`; eine
  abweichende Angabe ist ein Fehler, kein Sonderfall (Fall `koordinatensystem_3d_ue` mit
  `klasse="10"`).
- **Schrägstrich in `<code>` ist kein Bruch.** Wörtlicher Eingabetext für GeoGebra
  (`20/(4+1)`) steht in `<code>` und darf den Schrägstrich enthalten; außerhalb von `<code>`
  bleibt die div-basierte Bruchdarstellung ohne Ausnahme Pflicht.
- **GeoGebra-Bedienungsseiten** sind normale Lernseiten/Übungen/Tests, liegen in einem
  eigenen Ordner und tragen `oberthema="GeoGebra Suite"`.
- **Der Stand übersteht ein Neuladen** (Oktober 2026). Der Zustand liegt in einem
  Status-Objekt und wird per `sessionStorage` unter einem eigenen Seitenschlüssel gesichert.
  Seit 07.12.2026 sichert `baustein_dauerspeicher.html` (direkt nach `<meta charset>`) diesen
  Stand 7 Tage im `localStorage` des iPads, weil iPadOS Safari im Hintergrund beendet und
  dabei der `sessionStorage` verloren ging (Kinder fanden ihre Ergebnisse nach längerer Pause
  nicht mehr). Eigenes `localStorage` im Seitencode, Cookies und serverseitige Speicherung
  bleiben verboten; EXAM-Seiten bekommen den Baustein nie. Ein Zurücksetzen-Knopf ist nicht
  nötig, weil jeder Schüler an einem eigenen iPad arbeitet.
- **Navigationsleiste auf jeder Seite** (Oktober 2026). `baustein_navigation.html` wird
  unverändert vor dem T-Rex eingefügt: 🏠 Startseite, 📚 Alles für Klasse X (aus dem
  Meta-Tag `klasse`), ✉️ Feedback, schwebender 🏠-Knopf unten links. Seit v5 (November 2026) öffnen
  🏠/Startseite/„Alles für …" die Startseite im Reiter des eigenen Fachs (`?start=bio` usw.,
  aus dem Meta-Tag `fach`) – falsches `fach`-Tag = falscher Reiter. Seit v6 (12.11.2026)
  sind die Texte im Feedback-Fenster ohne Anrede, damit sie auch auf Oberstufenseiten passen.
  Seit v7 (16.11.2026) gibt es neben dem 🏠-Knopf einen schwebenden QR-Knopf, der die
  Adresse der Seite als großen QR-Code zeigt.
  `pruefe.py` meldet eine fehlende oder veränderte Leiste als `NAV`.
- **Ablaufplan steht oben und ist aufklappbar** (19.11.2026). Auf
  `ganzrationale_funktionen_aufbau_ls` stand der Plan der Doppelstunde als Tabelle unten auf
  Karte 1 – nach dem Weiterschalten war er weg. Seitdem gilt TEIL 3.8: eingeklappter
  `<details class="plan">`-Block über der Reiterleiste, Spalten Karte · Was? · Dauer · Minute ·
  Sozialform · Auftrag. `pruefe.py` meldet Verstöße als `ABLAUF`.
- **Keine Google Fonts mehr** (Oktober 2026, Datenschutz). Einzige erlaubte externe Quelle
  ist MathJax; Schrift kommt aus dem System.
- **Schritt für Schritt ist eine eigene Seitenart** (November 2026). Steht „Schritt für
  Schritt" in der Anfrage, entsteht `thema_sfs.html` mit `typ="Schritt für Schritt"` aus
  `baustein_schritt_fuer_schritt.html` – nie frei nachgebaut. Frühere Einzelstücke
  (`extrempunkte_berechnen_vorgehen_ls`, `wendepunkte_loesen_aufklappen_ue`) hatten keine
  Meta-Tags, kein MathJax, Schrift unter 1rem, eigene Farbtöne, und der Auftrag zu Schritt 2
  nannte das Ergebnis von Schritt 1. Die Steckbrief-Seite speicherte Sterne und Fragen nicht.
  `pruefe.py` meldet fehlende Engine, Schritte ohne Lösung und doppelte `data-step` als `SFS`.
- **Rückblick Klassenarbeit ist eine eigene Seitenart** (November 2026). Nacharbeit einer
  zurückgegebenen KA = `thema_rbka.html` mit `typ="Rückblick KA"` aus
  `baustein_rueckblick_klassenarbeit.html`: Startkarte „Meine Fehler", je Teilaufgabe eine Karte mit
  Lösungsweg, typischem Fehler und genau zwei ähnlichen Aufgaben, Abschlusskarte „Meine
  Korrektur". Vorbereitung **vor** einer Arbeit heißt jetzt `_kavb` (`typ="KA-Vorbereitung"`,
  Regeln der Übung). Die alte Rückblick-Seite zur Klasse-6-Arbeit hatte `typ="Übung"`, nur
  Ziffern als Reiter, Schrift unter 1rem, eigene Blautöne und einen toten Weiter-Knopf.
  `pruefe.py` meldet fehlende Engine, doppelte Teilaufgaben-IDs und Teilaufgaben ohne genau
  zwei Übungen als `RBKA`.
- **Rückblick KA in der Oberstufe duzte** (13.11.2026). Die Engine bis v4 hatte feste
  Du-Texte – jede EF/Q-Seite scheiterte an `ANREDE`. Seit v5 schaltet `<body data-anrede="sie">`
  alle Engine-Texte um. Parallelkurse mit derselben Arbeit, aber anderen Zahlen bekommen **eine**
  Seite mit Kurswahl (`KA.kurse`, `jeKurs`, TEIL 2.8) statt zwei fast gleicher Dateien.
- **Kernkompetenzen werden vorher abgefragt** (29.11.2026). In jedem Fach, auch in Mathematik:
  Ja / Nein / Ja, aber nur wo sie gut passen. In anderen Fächern nie auf Kosten des
  Fachinhalts. Meta-Tag `keine` bzw. `passend: …`; `pruefe.py` verlangt Mindestanzahlen nur bei „Ja“.
- **Kernkompetenzen werden laufend mitgeübt** (12.11.2026). Die Fachschaft hat je Jahrgang
  Kernkompetenzen festgelegt (`kernkompetenzen.md`, Kürzel `K6-3`). Neue Mathe-Seiten nutzen
  sie in den normalen Aufgaben, bevorzugt in der Wiederholungskarte und in einer eigenen Karte
  der Rückblicke (`_rb`, `_kavb`, `_rbka` ab Engine v4); die Kürzel stehen im Meta-Tag
  `kernkompetenzen`. Beim Debuggen wird nachgetragen, was sich sinnvoll ergänzen lässt.
  `pruefe.py` meldet ein fehlendes Tag als Hinweis `KERN`, ein Kürzel aus einem späteren
  Jahrgang als FEHLER `KERN`.
- **Arbeitsform wird beim Erstellen abgefragt** (13.11.2026). Vor jeder neuen Lernseite:
  EA/PA/GA, bei GA die Methode, und ob es einen Gruppen-Check mit Gruppenergebnis gibt.
  GA-Seiten starten mit der Wahl EA/PA/GA und Gruppengröße 3–7 (`baustein_gruppencheck.html`);
  Karten dürfen unterschiedlich arbeiten. Gruppenergebnisse nennen immer die Höchstpunktzahl
  – auf den Zuordnungs-Seiten Klasse 7 fehlte das. Der Gruppenrechner zeigt **keine Sterne
  einzelner Mitglieder** (sonst ist die Gruppe auf eine Person sauer), nur das Gruppenergebnis. `pruefe.py` meldet `GC`, `GCALT`, `GRUPPE`.
- **Stunden zu voll, Ziele zu ungenau, EA/PA wie GA** (28.11.2026). Rückmeldung nach den
  GA-Stunden Zuordnungen Klasse 7: Methoden und Technik funktionieren, aber der Fahrplan der
  antiproportionalen Stunde verplante 69 von 75 min, die Hyperbel und der Dreisatz mit ≙
  wurden nicht herausgearbeitet, der Gruppen-Check kam ungefragt, und die EA/PA-Fassung war
  fast dieselbe Seite. Seitdem (Anweisung 2.10, 2.12, 2.13): Zielvorgabe in eigener Runde
  vereinbaren, höchstens 70 % der Stunde bis zur Präsentation (`data-stunde`/`data-min`/
  `data-rest`), Gruppen-Check immer fragen, EA/PA als eigene Aufträge, Umweg/Abkürzung/
  Profi-Material, Material und Schülerrealität. `pruefe.py` meldet `ZEIT`, `DIFF`, `SOZIAL`.
  Gruppen-Baustein v3: Namensfelder, Rollen mit Namen, Zeitwächter:in mit eigener
  Phasen-Uhr (`gc-uhr`, Zeiten wie im Ablaufplan, `GCUHR`).
- **Änderungen kamen als Dateien zum Einspielen statt als Pull Request** (November 2026): Ein
  Chat ohne Schreibzugriff gab Baustein und `pruefe.py` zum Hochladen ins Wartungs-Projekt
  heraus. Seitdem gilt TEIL 0 Nr. 26: Repo mit Schreibzugriff anhängen, Branch, Pull Request,
  dem Nutzer nur den Link geben.
- **„bestimme" wurde als „kein Rechenweg nötig" erklärt** (bis 21.11.2026). Das war eine
  Hausregel und widerspricht der NRW-Operatorenübersicht: Bei bestimmen/ermitteln/untersuchen
  ist der Weg frei, das **Vorgehen aber darzustellen**; „berechnen" verlangt einen Ansatz,
  danach darf der Rechner lösen. Seit 21.11.2026 gilt TEIL 3.2a der Anweisung. Betroffen sind
  ältere GeoGebra-Seiten (EF-Reihe, `geogebra_wege_kl9_ls`), die die alte Regel noch erklären.
  `pruefe.py` meldet die alte Formulierung als FEHLER `OPERATOR`.
- **Story ist eine eigene Seitenart** (22.11.2026). Escape Room, Adventskalender,
  Detektivgeschichte = `thema_story.html` mit `typ="Story"` aus `baustein_story.html`: Karten
  mit Geschichte und Rätsel, falsch gelöst → das Rätsel verschwindet und ein Umweg-Rätsel führt
  zurück, nach zwei Umwegen der Lösungsweg. Freischaltung nach Datum (Freischaltcode für die
  Lehrkraft im Codewort-Feld), Wiedereinstieg über Codewörter statt `localStorage`.
  Kernkompetenzen stecken in den Rätseln, werden den SuS aber nicht angezeigt. `pruefe.py` meldet `STORY`/`STORYALT`.
  Seit Engine v2 (22.11.2026): Lehrercode `vorschau` öffnet alle Karten ohne Reihenfolge,
  optionaler Testcode `testcode` für SuS-Testgruppen hebt nur die Datumssperre auf; im
  Testmodus heißt jedes Codewort „Codewort + S“ (Wiedereinstieg mit Testmodus).
  Ablage: Story-Seiten immer in `<fach>/<klassenordner>/spiele/`, nie im Themenordner (TEIL 2.11).
- **Antwortknöpfe mit langen Formeln überlappen** (22.11.2026, Escape Room Q1): Bei `wahl`-Optionen mit mehreren Bedingungen (z. B. \(f(1)=3;\ f''(1)=0;\ f'(1)=-2\)) ragte die Formel über den Knopf in den Nachbarknopf. Seitdem: mehrere Bedingungen **untereinander** (`m('…') + '<br>' + m('…')`), und das Baustein-CSS hält jede Formel im Knopf (`.optionen button > mjx-container`). Optionen immer mit geladenem MathJax ansehen.
- **Escape Room mit echten Rätselgeräten** (25.11.2026, Bruchurwald Klasse 6): Gewünscht waren Uhrzeiger, Zahlenschloss und Diamanten am Zahlenstrahl – die Engine kannte nur Felder und Antippen. Seit Story-Engine v3: Antwortarten `uhr`, `schloss`, `steck`, `felder`, `schalter`, dazu `erwischt`/`wegTitel`; seit v4 das Fantasie-Paket (leuchtende Edelsteine, Uhr mit Minutenring und frei wählbaren Rollen, gezeichnete Hebel, einmal korrigieren bei Diamanten und Hebeln). Story-Seiten mit mehr Fantasie bleiben im selben Projekt – Neues kommt in den Baustein, nicht in eine Einzelseite. Geräte nie im Datenblock nachbauen; `pruefe.py` meldet unbekannte Antwortarten und Diamanten, die auf keinem Steckplatz liegen, als `STORY`.
- **Zeitliche Sperre ungefragt angenommen** (22.11.2026): Beim ersten Adventskalender wurde nur
  gefragt, *wie* gesperrt wird, nicht *ob*. Seitdem gilt 2.11 Nr. 4: die Sperre immer
  ausdrücklich abfragen, Vorgabe ist „ohne Sperre“.
- **Brüche und Terme eingeben: getrennte Felder oder Formeltool** (22.11.2026). Vorher fragen;
  beides kommt aus `baustein_formeltool.html` (einfache Form: Bruch, gemischte Zahl, Hochzahl,
  Index, Wurzel, n-te Wurzel – ohne Verschachtelung, keine externe Bibliothek), in allen
  Seitentypen samt `_rbka`, `_sfs` und EXAM. Bestehende Seiten werden nur auf Nachfrage umgestellt. `pruefe.py` meldet `FT`/`FTALT`.
- **Bruchrechnung bis Klasse 10: Formeltool immer dabei** (07.12.2026). Auf Bruch-Seiten
  (Klasse 5–10) standen Antworten in einfachen Textfeldern – die Kinder mussten `3/4` tippen.
  Seitdem ist jedes Freitextfeld, in das ein Bruch kommt, ein Formeltool-Feld; getrennte Felder
  bleiben erlaubt (Anweisung 4.7). In Engines `eingabe` immer setzen. `pruefe.py` meldet
  `FTBRUCH` als Hinweis; beim Debuggen wird gefragt, ob umgestellt wird.
- **Pull Request ohne vorheriges Review** (10.11.2026): Zwei neue Seiten (`_sfs`, `_ue`) gingen
  direkt als Pull Request raus; der Nutzer hatte sie vorher nie gesehen und konnte sie nicht
  durchspielen. Seitdem regelt TEIL 0 Nr. 26 zwei Stufen: **erst die Dateien im Chat zeigen
  und auf das OK warten, dann** Branch und Pull Request. Kein Push vor dem OK.

- **Story-Engine v22 – Regler verdeckt** (01.12.2026, Adventskalender Kl. 8 Tür 9 „Die Rutsche im Sortierturm“):
  Die Kinder sollten m und b bestimmen und einstellen. Weil die Sterne im Koordinatensystem standen (dazu „getroffene
  Sterne: x von 2“), sah man beim Schieben sofort, wann die Gerade passt – ohne Rechnen, ohne Prüfen. **Ein Gerät darf
  die Lösung nicht schon beim Einstellen zeigen** (sichtbare Zielsterne, Zielmarken, Trefferzähler). Seit v22
  `verdeckt: true` beim `regler`: Sterne und Trefferzahl erst nach dem Prüfen, verfehlte Sterne dann rot umrandet.
  Punkte gehören in die Frage. `pruefe.py` meldet `regler` ohne `verdeckt` als `STORY`. Bei neuen Geräten
  mitdenken: Was sieht das Kind *vor* dem Prüfen?
- **Story-Engine v21 – Prismen und Würfel** (30.11.2026, Idee der Lehrkraft): Lücken ergänzen und Wörter aus Buchstaben
  bilden lief bisher über Eingabefelder oder Antippen. Gewünscht waren drehbare, glitzernde Prismen (6- oder 8-Eck)
  und Würfel zum Zusammensetzen. Seit v21 `art: 'prisma'` mit `modus` `luecke` / `wort` / `wuerfel` und `stil`
  `kristall` / `messing` / `stein`. Beim Bau aufgefallen: Die Klasse `.wuerfel` gehört schon dem Würfel-Gerät (v5) –
  neue Geräte bekommen eigene Klassennamen (`pr-…`), sonst greift fremdes CSS. Hilfsfunktionen in Geräten eindeutig
  benennen, `pruefe.py` meldet gleichnamige Funktionen als `DOPPELT`.
  **Rückmeldung nach dem ersten iPad-Test (30.11.2026):** Die erste Fassung wirkte wie „durchwischen“ in dunklen
  Fenstern auf einer dunklen Box – ein Fremdkörper, kein Prisma; beim Drehen scrollte oft die Seite. Seitdem:
  echte 3-D-Körper ohne Rahmen direkt auf der Karte (Seitenflächen, Endkappen, Licht von oben, gemeinsamer Blickpunkt),
  beim Cryptex Endstücke wie bei einem echten Cryptex; Wischen auf dem Prisma sperrt das Scrollen zusätzlich über
  `touchstart`/`touchmove` mit `preventDefault` (`touch-action: none` allein reichte auf dem iPad nicht).
  Neue Geräte immer auf dem iPad gegenprüfen lassen, bevor sie als fertig gelten.
  **Zweite Rückmeldung (30.11.2026):** Endstücke am Rand sahen komisch aus (entfernt); benachbarte Prismen müssen gleich
  viele Seiten haben und gleich groß sein (`pruefe.py` meldet `STORY`); Schrägbild statt Blick von vorne – im Vergleich
  von 10°, 15°, 25° und 45° wählte die Lehrkraft **25°**; Kanten leicht abgerundet. Würfel optional in zwei Richtungen
  (`drehen: 2`), ob die Seite aufrecht stehen muss, entscheidet das Rätsel (`aufrecht`).
  Dazu Flipkarten bei genau zwei Antworten (Idee der Lehrkraft): Karte antippen dreht sie um.
  **Würfel ordnen war nicht zu finden** (iPad-Test): Tauschen ging nur durch Antippen zweier Würfel – das hat niemand
  bemerkt („das G lässt sich nicht einstellen“, es lag auf einem anderen Würfel). Seitdem sichtbare ⇄-Knöpfe zwischen
  Nachbarn und ein Hinweis, dass ein Buchstabe auf einem anderen Würfel stehen kann. Bedienung nie nur verstecken.
  **Vorlage im Kommentar löste DOPPELT aus** (30.11.2026, Citadel-Story auf v21): Die KI-Hilfsfunktion `szene()` steht als
  Vorlage im Kommentar des Bausteins; wer sie wie vorgesehen in den Datenblock kopiert, bekam von `pruefe.py` den FEHLER
  `DOPPELT`. Seitdem zählt `DOPPELT` keine Funktionen in Block-Kommentaren.
- **KI-Bilder ohne fachlichen Warnhinweis** (30.11.2026, Escape Room „Das Erbe des Lindenhofs“, Bio Klasse 10,
  Vererbung): Storys nutzen oft KI-Szenenbilder; eine KI kennt kein Fach (Chromosomen, Zellen, DNA sehen falsch aus).
  Seitdem Pflicht (TEIL 2.11): Etikett „KI“ an jedem Bild, Hinweis auf der Startkarte (`intro`) und im Abspann
  (`ende`), Fachinhalt nur in eigenen SVGs und Texten. Vorbild ist der Lindenhof. `pruefe.py` meldet `STORYKI`.
- **Story-Engine v26 – Deutsch/Englisch** (05.12.2026, Wunsch der Lehrkraft: Storys auch für Interessierte ohne Deutsch,
  z. B. über Instagram): Umschalter im Kopf (Flagge halb 🇩🇪, halb 🇬🇧), Start in der Gerätesprache, `?lang=en|de`.
  Neue Storys brauchen `STORY.en` (außer Sprachfächer; dort nur Bedienung). Prüfen: jede Karte samt beider Umwege
  übersetzt, Text-Antworten mit englischem `soll`, SVG-Beschriftungen englisch, KI-Hinweis englisch; einmal mit 🇬🇧
  durchspielen. `pruefe.py` meldet `STORYEN`. Neue Bedienungstexte in der Engine immer mit `T(du, sie, en)` bzw.
  `LS(de, en)` schreiben – nie nur deutsch (nicht `L`: in Geräten ist `L` eine lokale Länge).
- **Story-Engine v20 – Fremdsprache, Übersetzung, Groß/klein** (30.11.2026, Englisch Klasse 5 „Christmas at The Citadel“):
  1. **Wörter antippen statt Vokabelliste:** Gewünscht war, schwierige Wörter in der englischen Geschichte antippen und
     übersetzen zu können. Seit v20 `w('castle', 'Burg')` mit Sprechblase und 🔊 Vorlesen; nie in Antwortknöpfen.
  2. **Anleitung in der Fremdsprache:** „How it works“ auf Englisch mit Knopf „Auf Deutsch anzeigen“ (`anleitung: 'en'`)
     – kein Google-Übersetzer (externer Dienst, 8.1), die deutsche Fassung steht im Baustein.
  3. **Groß-/Kleinschreibung muss zählen** („generell“): `Get` statt `get` war richtig. Seit v20 vergleichen `text` und
     `luecken` mit Groß/klein; das iPad schreibt in den Feldern nicht mehr automatisch groß (`autocapitalize="off"`) –
     ohne das wäre jede Antwort am Satzanfang falsch geworden. Ältere Seiten mit Lösungen in Großbuchstaben beim
     Baustein-Tausch prüfen.
  4. **Bilder und Text abgleichen:** Gemini zeichnete 7 bzw. 8 statt 6 Sternstücke, kein Sofa, 5 bzw. 7 Hebel. Zahlen
     und Dinge, die im Text stehen, im Bild nachzählen; Anzahl-Angaben aus dem Text streichen, wenn das Bild sie nicht
     trifft, oder das Bild retuschieren. Figurenmerkmale (Ollys Mütze) in jedem Bild prüfen.
- **Story-Engine v17 – Codewort nur mit Lösung** (29.11.2026, Escape Room Lindenhof): Bisher gab es auch nach dem
  Lösungsweg Codewort und Buchstaben. Mit `codeNurMitLoesung: true` nur noch nach eigener Lösung; sonst noch einmal versuchen.
- **Story-Engine v16 – Vorschläge ohne Wegkarte** (29.11.2026, Escape Room Lindenhof): Bei `kurs` mit `gruppe`/`wesen`
  stand eine Weggabelung über den Vorschlägen, obwohl niemand eine Richtung wählt. Wege nur mit Fahrzeug und
  Steuerrad; Personen und Wesen machen ihre Vorschläge jetzt ohne Karte.
- **Story-Engine v18 – Fangspiel mit Formen** (29.11.2026, Rückmeldung zum Escape Room Neurobiologie): Beschriftete
  Teilchen verraten die Lösung beim Lesen. Seit v18 tragen die Teilchen nur Form und Farbe (`form`), die Namen stehen in
  der Legende vor dem Start; mit `muell: true` werden sie in einen Mülleimer gezogen. `pruefe.py` meldet unbekannte
  Formen, fehlende Formen und doppelte Form-Farb-Paare als `STORY`.
- **Story-Engine v15 – Suchbild** (28.11.2026, Escape Room MCG-Funken): Das Suchbild auf dem Schulhof war nur ein
  stilles Bild mit Auflösung im Text. Seit v15 gibt es `suchbild`: Stellen im Bild antippen, gefundene leuchten grün mit
  Nummer. Trefferzonen in Prozent am echten Bild abmessen und mit eingezeichneten Kreisen prüfen; `pruefe.py` meldet
  fehlendes `bild`, 0 oder mehr als 12 Punkte und ungültige x/y-Werte als `STORY`.
- **Story-Engine v14 – Fangspiel** (28.11.2026, Escape Room „Funkstille im Rückenmark“, Bio Klasse 10): Gewünscht war eine
  „Balgerei“ an der Synapse zum Antippen – die Engine kannte kein Antippspiel, und Geräte im Datenblock sind verboten.
  Seit v14 gibt es `fang`: Teilchen mit Begriffen antippen, bevor sie verschwinden; nur die passenden zählen, Fehlgriffe
  werden gezählt. Das Kriterium steht in der Frage, nicht die Sorte (Wissen statt reiner Reaktion). Vor dem Prüfen
  beliebig oft spielbar, Korrekturrunde = genau ein weiteres Spiel, übersteht das Neuladen. `pruefe.py` prüft
  Sorten (2–6), mindestens ein `ok`, Farbe, `ziel` (3–30) und `zeit` (15–90) als `STORY`.
- **Story-Engine v13 – Antwort am Wegende** (27.11.2026, alle `_story`-Seiten): Beim Wegwahl-Gerät mit Fahrzeug
  standen die Antworten in einer Tafel unter dem Bild, die Linien trugen nur Nummern, und ◀ ▶ oder Antippen der Tafel
  machten das Steuerrad überflüssig. Wunsch der Lehrkraft: Die Lösungen stehen **am Ende der Wege**, gewählt wird
  **nur am Steuerrad**, keine Rechts-/Links-Knöpfe. Seit v13 so umgesetzt; Antworten fürs Fahrzeug kurz halten,
  lange Sätze als `gruppe`/`wesen` (Hinweis `STORY` in `pruefe.py`). Dabei behoben: Der Steinweg (`reihe`) konnte die
  Teile beim Mischen schon richtig herum auslegen (bei 3 Buchstaben jedes sechste Mal) – Lösung in der Startsortierung
  (TEIL 0 Nr. 19). Jedes Mischen von Antworten muss prüfen, dass die Ausgangslage keine Lösung ist.
- **Story-Engine v12 – Steinweg, Lückenfelder, Umwege gestalten** (27.11.2026, DaZ-Escape-Room
  „Rettet Frau Szymtatumoll-Kieswalf!“): Rückmeldungen der Lehrkraft und was daraus allgemein gilt:
  1. **Umweg-Rätsel waren langweilig** – Haupträtsel mit Steinwand, Umwege nur mit schlichten
     `wahl`-Knöpfen. Umwege nutzen dasselbe Gerät wie das Haupträtsel oder ein anderes passendes Gerät
     (`karten`, `kurs`, `wand`, `reihe`, `schalter`, `luecken` …); `wahl` nur, wenn wirklich nichts passt.
  2. **Satzbau ließ sich nicht als Sortieraufgabe stellen** – nur Tippen oder Antippen eines fertigen
     Satzes. Seit v12: `reihe` (Wort-Steine bzw. Holzplanken in Reihenfolge legen). In `soll` **alle**
     sprachlich richtigen Reihenfolgen aufnehmen (Vorfeld wechselt, Mittelfeld-Varianten, Satzklammer,
     getrennt/zusammen geschriebene Verbteile) – am besten per Skript erzeugen und die Liste der
     Lehrkraft zeigen. `pruefe.py` meldet Lösungen, die nicht genau aus den Teilen bestehen.
  3. **Mehrere Antworten in einem Rätsel** (drei kaputte Stufen = drei Zahlwörter) – seit v12 `luecken`
     statt drei Wörter in ein Feld.
  4. **Uhrzeiten eindeutig** – bei digitaler Eingabe nur eine Tageszeit zulassen und sie im Text und an
     der Uhr nennen („☀️ vormittags“); nicht 2:45 und 14:45 gleichzeitig. Uhren nicht schematisch
     zeichnen (Turmuhr, Pendeluhr, Taschenuhr, verzierte Zeiger), Minutenzeiger kürzer als der Zahlenring.
  5. **Die erklärende Figur zeigen** – erklärt eine Figur den Lösungsweg (`erwischt`, `wegTitel`), steht
     ihr Bild daneben (Porträt im Datenblock).
  6. **Schluss mit Lösungswort** – fragt die letzte Karte das Lösungswort aus allen Räumen ab,
     `STORY.endeNachLetzter: true` setzen; sonst erscheinen Schlussbild und Party in der Lehreransicht nie.
  7. **Bildreihen auf Konsistenz prüfen** – vor dem Einbau jedes Bild mit den Figurenblättern vergleichen
     (Farbe, Kleidung, Anzahl): keine fremden Wesen (Greif, Gartenzwerg), keine Doppelgänger, Pflichtmerkmale
     (Pullover, Schal) da. Bildprompts nennen jede Figur einzeln mit Merkmalen und schließen fremde Wesen aus
     („No other creatures, each appearing only once“). Echte Namen und Begriffe, die an Disney/Harry Potter
     erinnern („genie“, blauhäutiger Flaschengeist), führen zu „Third-Party-Content“-Sperren.
- **Story-Engine v9 – Umweg sichtbar** (27.11.2026, alle 11 `_story`-Seiten): Falsch gelöste Rätsel
  verschwanden komplett, nur ein roter Streifen blieb; das Umweg-Rätsel sah aus wie das alte, der Wechsel
  fiel kaum auf. Jetzt bleibt das alte Rätsel vollständig stehen (rot, gesperrt, eigene Antwort sichtbar,
  Lösung nicht verraten), davor steht ein Banner „Neues Rätsel – Umweg n von 2“, das Umweg-Rätsel ist
  orange abgesetzt (🧭). Gleiche Gelegenheit: Bruchurwald von Engine v4 auf v9 gehoben.
  Dazu: riesige Formeln (Safari/iPad) in Hinweisen gelöster Rätsel nach dem Neuladen – `setzeFormel`
  lief auf noch nicht eingehängten Knoten, MathJax schrieb `width="NaNex"`. Formeln nur in eingehängten
  Elementen setzen (`el.isConnected`), sonst setzt der Aufruf für die ganze Karte sie danach.
- **Werbeseite mit Hub-Navigation** (27.11.2026, Escape Room MCG-Funken): Die Seite kommt auf die Schulhomepage;
  Dino, 🏠- und QR-Knopf und die Leiste führten auf den Lernseiten-Hub. Seitdem `<meta name="rahmen" content="ohne">`
  (TEIL 3.6): ohne Navigation und Dino, `pruefe.py` überspringt NAV/TREX. Der **QR-Knopf bleibt** aber drauf
  (Seite wird am Tag der offenen Tür per QR weitergegeben).
- **Story-Engine v11 – Party-Ende** (27.11.2026, Escape Room MCG-Funken): Am Ende fehlte ein Jubel, und die
  Auswertung (direkt / Umweg / Hinweise) passte nicht zu einer Werbeseite für Viertklässler. Seitdem
  `STORY.party` (Banner + Konfetti) und `STORY.auswertung: false`.
  Dabei behoben: Das Codewort der **letzten** Karte warf einen Skriptfehler (`sperre()` hinter der letzten Karte);
  ältere Story-Seiten haben den Fehler noch – beim nächsten Baustein-Tausch mit erledigt.
- **Story-Engine v24 – Schlossbügel abgeschnitten, Bogen zu schlicht** (01.12.2026, Escape Room MCG-Funken): Der
  Bügel des Zahlenschlosses ragte oben aus der viewBox und wirkte dünn. Jetzt größer, kräftiger, viewBox mit Rand. Der
  Bogen im `pfeil` ist verspielter (Ringe, Ständer, Fähnchen, Federn, Funkenspur); Tiere besser als eigenes SVG über
  `ziele[].bild` statt Emoji (Beinzahl fachlich richtig zeichnen: Spinne 8, Insekten 6). Weltkarten für `zeigen` aus
  echten Umrissen (Natural Earth, gemeinfrei) statt grober Polygone.
- **Story-Engine v23 – Pfeil und Bogen, Stelle zeigen** (01.12.2026, Escape Room MCG-Funken): Für „ein Tier
  auswählen“ und „Kontinent auf der Karte zeigen“ gab es nur Karten oder Wegwahl. Neu: `pfeil` (ziele mit Emoji und
  Name, ◀ ▶ drehen) und `zeigen` (stellen auf einem Bild, eigene SVG-Karte). `pruefe.py` meldet als `STORY`: Anzahl
  außerhalb 2–6 bzw. 2–12, nicht genau eine richtige Antwort, `zeigen` ohne bild. Stellen als Liste im Datenblock
  ausschreiben (nicht per Funktion erzeugen), sonst kann `pruefe.py` sie nicht zählen.
- **Story-Engine v10 – Zielschilder** (27.11.2026, Escape Room MCG-Funken): Beim Ballon zu den Kontinenten standen an
  den Kurslinien nur Nummern; die Kinder mussten zwischen Bild und Liste hin- und herschauen. Seitdem `ziele: true`
  bei `kurs`/`fahrzeug`. Schilder bleiben im Rahmen (Abstand 16 px). Inhaltlich prüfen, ob Emojis zum Ort passen
  (kein Eisbär in der Antarktis).
- **Story-Engine v7 – Wegwahl** (26.11.2026, Escape Rooms Steckbrief Q1 und Zellreise EF): Antippen einer
  Liste wirkte wie ein Test, nicht wie eine Entscheidung in der Geschichte. Neue Antwortart `kurs`: Fahrzeug
  mit Kurslinien und Steuerrad, Personen der Gruppe oder Wesen schlagen Wege vor – nur bei genau einer
  richtigen Antwort. `pruefe.py` meldet als `STORY`: nicht genau eine richtige Option, weniger als 2 oder
  mehr als 5 Optionen, unbekannte `modus`/`fahrzeug`/`gelaende`/`wesen`.
- **Übungsseiten blieben keine Übungsseiten** (01.12.2026): Nach den Regeln vom 28.11. (Sozialform,
  Zielvorgabe, Material, 70 %) bekam auch die Übung zur Übungsstunde Ablaufplan und
  Partnerkontrolle. Die Lehrkraft will das nicht: `_ue` ist immer rein (TEIL 0 Nr. 39), der
  Stundenablauf gehört ins Planungs-Docx. Vor einer `_ue` nicht nach Sozialform, Material,
  Zielvorgabe oder Zeitplan fragen.
- **MathJax nie auf Elemente anwenden, die noch nicht im Dokument stehen** (27.11.2026): sonst misst
  MathJax (SVG-Ausgabe) die Schriftgröße als `NaN` und die Formel wird riesig über die Seite gelegt
  (Symbolwand, Story v8). Formeln erst setzen, wenn die Karte eingehängt ist (`setzeFormel`). Beim
  Testen MathJax nicht nur blockieren, sondern einmal mit echtem MathJax laden (z. B. lokal aus npm).
- **Szenenbilder nie verzerren** (26.11.2026): Bilder beim Verkleinern immer im Seitenverhältnis
  des Originals lassen (nur die Breite festlegen, z. B. quadratisch 500 px, Querformat 600 px).
  Nie auf eine feste Breite *und* Höhe zwingen; im `<img>` immer `height:auto`.
- **Story-Engine v6 – Fantasy-Stil** (26.11.2026): alle Rätselgeräte im Stil der Geschichten
  (Messing, Holz, Pergament, geschliffene Edelsteine). Gemeinsame Verläufe heißen `fx-…` und werden
  einmal pro Seite angelegt; Steinfarben nur über `steinZustand()` ändern, nie die erste Fläche
  umfärben. `pruefe.py` nimmt den CSS-Block „v6: Fantasy-Stil“ von der Farbprüfung aus.
- **Story-Engine v5 – Spielzeug-Paket** (25.11.2026): acht neue Rätselgeräte (`wuerfel`, `karten`,
  `abakus`, `thermo`, `zeit`, `gitter`, `kompass`, `regler`). In Storys möglichst Geräte statt
  Zahleneingabe; `pruefe.py` kennt die neuen Arten und zählt `blatt`/`sterne` als Lösung.

---

*Stand: 07.12.2026 (Formeltool Pflicht bei Bruchrechnung bis Klasse 10; Zielvorgabe, 70-%-Zeitplan, drei Wege, Material, EA/PA eigene Aufträge, Zu-3-Satz; Story-Seiten _story; Formeltool und Rückfrage zur Bruch-/Term-Eingabe; Operatoren nach NRW-Liste; Ablaufplan oben und aufklappbar; Sozialformen/Gruppen-Check; Kernkompetenzen; Seitenart Rückblick KA, Suffix _kavb; Schritt für Schritt; Navigationsleiste, keine Google Fonts) – gepflegt im Wartungs-Projekt „Wartung Unterrichtsprojekte".*
