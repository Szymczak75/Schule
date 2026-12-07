# -*- coding: utf-8 -*-
"""
Prüf-Brille für interaktive Lernseiten
======================================
Statischer Linter zu `wiederkehrende_fehler_checkliste.md` und `anweisung_lernseiten.txt`.
Prüft jede HTML-Lernseite auf die Fehler, die dort als wiederkehrend dokumentiert sind.
Gilt für alle vier Projekte (Unterrichtsvorbereitung, HTML erzeugen, Debugging, GeoGebra)
und wird nur per Pull Request im Repo geändert (anweisung_lernseiten.txt, TEIL 0 Nr. 26).

Aufruf:   python3 pruefe.py [ordner_oder_datei ...]
          python3 pruefe.py ordner/ --kurz           (nur Dateien mit Fehlern)

Ausgabe:  pro Datei die gefundenen Verstöße mit Regel-Kürzel.
          Rückgabewert 1, wenn mindestens ein FEHLER gefunden wurde (0 bei nur Hinweisen).

Was dieser Linter NICHT kann (bleibt Handarbeit bzw. Browsertest):
  - ob eine Rückmeldung die Lösung verrät
  - ob Tipps die Rechnung vorwegnehmen
  - ob die Aufgabenwerte fachlich stimmen
  - ob Zuordnungen nach dem Prüfen sichtbar bleiben (braucht einen echten Klick)
  - ob Beispiele, Platzhalter oder Kontrollbilder die Lösung verraten
  - ob die Seite lehrplankonform ist
  - ob der Stand ein Neuladen wirklich vollständig übersteht (Browsertest: Seite
    bearbeiten, neu laden, vergleichen)

Stand: 07.12.2026 (DAUER: Dauer-Speicher (baustein_dauerspeicher.html, 7 Tage) fehlt/verändert/nicht am
       Anfang des <head> oder auf einer EXAM-Seite = FEHLER, TEIL 6.2; STORAGE: localStorage nur im Baustein;
       FTBRUCH: Bruchrechnung Klasse 5–10 mit Freitextfeld ohne Formeltool = Hinweis, TEIL 4.7;
       05.12.2026: STORYEN: Story ohne englische Fassung STORY.en bzw. unvollständig = Hinweis, Sprachfach mit STORY.en = Hinweis, TEIL 2.11;
       03.12.2026: VORAUS: Story ohne Meta-Tag voraussetzungen bzw. Adventskalender ohne jahr = FEHLER, TEIL 2.11;
       01.12.2026: KERN: Story ohne Meta-Tag kernkompetenzen = FEHLER, in jedem Fach, TEIL 2.11;
       DOPPELT nur im selben Gültigkeitsbereich, ohne Kommentare/Zeichenketten –
       lokale Hilfsfunktionen gleichen Namens sind kein Fehler mehr; STORAGE ignoriert Kommentare
       („kein localStorage"); Neulade-Schutz TEIL 6.1: NEULADEN nennt Stufe 1/2, Stufe-1-Baustein
       verändert/mehrfach = FEHLER, Hinweis NEULADEN1 bei nur Stufe 1;
       UEBUNG: Übungsseiten ohne Ablaufplan, Sozialform und Methoden, TEIL 0 Nr. 39;
       28.11.2026: Planung: Zeitbudget ≤ 70 % bis zur Präsentation (ZEIT, data-stunde/data-min/
       data-rest), drei Wege Umweg/Abkürzung/Profi auf Lernseiten (DIFF), eigener EA-/PA-Ersatz
       bei Sozialform-Wahl (SOZIAL), TEIL 2.10/2.12/3.8; Gruppen-Baustein v3 (Namen, Rollen,
       Phasen-Uhr gc-uhr), Prüfung GCUHR: Uhr-Zeit passt nicht zum Ablaufplan;
       30.11.2026: Story-Engine v21: Prismen und Würfel 'prisma' (luecke/wort/wuerfel); Prüfung STORY: Modus, Stil,
       Seitenzahl 2–8 (2 = Flipkarte), soll auf einer Seite, Lücken = Prismen, Wort lösbar, Nachbarn gleich viele Seiten,
       drehen: 2 nur bei Würfeln mit 6 Seiten;
       30.11.2026: DOPPELT zählt keine Funktionen in Block-Kommentaren (Vorlage szene() im Story-Baustein);
       30.11.2026: Prüfung STORYKI: KI-Bilder in Storys brauchen Etikett „KI“ und fachlichen Warnhinweis
       in intro und ende (TEIL 2.11);
       Story-Engine v20: Wörter antippen (Schreibhilfe w, Übersetzung + Vorlesen);
       Prüfung STORY: w(…) in Antwortknöpfen;
       Story-Engine v19: Fangspiel mit Vollbild-Knopf;
       Story-Engine v18: Fangspiel mit Formen (form), Legende vor dem Start, Mülleimer (muell); Prüfung STORY: Form, Form+Farbe eindeutig;
       Story-Engine v15: Suchbild 'suchbild' (Stellen im Bild antippen); Prüfung STORY: Bild, Punkte, x/y;
       Story-Engine v14: Fangspiel 'fang' (Teilchen antippen); Prüfung STORY: Sorten, ok-Teilchen, Farbe, Ziel, Zeit;
       27.11.2026: Story-Engine v13: Antwort am Wegende bei 'kurs'/'fahrzeug'; v12: Steinweg 'reihe' und Lückenfelder 'luecken'; Prüfung STORY: Teile/Lösungen, Zeilen;
       Story-Engine v9: falsch gelöstes Rätsel bleibt sichtbar, Umweg mit Banner;
       Story-Engine v8: Symbolwand 'wand' – Runen in Nischen sortieren; Prüfung STORY:
       2–4 Nischen, 3–12 Zeichen, jede Nische gültig, bekannte und verschiedene Runen;
       26.11.2026: Story-Engine v7: Wegwahl 'kurs' – Steuerrad, Personen, Wesen; Prüfung STORY:
       genau eine richtige Option, 2–5 Optionen, bekannte modus/fahrzeug/wesen;
       Story-Engine v6: Fantasy-Stil;
       25.11.2026: Story-Engine v5: Spielzeug-Paket – 8 neue Rätselgeräte;
       Story-Engine v4: Fantasie-Paket – Edelsteine, Uhr mit Minutenring, Hebel,
       Korrekturrunde; Prüfung STORY: Uhr-Bruch muss auf Stunden (≤ 12) und Minuten (≤ 60) passen;
       Story-Engine v3: Rätselgeräte uhr/schloss/steck/felder/schalter,
       Prüfung STORY kennt die neuen Antwortarten und prüft Diamanten-Steckplätze;
       Formeltool v2: Tastenleiste dezent unter dem Feld, nur bei aktivem Feld,
       Prüfung FT/FTALT; Dino-CSS mit Kommentarrest aus dem Baustein, Prüfung TREX;
       22.11.2026: Story-Seiten im Ordner spiele/ der Jahrgangsstufe, Prüfung STORYORDNER;
       Rückblick-KA-Engine v6 und SfS-Engine v3 mit Formeltool, art term;
       Story-Engine v2: Testcode STORY.testcode für SuS-Testgruppen, Prüfung STORY;
       Story-Seiten _story aus baustein_story.html, Prüfung STORY, TEIL 2.11;
       Formeltool baustein_formeltool.html, Prüfung FT, TEIL 4.7;
       21.11.2026: Operatoren nach NRW-Liste: Prüfung OPERATOR meldet die aufgehobene
       Regel „bestimme = kein Rechenweg“, TEIL 3.2a;
       19.11.2026: Ablaufplan oben und aufklappbar, Prüfung ABLAUF, TEIL 3.8;
       EXAM-Seiten _exam aus _wartung/exam/baustein_exam.html: typ Exam, ohne
       Navigationsleiste, MathJax nur bei Formeln, Anrede nur im EXAM-INHALT, Prüfung EXAM;
       Navigationsleiste v7 mit schwebendem QR-Knopf, Prüfung NAV;
       Gruppenarbeit: Baustein Gruppen-Check, Regeln GC/GCALT/GRUPPE, TEIL 2.10;
       Kernkompetenzen: Meta-Tag kernkompetenzen, Prüfung KERN, TEIL 2.9;
       Rückblick-KA-Engine v5: Anrede über data-anrede, Kurswahl für Parallelkurse (KA.kurse);
       Rückblick-KA-Engine v4 mit KA.kern / Karte „Fit bleiben";
       Navigationsleiste v6 mit neutralen Feedback-Texten; Anrede: Oberstufe „Sie", Prüfung ANREDE, TEIL 3.7;
       Rückblick-KA-Engine v2: negative soll-Werte, art 'zeichen';
       Rückblick KA _rbka aus baustein_rueckblick_klassenarbeit.html, TEIL 2.8; neues Suffix
       _kavb für KA-Vorbereitung, TEIL 9; Schritt für Schritt _sfs, TEIL 2.7; Navigationsleiste
       Pflicht, TEIL 3.6; Google Fonts nicht mehr erlaubt, TEIL 8.1)
"""
import io
import os
import re
import sys
import glob
import colorsys

# ---------------------------------------------------------------- Farbschema
ERLAUBTE_FARBEN = {
    '#22303f', '#ffffff', '#fff', '#1e7d32', '#c1272d',
    '#b8860b', '#fdf3d9', '#96690a',
    '#c97a2e', '#a5611e', '#fbeee0', '#faf7f2', '#e4dcd0',
    '#2f5fa6', '#1f4680', '#e6eefb', '#f6f8fb', '#dbe3ee',
    '#6b7686', '#eef0f3', '#f7f8fa', '#e2e6ec',
}
BEKANNT_FALSCH = {'#e07b1a', '#d98324', '#e8943c', '#1565c0', '#1976d2'}

META_PFLICHT = ['description', 'keywords', 'typ', 'klasse', 'fach', 'oberthema', 'thema']
SUFFIX_TYP = {'_ls': 'Lernseite', '_ue': 'Übung', '_test': 'Test',
              '_rbka': 'Rückblick KA', '_kavb': 'KA-Vorbereitung',
              '_rb': 'Rückblick', '_ka': 'Klassenarbeit',
              '_bonus': 'Bonus', '_sfs': 'Schritt für Schritt', '_exam': 'Exam',
              '_story': 'Story'}
ERLAUBTE_HOSTS = ('cdn.jsdelivr.net/npm/mathjax',)   # Google Fonts seit 16.10.2026 nicht mehr

# Schritt-für-Schritt-Engine (baustein_schritt_fuer_schritt.html, TEIL 2.7)
SFS_TYP = 'Schritt für Schritt'
SFS_VERSION = 'v3'
SFS_MARKE = 'BAUSTEIN: Schritt-für-Schritt-Engine'

# Rückblick-KA-Engine (baustein_rueckblick_klassenarbeit.html, TEIL 2.8)
RBKA_TYP = 'Rückblick KA'
RBKA_VERSION = 'v6'
RBKA_MARKE = 'BAUSTEIN: Rückblick-KA-Engine'

# Story-Engine (baustein_story.html, TEIL 2.11)
STORY_TYP = 'Story'
STORY_VERSION = 'v26'
STORY_MARKE = 'BAUSTEIN: Story-Engine'
STORY_ARTEN = ('zahl', 'bruch', 'term', 'text', 'wahl',                 # v1/v2
               'uhr', 'schloss', 'steck', 'felder', 'schalter',      # v3: Rätselgeräte
               'wuerfel', 'karten', 'abakus', 'thermo', 'zeit',      # v5: Spielzeug-Paket
               'gitter', 'kompass', 'regler',
               'kurs',                                                # v7: Wegwahl
               'wand',                                                # v8: Symbolwand
               'reihe', 'luecken',                                    # v12: Steinweg, Lückenfelder
               'fang',                                                # v14: Fangspiel
               'suchbild',                                            # v15: Suchbild
               'prisma',                                              # v21: Prismen und Würfel
               'pfeil', 'zeigen')                                     # v23: Pfeil und Bogen, Stelle zeigen
STORY_KURS_MODUS = ('fahrzeug', 'gruppe', 'wesen')
STORY_FAHRZEUGE = ('boot', 'uboot', 'floss', 'schlitten', 'kutsche', 'lore', 'ballon', 'rakete')
STORY_GELAENDE = ('wasser', 'tiefsee', 'zelle', 'schnee', 'land', 'himmel', 'weltall')
STORY_RUNEN = ('sonne', 'mond', 'stern', 'auge', 'spirale', 'welle', 'blitz', 'schluessel', 'krone', 'blatt',
               'dreieck', 'raute')
STORY_WESEN = ('eule', 'fuchs', 'drache', 'roboter', 'geist', 'zwerg', 'golem', 'fee', 'troll', 'organell')

# Formeltool (baustein_formeltool.html, TEIL 4.7)
FT_VERSION = 'v2'
FT_MARKE = 'BAUSTEIN: Formeltool-Engine'

# EXAM-Seiten (_wartung/exam/baustein_exam.html, anweisung_exam.md)
EXAM_TYP = 'Exam'
EXAM_VERSION = 'v1'
EXAM_MARKE = 'BAUSTEIN: EXAM-Seite'
EXAM_INHALT = re.compile(r'var EXAM = \{.*?\n\};', re.S)

# Gruppenarbeit & Gruppen-Check (baustein_gruppencheck.html, TEIL 2.10)
GC_VERSION = 'v3'
GC_MARKE = 'BAUSTEIN: Gruppen-Check-Engine'

# Kernkompetenzen (kernkompetenzen.md, TEIL 2.9): Anzahl Kürzel je Jahrgang.
# Ändert sich kernkompetenzen.md, wird diese Tabelle mitgezogen. Klasse 9: noch keine Liste.
KERN_ANZAHL = {5: 8, 6: 6, 7: 12, 8: 20, 9: 0, 10: 12}
KERN_TYPEN = ('Übung', 'Test', 'Rückblick', 'KA-Vorbereitung', 'Rückblick KA', 'Schritt für Schritt', 'Story')
KERN_KUERZEL = re.compile(r'^K(\d{1,2})-(\d{1,2})$')

# Neulade-Schutz Stufe 1 (baustein_neuladeschutz.html, TEIL 6.1) – nur für Bestandsseiten
NS1_VERSION = 'v1'
NS1_MARKE = 'BAUSTEIN: Neulade-Schutz Stufe 1'
NS1_BLOCK = re.compile(r'<!-- =+\s*BAUSTEIN: Neulade-Schutz Stufe 1.*?ENDE BAUSTEIN Neulade-Schutz Stufe 1 =+ -->',
                       re.S)

# Dauer-Speicher (baustein_dauerspeicher.html, TEIL 6.2): sessionStorage 7 Tage im localStorage sichern
DS_VERSION = 'v1'
DS_MARKE = 'BAUSTEIN: Dauer-Speicher'
DS_BLOCK = re.compile(r'<!-- =+\s*BAUSTEIN: Dauer-Speicher.*?ENDE BAUSTEIN Dauer-Speicher =+ -->', re.S)

# Navigationsleiste (baustein_navigation.html, TEIL 3.6)
NAV_VERSION = 'v7'
NAV_START = 'https://szymczak75.github.io/Schule/dino_hub.html'
NAV_BLOCK = re.compile(r'<!-- =+\s*BAUSTEIN: Navigationsleiste.*?ENDE BAUSTEIN Navigationsleiste =+ -->',
                       re.S)


def _hex_norm(x):
    x = x.lower()
    if len(x) == 4:
        x = '#' + x[1] * 2 + x[2] * 2 + x[3] * 2
    return x


def _hue(x):
    x = _hex_norm(x)
    r, g, b = (int(x[i:i + 2], 16) / 255 for i in (1, 3, 5))
    h, l, s = colorsys.rgb_to_hls(r, g, b)
    return h * 360, s, l


def _ohne_code(h):
    """<code>-Inhalte entfernen – dort sind Schrägstriche echte GeoGebra-Eingaben."""
    return re.sub(r'<code>.*?</code>', '<code/>', h, flags=re.S)


def _style_bloecke(h):
    return "\n".join(re.findall(r'<style>(.*?)</style>', h, re.S))


def _skript_bloecke(h):
    return "\n".join(re.findall(r'<script>(.*?)</script>', h, re.S))


def _koerper_text(h):
    """Sichtbarer Text: ohne style, script und code."""
    t = re.sub(r'<style>.*?</style>', ' ', h, flags=re.S)
    t = re.sub(r'<script.*?</script>', ' ', t, flags=re.S)
    t = re.sub(r'<code>.*?</code>', ' ', t, flags=re.S)
    return t


# Anrede (TEIL 3.7): Du-Formen, die auf Oberstufenseiten nicht vorkommen dürfen
DU_WORT = re.compile(r'\b(?:du|dich|dir|dein(?:e[mnrs]?)?|Du|Dich|Dir|Dein(?:e[mnrs]?)?)\b')
# Du-Imperative am Satzanfang („Bestimme …"), ohne folgendes „Sie"
DU_IMPERATIV = re.compile(
    r'(?:^|[.!?:;>"„(–]\s*|\n\s*)'
    r'(Bestimme|Berechne|Prüfe|Wähle|Gib|Nenne|Zeichne|Löse|Erkläre|Begründe|Ordne|Vergleiche|'
    r'Setze|Schreibe|Trage|Tippe|Ziehe|Überlege|Nutze|Probiere|Lies|Markiere|Ergänze|Beschreibe|'
    r'Untersuche|Skizziere|Gehe|Achte|Versuche|Schau|Hol|Wende|Erkunde|Fülle|Klicke|Öffne|'
    r'Multipliziere|Addiere|Subtrahiere|Dividiere|Rechne|Entscheide|Notiere|Formuliere|Zeige|'
    r'Beweise|Bilde|Leite|Vereinfache|Forme|Kürze|Beobachte|Verändere|Verschiebe|Stelle(?=\s+(?:die|den|das|dem|eine|einen|ein|sie|ihn|es|dir|dich|fest|zuerst|dann|dein\w*))|Teste|'
    r'Denk|Denke|Merke|Sieh|Gib)\b(?!\s+(?:Sie|ich|wir)\b)(?!\()', re.M)   # Wort direkt vor ( ist ein GeoGebra-Befehl
_JS_STR = r"'(?:[^'\\\n]|\\.)*'|\"(?:[^\"\\\n]|\\.)*\""
# Umschaltstellen „SIE ? 'Sie …' : 'du …'" (GeoGebra-helfer.js) sind kein Verstoß
_SIE_WEICHE = re.compile(r'\bSIE\s*\?\s*(?:%s)\s*:\s*(?:%s)' % (_JS_STR, _JS_STR))


def _du_formen(eigen, js, mit_skript):
    """Du-Formen im sichtbaren Text, in Attributen und (optional) in Skript-Zeichenketten."""
    t = re.sub(r'<!--.*?-->', ' ', eigen, flags=re.S)
    attr = ' '.join(re.findall(r'\b(?:placeholder|aria-label|title|alt|data-(?!anrede|version)[\w-]+)="([^"]*\s[^"]*)"', t))
    t = re.sub(r'<[^>]+>', ' ', _koerper_text(t)) + ' ' + attr
    funde = DU_WORT.findall(t) + DU_IMPERATIV.findall(t)
    if mit_skript:
        j = re.sub(r'/\*.*?\*/', ' ', js, flags=re.S)
        j = re.sub(r'(?<![:\'"\\])//[^\n]*', ' ', j)
        j = _SIE_WEICHE.sub(' ', j)
        for z in re.findall(_JS_STR + r'|`[^`]*`', j):
            z = re.sub(r'<code\b.*?</code>', ' ', z)                # Code (GeoGebra-Eingaben) ist kein Text
            z = re.sub(r'\b(?!placeholder|aria-label|title|alt)[\w-]+=\\?"[^"\\]*\\?"', ' ', z)   # Attributwerte (class="…") sind kein Text
            funde += DU_WORT.findall(z) + DU_IMPERATIV.findall(z[1:-1])
    return funde


def _js_ohne_kommentare(js):
    """JS-Quelltext mit Kommentaren und Zeicheninhalten (Strings, Templates, Regex) als Leerzeichen.
    Klammern und Zeilen bleiben erhalten, damit Gültigkeitsbereiche erkennbar sind."""
    aus = []
    i, n = 0, len(js)
    letztes = ''                          # letztes bedeutsames Zeichen (für Regex-Erkennung)
    while i < n:
        c = js[i]
        z = js[i:i + 2]
        if z == '/*':
            e = js.find('*/', i + 2)
            e = n if e < 0 else e + 2
            aus.append(re.sub(r'[^\n]', ' ', js[i:e]))
            i = e
            continue
        if z == '//':
            e = js.find('\n', i)
            e = n if e < 0 else e
            aus.append(' ' * (e - i))
            i = e
            continue
        if c in '\'"`' or (c == '/' and (letztes == '' or letztes in '(,=:[!&|?{};+-*%<>~^'
                                          or re.search(r'\breturn\s*$', ''.join(aus[-12:])))):
            ende = '/' if c == '/' else c
            j = i + 1
            klasse = False                # [ … ] in Regex: / beendet nicht
            while j < n:
                d = js[j]
                if d == '\\':
                    j += 2
                    continue
                if c == '/' and d == '[':
                    klasse = True
                elif c == '/' and d == ']':
                    klasse = False
                elif d == ende and not klasse:
                    break
                elif d == '\n' and c != '`':
                    break                 # unvollständig – Zeile beenden
                j += 1
            j = min(j + 1, n)
            aus.append(c + re.sub(r'[^\n]', ' ', js[i + 1:j - 1]) + (js[j - 1] if j - 1 > i else ''))
            letztes = 'x'
            i = j
            continue
        aus.append(c)
        if not c.isspace():
            letztes = c
        i += 1
    return ''.join(aus)


def _doppelte_funktionen(js):
    """[(name, anzahl)] für Funktionsdeklarationen, die im selben Block mehrfach stehen.
    Alle <script>-Blöcke teilen sich den globalen Bereich (Tiefe 0)."""
    t = _js_ohne_kommentare(js)
    stapel = [0]                          # Startposition des aktuellen Blocks (0 = global)
    funde = {}
    for m in re.finditer(r'[{}]|(?:^|(?<=[\s;{}]))function\s+([A-Za-z_$][\w$]*)\s*\(', t, re.M):
        g = m.group(0)
        if g == '{':
            stapel.append(m.start() + 1)
        elif g == '}':
            if len(stapel) > 1:
                stapel.pop()
        else:
            # Ausdrücke wie „x = function f(){…}“ oder „(function f(){…})“ sind keine Deklarationen
            davor = t[max(0, m.start() - 80):m.start()].rstrip()
            if davor and davor[-1] in '=(,:?!&|+-*/<>[':
                continue
            schluessel = (stapel[-1], m.group(1))
            funde[schluessel] = funde.get(schluessel, 0) + 1
    gesamt = {}
    for (_, name), anzahl in funde.items():
        if anzahl > 1:
            gesamt[name] = max(gesamt.get(name, 0), anzahl)
    return sorted(gesamt.items())


# v26 (Story zweisprachig): STORY.en vom deutschen Datenblock trennen, damit die Karten-Prüfungen
# nur die deutsche Fassung zählen; die englische Fassung wird eigens geprüft (STORYEN).
SPRACHFAECHER = ('englisch', 'deutsch', 'franz', 'latein', 'spanisch', 'italienisch', 'niederl',
                 'russisch', 'tuerkisch', 'türkisch', 'chinesisch', 'griechisch')


def _klammer_ende(t, i):
    """Index hinter der zu t[i] ('{' oder '[') passenden Klammer; Zeichenketten und Kommentare zählen nicht."""
    tiefe, q, n = 0, None, len(t)
    while i < n:
        c = t[i]
        if q:
            if c == '\\':
                i += 2
                continue
            if c == q:
                q = None
        elif c in '\'"`':
            q = c
        elif t.startswith('/*', i):
            j = t.find('*/', i + 2)
            i = n if j < 0 else j + 2
            continue
        elif t.startswith('//', i):
            j = t.find('\n', i)
            i = n if j < 0 else j
            continue
        elif c in '{[(':
            tiefe += 1
        elif c in '}])':
            tiefe -= 1
            if tiefe == 0:
                return i + 1
        i += 1
    return n


def _story_ohne_en(d):
    """(deutscher Datenblock ohne en: {…}, Text von en: {…} oder '')."""
    m = re.search(r'(?<![\w.$])en\s*:\s*\{', d)
    if not m:
        return d, ''
    e = _klammer_ende(d, m.end() - 1)
    return d[:m.start()] + d[e:], d[m.end() - 1:e]


def _liste_objekte(t):
    """Die obersten {…}-Einträge einer Liste '[ {…}, {…} ]'."""
    teile, i = [], t.find('[') + 1
    while 0 < i < len(t):
        j = t.find('{', i)
        k = t.find(']', i)
        if j < 0 or (0 <= k < j):
            break
        e = _klammer_ende(t, j)
        teile.append(t[j:e])
        i = e
    return teile


def pruefe(pfad):
    """Gibt eine Liste (stufe, kuerzel, meldung) zurück. stufe: 'FEHLER' | 'HINWEIS'."""
    h = io.open(pfad, encoding='utf-8').read()
    name = os.path.basename(pfad)
    # Seiteneigener Teil ohne den Navigations-Baustein: dessen Skript und Feedback-Textfeld
    # gehören nicht zur Aufgabenlogik (sonst Fehlalarme bei DOPPELT und NEULADEN).
    # Reine Weiterleitung einer umbenannten Seite (hubignore + refresh) ist keine Lernseite.
    if 'name="hubignore"' in h and 'http-equiv="refresh"' in h:
        return []
    eigen = DS_BLOCK.sub(' ', NAV_BLOCK.sub(' ', h))
    css = _style_bloecke(h)
    js = _skript_bloecke(eigen)
    text = _koerper_text(h)
    ohne_code = _ohne_code(h)
    f = []

    def fehler(k, m):
        f.append(('FEHLER', k, m))

    def hinweis(k, m):
        f.append(('HINWEIS', k, m))

    # ---------------------------------------------------- 1 Kopf & Meta
    meta = {}
    for m in re.finditer(r'<meta\s+name="([^"]+)"\s+content="([^"]*)"', h):
        meta[m.group(1)] = m.group(2)
    for schluessel in META_PFLICHT:
        if schluessel not in meta:
            fehler('META', 'Meta-Tag fehlt: %s' % schluessel)
        elif not meta[schluessel].strip():
            fehler('META', 'Meta-Tag leer: %s' % schluessel)

    basis = name[:-5] if name.endswith('.html') else name
    suffix = next((s for s in sorted(SUFFIX_TYP, key=len, reverse=True) if basis.endswith(s)), None)
    if suffix and 'typ' in meta and meta['typ'] != SUFFIX_TYP[suffix]:
        fehler('TYP', 'Suffix %s erwartet typ="%s", gesetzt ist typ="%s"'
               % (suffix, SUFFIX_TYP[suffix], meta['typ']))
    if suffix is None:
        hinweis('TYP', 'Dateiname trägt kein bekanntes Suffix')

    exam = EXAM_MARKE in h
    exam_inhalt = EXAM_INHALT.search(h)
    exam_inhalt = exam_inhalt.group(0) if exam_inhalt else ''
    if exam and '\\(' not in exam_inhalt and '\\[' not in exam_inhalt:
        pass                                   # EXAM ohne Formeln braucht kein MathJax
    elif 'tex-svg.js' not in h:
        fehler('MATHJAX', 'MathJax nicht eingebunden')
    elif 'inlineMath' not in h:
        fehler('MATHJAX', 'MathJax-Konfiguration (inlineMath) fehlt')

    # Nur nachgeladene Ressourcen zählen (src=…, <link href=…>). Ein normaler Link <a href=…>
    # (Startseite, Video-Link-Karte, TEIL 8.2) lädt nichts nach.
    for m in re.finditer(r'<(\w+)\b[^>]*?\b(?:src|href)="(https?://[^"]+)"', h):
        if m.group(1).lower() == 'a':
            continue
        url = m.group(2)
        if not any(g in url for g in ERLAUBTE_HOSTS):
            if 'fonts.googleapis.com' in url or 'fonts.gstatic.com' in url:
                fehler('EXTERN', 'Google Fonts nicht mehr erlaubt (Datenschutz) – Link '
                                 'entfernen, Systemschrift genügt (TEIL 8.1)')
            else:
                fehler('EXTERN', 'nicht erlaubte externe Ressource: %s' % url[:70])
    if '@import' in h and 'fonts.googleapis.com' in h:
        fehler('EXTERN', 'Google Fonts per @import – entfernen, Systemschrift genügt (TEIL 8.1)')

    ordner = os.path.dirname(os.path.abspath(pfad))
    for m in re.finditer(r'(?:src|href)="(?!https?://|#|data:|mailto:)([^"]+)"', h):
        ziel = m.group(1)
        if not os.path.exists(os.path.join(ordner, ziel)):
            fehler('DATEI', 'verweist auf nicht vorhandene Datei: %s' % ziel)

    # ---------------------------------------------------- 2 Farben & Typografie
    # Story-Engine v6: der Fantasy-Stil der Rätselgeräte (Messing, Holz, Pergament …) hat eigene Töne
    css_farben = re.sub(r'/\* v6: Fantasy-Stil der Rätselgeräte \*/.*?(?=@media \(prefers-reduced-motion)', '', css, flags=re.S)
    for hexw in set(re.findall(r'#[0-9a-fA-F]{6}\b|#[0-9a-fA-F]{3}\b', css_farben)):
        nh = _hex_norm(hexw)
        if nh in BEKANNT_FALSCH:
            fehler('FARBE', 'bekannt falscher Ton: %s' % hexw)
            continue
        if nh in ERLAUBTE_FARBEN:
            continue
        grad, saettigung, helligkeit = _hue(nh)
        if saettigung > 0.35 and (18 <= grad <= 48 or 195 <= grad <= 250):
            hinweis('FARBE', 'eigener Orange-/Blauton außerhalb des Schemas: %s' % hexw)

    for m in re.finditer(r'font-size:\s*([0-9.]+)(rem|px|em)', css):
        wert, einheit = float(m.group(1)), m.group(2)
        if (einheit == 'rem' and wert < 1) or (einheit == 'px' and wert < 16):
            fehler('SCHRIFT', 'font-size unter 16px: %s%s' % (m.group(1), einheit))
    em_ketten = [m for m in re.findall(r'font-size:\s*([0-9.]+)em', css) if float(m) != 1]
    if len(em_ketten) > 2:
        hinweis('SCHRIFT', 'mehrere em-Schriftgrößen (%d) – Gefahr multiplizierter Ketten'
                % len(em_ketten))

    # ---------------------------------------------------- 6 Formeln & Rendering
    if re.search(r'(?:^|[};])\s*svg\s*\{', css):
        fehler('SVGGLOBAL', 'globale svg-Regel – bläht MathJax-Formeln auf')
    for m in re.finditer(r'([.#][\w-]+)\s+svg\s*\{', css):
        fehler('SVGNACHFAHRE',
               '%s svg{…} ist ein Nachfahren-Selektor: trifft auch MathJax-SVGs im '
               'selben Container. Auf "%s > svg" ändern.' % (m.group(1), m.group(1)))
    for m in re.finditer(r'mjx-container[^{]*\{([^}]*)\}', css):
        inhalt = m.group(1)
        rest = re.sub(r'max-width:\s*100%;?|overflow-x:\s*auto;?|\s', '', inhalt)
        if re.search(r'(width|height|font-size|transform)', rest):
            fehler('MJXGROESSE', 'Größenregel auf mjx-container: %s' % inhalt.strip()[:60])
    if re.search(r'\.frac\s+span', css):
        fehler('FRAC', '.frac span ist ein Nachfahren-Selektor – erzeugt Doppelbrüche')
    if re.search(r'>\s*\d+\s*/\s*\d+\s*<', ohne_code):
        fehler('BRUCH', 'Bruch mit Schrägstrich außerhalb von <code>')
    for rest in re.findall(r'\\(?:;|quad|qquad|,)', re.sub(r'\\\(.*?\\\)', ' ', text, flags=re.S)):
        fehler('LATEXREST', 'LaTeX-Abstandsbefehl außerhalb von \\(…\\): %s' % rest)
        break
    if 'tex-svg.js' in h and 'mathNotfall' not in h and 'MATHJAX-FALLBACK' not in h:
        hinweis('NOTFALL', 'MathJax-Notfall-Anzeige fehlt (baustein_mathjax_notfall.js)')
    for m in re.finditer(r'MathJax\.typesetPromise\(', js):
        davor = js[max(0, m.start() - 160):m.start()]
        if 'window.MathJax' not in davor and 'try' not in davor:
            fehler('TYPESET', 'MathJax.typesetPromise ohne Absicherung '
                              '(if(window.MathJax …) + try/catch)')
            break
    # Nur Funktionen im SELBEN Gültigkeitsbereich zählen (01.12.2026): gleichnamige lokale
    # Hilfsfunktionen in verschiedenen Funktionen/IIFEs (z. B. malen() je Aufgabentyp) sind korrekt.
    # Kommentare und Zeichenketten zählen nicht (Vorlage szene() im Story-Baustein).
    for n, anzahl in _doppelte_funktionen(js):
        fehler('DOPPELT', 'Funktion %s() ist %d-mal im selben Gültigkeitsbereich definiert – '
                          'die letzte gewinnt stillschweigend' % (n, anzahl))
    if '\\color{' in h:
        fehler('COLORCMD', '\\color{…} in einer Formel – zieht eine CDN-Extension nach')
    if re.search(r'textContent\s*=\s*[\'"`][^\'"`]*\\\(', js):
        fehler('TEXTCONTENT', 'Formel per textContent gesetzt – bleibt Rohtext')

    # ---------------------------------------------------- 3 Kartengerüst
    typ = meta.get('typ', '')
    # Reiter-Knöpfe; „ka“ = Auswertung auf einigen Klasse-5-Seiten. Nur echte <button>, nicht JS-Selektoren.
    tabs = re.findall(r'<button[^>]*data-ziel="k(?:\d+|a)"[^>]*>([^<]*)', h)
    # TEIL 0 Nr. 39 (01.12.2026): Übungsseiten sind rein – kein Ablaufplan, keine Sozialform/Methode
    if typ == 'Übung':
        teile = [n for n, mu in [('Ablaufplan', r'<details[^>]*class="plan'), ('Phasen-Uhr', r'data-phasen='),
                                  ('Sozialform-Wahl/Gruppen-Check', r'class="gc-|BAUSTEIN: Gruppen-Check'),
                                  ('Lerntempoduett', r'class="duett'), ('Partnerkontrolle', r'class="partner'),
                                  ('Plakat-/Museumsgang-Auftrag', r'class="plakat')] if re.search(mu, h)]
        if teile:
            hinweis('UEBUNG', 'Übungsseite mit %s – Übungsseiten sind rein, der Stundenablauf gehört ins '
                              'Planungs-Docx (TEIL 0 Nr. 39)' % ', '.join(teile))
    if typ in ('Übung', 'Test', 'Rückblick', 'KA-Vorbereitung', SFS_TYP):
        if not re.search(r'Auswertung', h):
            fehler('AUSWERTUNG', '%s ohne Auswertungskarte' % typ)
        if not re.search(r'Wiederholung', h):
            fehler('WIEDERHOLUNG', '%s ohne Wiederholungskarte' % typ)
        elif len(tabs) >= 2 and 'Wiederholung' not in tabs[-2]:
            hinweis('WIEDERHOLUNG',
                    'Wiederholungskarte ist nicht die vorletzte Karte (vorletzte: %s)'
                    % tabs[-2].strip())
    # Kernkompetenzen (TEIL 2.9): Meta-Tag mit Kürzeln, keine aus späteren Jahrgängen
    kern_meta, kern_modus = [], 'ja'      # Abfrage TEIL 2.9: ja | passend | nein
    kl = meta.get('klasse', '')
    kl_zahl = int(kl) if kl.isdigit() else None
    if 'kernkompetenzen' in meta:
        roh = meta['kernkompetenzen'].strip()
        if roh.lower() == 'keine':
            kern_modus, roh = 'nein', ''
        elif roh.lower().startswith('passend:'):
            kern_modus, roh = 'passend', roh.split(':', 1)[1].strip()
        if kern_modus == 'nein':
            pass
        elif not roh or 'ANPASSEN' in roh:
            fehler('KERN', 'Meta-Tag kernkompetenzen ist leer bzw. noch nicht ausgefüllt')
        else:
            for k in [x.strip() for x in roh.split(',') if x.strip()]:
                km = KERN_KUERZEL.match(k)
                if not km or int(km.group(1)) not in KERN_ANZAHL or \
                   not 1 <= int(km.group(2)) <= KERN_ANZAHL[int(km.group(1))]:
                    fehler('KERN', 'unbekanntes Kürzel im Meta-Tag kernkompetenzen: %s '
                                   '(siehe kernkompetenzen.md)' % k)
                    continue
                kern_meta.append(k)
                if kl_zahl is not None and int(km.group(1)) > kl_zahl:
                    fehler('KERN', '%s stammt aus Klasse %s – auf einer Seite der Klasse %s ist das '
                                   'Vorgriff, keine Wiederholung (TEIL 2.9)' % (k, km.group(1), kl))
    elif typ == STORY_TYP:
        fehler('KERN', 'Story ohne Meta-Tag kernkompetenzen – Kürzel, „passend: …“ oder „keine“ '
                       'eintragen; die Startseite zeigt sie im Mouseover und in der Suche (TEIL 2.11)')
    elif meta.get('fach') == 'mathe' and typ in KERN_TYPEN and \
            meta.get('oberthema') != 'GeoGebra Suite':
        hinweis('KERN', 'Meta-Tag kernkompetenzen fehlt – welche Kernkompetenzen nutzt die Seite? '
                        '(TEIL 2.9, beim Debuggen nachtragen)')
    if meta.get('fach') == 'mathe' and typ in ('Rückblick', 'KA-Vorbereitung') and kern_modus == 'ja' and \
            meta.get('oberthema') != 'GeoGebra Suite':
        if not any('Kernkompetenz' in t for t in tabs) and \
                not re.search(r'Wiederholung\s*(?:·|&middot;)\s*Kernkompetenzen', h):
            hinweis('KERN', '%s ohne Karte „Wiederholung · Kernkompetenzen" (TEIL 2.9)' % typ)
        elif len(kern_meta) < 3:
            hinweis('KERN', '%s: Kernkompetenz-Karte soll mindestens drei Kürzel mischen '
                            '(im Meta-Tag stehen %d)' % (typ, len(kern_meta)))

    # Schritt für Schritt (TEIL 2.7): Engine-Baustein, jeder Schritt mit Lösung, eindeutige Schritt-IDs
    ohne_kommentar = re.sub(r'<!--.*?-->', ' ', h, flags=re.S)
    if typ == SFS_TYP:
        if SFS_MARKE not in h:
            fehler('SFS', 'typ="%s" ohne Engine aus baustein_schritt_fuer_schritt.html' % SFS_TYP)
        elif '%s  (%s' % (SFS_MARKE, SFS_VERSION) not in h:
            hinweis('SFSALT', 'Schritt-für-Schritt-Engine ist nicht die aktuelle Fassung %s – '
                              'Baustein ersetzen' % SFS_VERSION)
        n_schritt = len(re.findall(r'class="schritt"', ohne_kommentar))
        n_loes = len(re.findall(r'class="loesung"', ohne_kommentar))
        if n_schritt == 0:
            fehler('SFS', 'Schritt-für-Schritt-Seite ohne Schritte (div class="schritt")')
        elif n_loes < n_schritt:
            fehler('SFS', '%d Schritte, aber nur %d Lösungen (div class="loesung")' % (n_schritt, n_loes))
        ids = re.findall(r'data-step="([^"]+)"', ohne_kommentar)
        for d in sorted(set(i for i in ids if ids.count(i) > 1)):
            fehler('SFS', 'data-step="%s" mehrfach vergeben – Stände überschreiben sich' % d)
        if 'data-auswertung' not in ohne_kommentar:
            fehler('SFS', 'Auswertungskarte ohne data-auswertung – die Engine füllt sie nicht')
    elif SFS_MARKE in h:
        fehler('TYP', 'Seite nutzt die Schritt-für-Schritt-Engine, trägt aber typ="%s" – '
                      'richtig ist typ="%s" und Suffix _sfs' % (typ, SFS_TYP))
    else:
        titel = re.search(r'<title>(.*?)</title>', h, re.S)
        if titel and re.search(r'schritt\s*f(?:ü|ue)r\s*schritt', titel.group(1), re.I):
            hinweis('SFS', 'Titel nennt „Schritt für Schritt“ – gehört die Seite als _sfs auf '
                           'baustein_schritt_fuer_schritt.html (TEIL 2.7)?')

    # Gruppenarbeit & Gruppen-Check (TEIL 2.10)
    if 'id="gc-box"' in h or GC_MARKE in h:
        if GC_MARKE not in h:
            fehler('GC', 'Teile von baustein_gruppencheck.html ohne dessen Engine')
        else:
            if '%s (%s' % (GC_MARKE, GC_VERSION) not in h:
                hinweis('GCALT', 'Gruppen-Check-Engine ist nicht die aktuelle Fassung %s – '
                                 'Baustein ersetzen' % GC_VERSION)
            gd = re.search(r'var GRUPPE\s*=(.*?)ENDE ANPASSEN', h, re.S)
            if not gd:
                fehler('GC', 'Datenblock var GRUPPE fehlt')
            else:
                if 'ANPASSEN' in gd.group(1):
                    fehler('GC', 'Datenblock GRUPPE noch nicht angepasst (key)')
                checks = re.findall(r"'([^']+)'", (re.search(r'checks:\s*\[(.*?)\]', gd.group(1), re.S)
                                                   or re.search('()', '')).group(1))
                if checks and 'gc-codebox' not in h:
                    fehler('GC', 'GRUPPE.checks gesetzt, aber Codebox (TEIL B) fehlt')
                ohne_kommentar = re.sub(r'<!--.*?-->', '', h, flags=re.S)
                if checks and not re.search(r'GC\.melde\(', ohne_kommentar):
                    fehler('GC', 'Gruppen-Check ohne GC.melde(…) in der Aufgaben-Engine – Sterne werden nie gezählt')
                if checks and 'gc-re-erg' not in h:
                    hinweis('GC', 'Gruppen-Check ohne Teampunkte-Karte (TEIL C)')
            if 'id="gc-box"' in h and 'data-gr="3"' not in h:
                fehler('GC', 'Sozialform-Wahl ohne Gruppengröße 3–7')
    elif re.search(r'Teampunkte berechnen|id="re-erg"', h) and \
            not re.search(r'von\s*(?:\'\s*\+\s*\w+\s*\+\s*\'\s*)?m(?:ö|oe|&ouml;)glichen', h):
        hinweis('GRUPPE', 'Gruppenergebnis ohne Vergleich mit der Höchstpunktzahl („x von max möglichen“, TEIL 2.10)')

    # Rückblick KA (TEIL 2.8): Engine-Baustein, je Teilaufgabe genau zwei Übungen mit soll + 2 Tipps
    if typ == RBKA_TYP:
        if RBKA_MARKE not in h:
            fehler('RBKA', 'typ="%s" ohne Engine aus baustein_rueckblick_klassenarbeit.html' % RBKA_TYP)
        else:
            if '%s (%s' % (RBKA_MARKE, RBKA_VERSION) not in h:
                hinweis('RBKAALT', 'Rückblick-KA-Engine ist nicht die aktuelle Fassung %s – '
                                   'Baustein ersetzen' % RBKA_VERSION)
            daten = re.search(r'var KA\s*=(.*?)ENDE ANPASSEN', h, re.S)
            if not daten:
                fehler('RBKA', 'Datenblock „ANPASSEN: Daten der Klassenarbeit" (var KA = …) fehlt')
            else:
                d = daten.group(1)
                kern_m = re.search(r'\n\s*kern\s*:\s*\[', d)
                kern_d = d[kern_m.end():] if kern_m else ''
                if kern_m:
                    d = d[:kern_m.start()]
                    eintraege = re.split(r"\{\s*kk:\s*'", kern_d)[1:]
                    if not 2 <= len(eintraege) <= 4:
                        hinweis('KERN', 'KA.kern hat %d Kernkompetenzen – vorgesehen sind 2 bis 4 (TEIL 2.8)'
                                % len(eintraege))
                    for e in eintraege:
                        kid = e.split("'", 1)[0]
                        n_ueb = len(re.findall(r'\bfrage:', e))
                        if n_ueb not in (1, 2):
                            fehler('KERN', 'KA.kern %s hat %d Aufgaben statt 1 oder 2' % (kid, n_ueb))
                        n_soll = len(re.findall(r'\bsoll:\s*\[\s*-?\d+\s*,\s*[1-9]\d*\s*\]', e)) + \
                                 len(re.findall(r"\bart:\s*'zeichen'[^}]*?\bsoll:\s*'[<>=]'", e)) + \
                         len(re.findall(r"\bsoll:\s*'(?![<>=]')[^']+'", e))   # art 'term' (v6)
                        if n_soll < n_ueb:
                            fehler('KERN', 'KA.kern %s: nicht jede Aufgabe hat einen gültigen soll-Wert' % kid)
                        if len(re.findall(r'\btipps:\s*\[', e)) < n_ueb:
                            fehler('KERN', 'KA.kern %s: nicht jede Aufgabe hat tipps' % kid)
                        if kid not in kern_meta:
                            hinweis('KERN', 'KA.kern %s steht nicht im Meta-Tag kernkompetenzen' % kid)
                elif meta.get('fach') == 'mathe':
                    hinweis('KERN', 'Rückblick KA ohne KA.kern – Karte „Fit bleiben" fehlt (TEIL 2.8/2.9)')
                ids = re.findall(r"\bid:\s*'([^']+)'", d)
                for x in sorted(set(i for i in ids if ids.count(i) > 1)):
                    fehler('RBKA', 'Teilaufgabe id="%s" mehrfach vergeben' % x)
                teile = re.split(r"\{\s*id:\s*'", d)[1:]
                for t in teile:
                    tid = t.split("'", 1)[0]
                    n_ueb = len(re.findall(r'\bfrage:', t))
                    if n_ueb != 2:
                        fehler('RBKA', 'Teilaufgabe %s hat %d ähnliche Aufgaben statt genau 2' % (tid, n_ueb))
                    n_soll = len(re.findall(r'\bsoll:\s*\[\s*-?\d+\s*,\s*[1-9]\d*\s*\]', t)) + \
                             len(re.findall(r"\bart:\s*'zeichen'[^}]*?\bsoll:\s*'[<>=]'", t)) + \
                         len(re.findall(r"\bsoll:\s*'(?![<>=]')[^']+'", t))   # art 'term' (v6)
                    if n_soll < n_ueb:
                        fehler('RBKA', 'Teilaufgabe %s: nicht jede Übung hat soll: [Zähler, Nenner] '
                                       'bzw. bei art \'zeichen\' soll: \'<\'|\'>\'|\'=\'' % tid)
                    if len(re.findall(r'\btipps:\s*\[', t)) < n_ueb:
                        fehler('RBKA', 'Teilaufgabe %s: nicht jede Übung hat tipps' % tid)
                    if not re.search(r"\bname:\s*'[^']*[A-Za-zÄÖÜäöü]{3}", t) or \
                       re.search(r"\bname:\s*'(Aufgabe|Teilaufgabe)\s*\d", t):
                        hinweis('RBKA', 'Teilaufgabe %s: Kartentitel soll den Rechentyp beschreiben' % tid)
    elif RBKA_MARKE in h:
        fehler('TYP', 'Seite nutzt die Rückblick-KA-Engine, trägt aber typ="%s" – '
                      'richtig ist typ="%s" und Suffix _rbka' % (typ, RBKA_TYP))

    # Story (TEIL 2.11): Engine-Baustein, je Karte Haupträtsel + genau zwei Umwege, Codewörter
    story = STORY_MARKE in h
    story_daten = re.search(r'var STORY\s*=(.*?)ENDE ANPASSEN', h, re.S)
    story_daten = story_daten.group(1) if story_daten else ''
    story_daten, story_en = _story_ohne_en(story_daten)   # v26: englische Fassung getrennt prüfen
    if typ == STORY_TYP:
        if not story:
            fehler('STORY', 'typ="Story" ohne Engine aus baustein_story.html')
        elif '%s (%s' % (STORY_MARKE, STORY_VERSION) not in h:
            hinweis('STORYALT', 'Story-Engine ist nicht die aktuelle Fassung %s – Baustein ersetzen'
                    % STORY_VERSION)
        if (not name.startswith('baustein_')
                and os.path.basename(os.path.dirname(os.path.abspath(pfad))) != 'spiele'):
            hinweis('STORYORDNER', 'Story-Seite liegt nicht im Ordner spiele/ der Jahrgangsstufe '
                    '(<fach>/<klassenordner>/spiele/, TEIL 2.11)')
        # Voraussetzungen und Jahr (seit 03.12.2026, TEIL 2.11): Übersichten storys.html/adventskalender.html
        vor = meta.get('voraussetzungen', '').strip()
        if (not vor or 'ANPASSEN' in vor) and not name.startswith('baustein_'):
            fehler('VORAUS', 'Story ohne ausgefülltes Meta-Tag voraussetzungen – Stichpunkte mit Semikolon, '
                             'was für die Rätsel gebraucht wird (TEIL 2.11, Übersicht storys.html)')
        if (meta.get('oberthema', '').strip().lower() == 'adventskalender'
                or name.lower().startswith('adventskalender')) and not name.startswith('baustein_'):
            if not re.fullmatch(r'\d{4}', meta.get('jahr', '').strip()):
                fehler('VORAUS', 'Adventskalender ohne Meta-Tag jahr (z. B. content="2027") – '
                                 'die Übersicht adventskalender.html sortiert danach (TEIL 2.11)')
        # KI-Bilder (seit 30.11.2026, TEIL 2.11): Etikett „KI“ + fachlicher Warnhinweis in intro und ende
        anp = re.search(r'ANPASSEN: Daten der Story(.*?)ENDE ANPASSEN', h, re.S)
        anp = re.sub(r'[A-Za-z0-9+/=]{300,}', '', anp.group(1)) if anp else ''
        anp, anp_en = _story_ohne_en(anp)
        roh = re.search(r'ANPASSEN: Daten der Story(.*?)ENDE ANPASSEN', h, re.S)
        raster = roh and re.search(r'data:image/(?:webp|png|jpe?g|gif)|[\'"](?:UklGR|iVBORw0KGgo|/9j/)', roh.group(1))
        if raster and not name.startswith('baustein_') and 'KEINE KI-BILDER' not in anp:
            warn = r'KI.{0,400}?fachlich|fachlich.{0,400}?\bKI\b'
            if not re.search(r'KI-Bild|>KI<', anp):
                fehler('STORYKI', 'KI-Bilder ohne Kennzeichnung – Etikett „KI“ an jedem Bild, Alt-Text „(KI-Bild)“ '
                                  '(TEIL 2.11; sonst /* KEINE KI-BILDER */)')
            ip, kp = anp.find('intro:'), anp.find('karten:')
            if ip < 0 or kp < ip or not re.search(warn, anp[ip:kp], re.S):
                fehler('STORYKI', 'Startkarte (intro) ohne Hinweis, dass KI-Bilder fachlich ungenau/falsch sein können '
                                  '(TEIL 2.11)')
            ep = anp.rfind('ende:')
            if ep < 0 or not re.search(warn, anp[ep:], re.S):
                fehler('STORYKI', 'Abspann (ende) ohne Hinweis, dass KI-Bilder fachlich ungenau/falsch sein können '
                                  '(TEIL 2.11)')
            if anp_en and not re.search(r'\bAI\b.{0,400}?(?:inaccurate|incorrect|wrong)|(?:inaccurate|incorrect|wrong).{0,400}?\bAI\b',
                                        anp_en, re.S | re.I):
                hinweis('STORYEN', 'STORY.en ohne englischen Hinweis auf KI-Bilder (z. B. „AI pictures … can be '
                                   'inaccurate or wrong“) in intro und ende (TEIL 2.11)')
        if not story_daten:
            fehler('STORY', 'Datenblock „ANPASSEN: Daten der Story" (var STORY = …) fehlt')
        else:
            d = story_daten
            kp = d.find('karten:')
            karten = re.split(r"\{\s*id:\s*'", d[kp:] if kp >= 0 else '')[1:]
            if len(karten) < 2:
                hinweis('STORY', 'Story mit nur %d Karte(n)' % len(karten))
            codes, n_kk = [], 0
            # v20: w(…) gehört nicht in Antwortknöpfe – dort wählt das Antippen die Antwort
            if re.search(r"\{\s*(?:rune:\s*'[^']*',\s*)?t:\s*(?:'[^']*'\s*\+\s*)?w\(", d):
                hinweis('STORY', "w(…) steht in einer Antwort (optionen/blatt/schalter/zeichen) – "
                                 "Antippen wählt dort die Antwort, die Übersetzung erscheint nicht (TEIL 2.11)")
            for t in karten:
                kid = t.split("'", 1)[0]
                n_r = len(re.findall(r'\braetsel:\s*\{', t))
                if n_r != 3:
                    fehler('STORY', 'Karte %s hat %d Rätsel – vorgesehen sind Haupträtsel + genau zwei '
                                    'Umwege' % (kid, n_r))
                if len(re.findall(r'\bgeschichte:', t)) < 3:
                    fehler('STORY', 'Karte %s: Karte und beide Umwege brauchen eine geschichte' % kid)
                if not re.search(r'\bgeschafft:', t):
                    fehler('STORY', 'Karte %s ohne geschafft-Text' % kid)
                n_soll = len(re.findall(r'\bsoll:\s*(?:\[\s*-?\d+\s*,\s*[1-9]\d*\s*\]|\'[^\']+\'|\[\s*\')', t)) + \
                         len(re.findall(r'\boptionen:\s*\[[^\]]*?\bok:\s*true', t, re.S)) + \
                         len(re.findall(r'\bschalter:\s*\[[^\]]*?\bok:\s*true', t, re.S)) + \
                         len(re.findall(r'\bsteine:\s*\[\s*\{', t)) + \
                         len(re.findall(r'\bblatt:\s*\[[^\]]*?\bok:\s*true', t, re.S)) + \
                         len(re.findall(r'\bsterne:\s*\[\s*\[', t)) + \
                         len(re.findall(r'\bzeichen:\s*\[\s*\{', t)) + \
                         len(re.findall(r'\bteilchen:\s*\[[^\]]*?\bok:\s*true', t, re.S)) + \
                         len(re.findall(r"\bart:\s*'suchbild'", t)) + \
                         len(re.findall(r'\bziele:\s*\[[^\]]*?\bok:\s*true', t, re.S)) + \
                         len(re.findall(r'\bstellen:\s*\[[^\]]*?\bok:\s*true', t, re.S)) + \
                         len(re.findall(r"\bwort:\s*['\[]", t))
                # v3: Antwortarten und Rätselgeräte
                for a in re.findall(r"\bart:\s*'([^']*)'", t):
                    if a not in STORY_ARTEN:
                        fehler('STORY', "Karte %s: unbekannte Antwortart '%s'" % (kid, a))
                for um in re.finditer(r"art:\s*'uhr'[^}]*?\bsoll:\s*\[\s*(\d+)\s*,\s*(\d+)\s*\]", t):
                    kl, gr = sorted((int(um.group(1)), int(um.group(2))))
                    if kl < 1 or kl > 12 or gr > 60:
                        fehler('STORY', 'Karte %s: Bruch-Uhr kann %s/%s nicht zeigen – ein Wert höchstens 12 '
                                        '(Stunden), der andere höchstens 60 (Minuten)' % (kid, um.group(1), um.group(2)))
                for sm in re.finditer(r"\bstrahl:\s*\{\s*bis:\s*(\d+)\s*,\s*teile:\s*(\d+)\s*\}", t):
                    bis, teile = int(sm.group(1)), int(sm.group(2))
                    rest = t[sm.end():]
                    rest = rest[:rest.find('tipps:')] if 'tipps:' in rest else rest
                    for wz, wn in re.findall(r'\bw:\s*\[\s*(\d+)\s*,\s*(\d+)\s*\]', rest):
                        if (int(wz) * teile) % (int(wn) * bis) or int(wz) > int(wn) * bis:
                            fehler('STORY', 'Karte %s: Diamant %s/%s liegt auf keinem Steckplatz des Zahlenstrahls '
                                            '(0 bis %d, %d Teile)' % (kid, wz, wn, bis, teile))
                # v7: Wegwahl – genau eine richtige Option, 2 bis 5 Optionen, bekannte Kennwörter
                for km in re.finditer(r"\bart:\s*'kurs'", t):
                    anf = t.rfind('raetsel:', 0, km.start())
                    end = t.find('tipps:', km.end())
                    seg = t[anf if anf >= 0 else km.start():end if end >= 0 else len(t)]
                    opt = re.search(r'\boptionen:\s*\[(.*?)\]\s*,', seg, re.S)
                    if not opt:
                        fehler('STORY', "Karte %s: 'kurs' ohne optionen" % kid)
                    else:
                        n_opt = len(re.findall(r'\{\s*t:', opt.group(1)))
                        n_ok = len(re.findall(r'\bok:\s*true', opt.group(1)))
                        if n_ok != 1:
                            fehler('STORY', "Karte %s: 'kurs' braucht genau eine richtige Option (ok: true), "
                                            "gefunden %d – mehrere richtige: 'schalter' oder 'karten' mit mehr" % (kid, n_ok))
                        if not 2 <= n_opt <= 5:
                            fehler('STORY', "Karte %s: 'kurs' mit %d Optionen – vorgesehen sind 2 bis 5" % (kid, n_opt))
                        # v13: beim Fahrzeug stehen die Antworten als Schilder am Wegende – lange Sätze passen dort nicht
                        mo = re.search(r"\bmodus:\s*'([^']*)'", seg)
                        if (not mo or mo.group(1) == 'fahrzeug'):
                            texte = re.findall(r"\bt:\s*'((?:[^'\\]|\\.)*)'", opt.group(1))
                            lang = [x for x in texte if len(re.sub(r'\\\(.*?\\\)|<[^>]*>', 'XXXX', x)) > 60]
                            # Formeln brechen nicht um: bei 4–5 Wegen wird eine Spalte am Handy (≈ 90 px) zu schmal
                            breit = [x for x in re.findall(r"\bm\('((?:[^'\\]|\\.)*)'\)", opt.group(1)) if len(x.replace(' ', '')) > 9]
                            if breit and n_opt >= 4:
                                hinweis('STORY', "Karte %s: 'kurs'/'fahrzeug' mit %d Wegen und breiter Formel (%s) – am Handy zu schmal; "
                                                 "höchstens 3 Wege oder kürzere Terme" % (kid, n_opt, breit[0]))
                            if lang:
                                hinweis('STORY', "Karte %s: 'kurs'/'fahrzeug' mit langer Antwort (%d Zeichen) – die Antworten "
                                                 "stehen seit v13 als Schilder am Wegende; kurz fassen oder modus 'gruppe'"
                                        % (kid, max(len(x) for x in lang)))
                    for feld, erlaubt in (('modus', STORY_KURS_MODUS), ('fahrzeug', STORY_FAHRZEUGE),
                                          ('gelaende', STORY_GELAENDE)):
                        fm = re.search(r"\b%s:\s*'([^']*)'" % feld, seg)
                        if fm and fm.group(1) not in erlaubt:
                            fehler('STORY', "Karte %s: unbekannter Wert %s '%s' bei 'kurs'" % (kid, feld, fm.group(1)))
                    wm = re.search(r'\bwesen:\s*\[([^\]]*)\]', seg)
                    if wm:
                        for w in re.findall(r"'([^']*)'", wm.group(1)):
                            if w not in STORY_WESEN:
                                fehler('STORY', "Karte %s: unbekanntes Wesen '%s' bei 'kurs'" % (kid, w))
                # v22: Regler verrät sonst beim Schieben die Lösung (sichtbare Zielsterne)
                n_offen = 0
                for rm in re.finditer(r"\bart:\s*'regler'", t):
                    anf = t.rfind('raetsel:', 0, rm.start())
                    end = t.find('tipps:', rm.end())
                    seg = t[anf if anf >= 0 else rm.start():end if end >= 0 else len(t)]
                    if not re.search(r'\bverdeckt:\s*(?:true|false)', seg):
                        n_offen += 1
                if n_offen:
                    hinweis('STORY', "Karte %s: %d× 'regler' ohne verdeckt – sichtbare Sterne verraten beim Schieben die "
                                     "Lösung; verdeckt: true setzen (Punkte in die Frage) oder bewusst verdeckt: false "
                                     "(TEIL 2.11, Engine v22)" % (kid, n_offen))
                # v13: Skala (thermo) – 'marke' ist ein Wert; zu grob gewählt, steht keine Zahl an der Skala
                for sm in re.finditer(r"skala:\s*\{\s*von:\s*(-?[\d.]+),\s*bis:\s*(-?[\d.]+),\s*schritt:\s*\[\s*(\d+)\s*,\s*(\d+)\s*\]"
                                      r"(?:,\s*marke:\s*([\d.]+))?", t):
                    von, bis, sa, sb = float(sm.group(1)), float(sm.group(2)), int(sm.group(3)), int(sm.group(4))
                    mk = float(sm.group(5) or 1)
                    n_mk = sum(1 for i in range(int(round((bis - von) * sb / sa)) + 1)
                               if abs((von + i * sa / sb) / mk - round((von + i * sa / sb) / mk)) < 1e-9)
                    if n_mk < 3:
                        hinweis('STORY', "Karte %s: Skala von %g bis %g mit marke %g – nur %d beschriftete Marke(n); "
                                         "'marke' ist ein Wert (z. B. 0.1), keine Schrittzahl" % (kid, von, bis, mk, n_mk))
                # v8: Symbolwand – 2 bis 4 Nischen, 3 bis 12 Zeichen, jede Nische gültig, Runen bekannt und verschieden
                for wm in re.finditer(r"\bart:\s*'wand'", t):
                    anf = t.rfind('raetsel:', 0, wm.start())
                    end = t.find('tipps:', wm.end())
                    seg = t[anf if anf >= 0 else wm.start():end if end >= 0 else len(t)]
                    ni = re.search(r'\bnischen:\s*\[(.*?)\]\s*,', seg, re.S)
                    n_ni = len(re.findall(r"'(?:[^'\\]|\\.)*'", ni.group(1))) if ni else 0
                    if not 2 <= n_ni <= 4:
                        fehler('STORY', "Karte %s: 'wand' mit %d Nischen – vorgesehen sind 2 bis 4" % (kid, n_ni))
                    ns = [int(x) for x in re.findall(r'\bn:\s*(\d+)', seg)]
                    if not 3 <= len(ns) <= 12:
                        fehler('STORY', "Karte %s: 'wand' mit %d Zeichen (je mit n:) – vorgesehen sind 3 bis 12" % (kid, len(ns)))
                    if any(x >= n_ni for x in ns):
                        fehler('STORY', "Karte %s: 'wand' – ein Zeichen verweist auf eine Nische, die es nicht gibt" % kid)
                    ru = re.findall(r"\brune:\s*'([^']*)'", seg)
                    for x in ru:
                        if x not in STORY_RUNEN:
                            fehler('STORY', "Karte %s: unbekannte Rune '%s' bei 'wand'" % (kid, x))
                    if len(set(ru)) < len(ru):
                        fehler('STORY', "Karte %s: 'wand' – eine Rune ist mehrfach vergeben" % kid)
                # v12: Steinweg – 2 bis 14 Teile, jede Lösung besteht genau aus allen Teilen
                for rm in re.finditer(r"\bart:\s*'reihe'", t):
                    anf = t.rfind('raetsel:', 0, rm.start())
                    end = t.find('tipps:', rm.end())
                    seg = t[anf if anf >= 0 else rm.start():end if end >= 0 else len(t)]
                    te = re.search(r'\bteile:\s*\[(.*?)\]', seg, re.S)
                    teile = re.findall(r"'((?:[^'\\]|\\.)*)'", te.group(1)) if te else []
                    if not 2 <= len(teile) <= 14:
                        fehler('STORY', "Karte %s: 'reihe' mit %d Teilen – vorgesehen sind 2 bis 14" % (kid, len(teile)))
                    so = re.search(r'\bsoll:\s*\[(.*?)\]', seg, re.S)
                    loes = re.findall(r"'((?:[^'\\]|\\.)*)'", so.group(1)) if so else []
                    if not loes:
                        fehler('STORY', "Karte %s: 'reihe' ohne soll (alle richtigen Reihenfolgen als Text)" % kid)
                    def _buchst(x):
                        x = x.upper().replace('Ä', 'AE').replace('Ö', 'OE').replace('Ü', 'UE').replace('ß', 'SS')
                        return sorted(re.sub(r'[^A-Z0-9]', '', x))
                    alle = _buchst(''.join(teile))
                    for x in loes:
                        if _buchst(x) != alle:
                            fehler('STORY', "Karte %s: 'reihe' – die Lösung „%s“ besteht nicht genau aus den Teilen" % (kid, x))
                # v23: Pfeil und Bogen / Stelle zeigen – genau eine richtige Antwort, sinnvolle Anzahl
                for am, feld, lo, hi in (('pfeil', 'ziele', 2, 6), ('zeigen', 'stellen', 2, 12)):
                    for gm in re.finditer(r"\bart:\s*'%s'" % am, t):
                        anf = t.rfind('raetsel:', 0, gm.start()); end = t.find('tipps:', gm.end())
                        seg = t[anf if anf >= 0 else gm.start():end if end >= 0 else len(t)]
                        lm = re.search(r'\b%s:\s*\[(.*?)\]\s*,' % feld, seg, re.S)
                        eintr = re.findall(r'\{[^{}]*\}', lm.group(1)) if lm else []
                        if not lo <= len(eintr) <= hi:
                            fehler('STORY', "Karte %s: '%s' mit %d Einträgen in %s – vorgesehen sind %d bis %d"
                                   % (kid, am, len(eintr), feld, lo, hi))
                        if sum(1 for e in eintr if re.search(r'\bok:\s*true', e)) != 1:
                            fehler('STORY', "Karte %s: '%s' braucht genau eine richtige Antwort (ok: true)" % (kid, am))
                        if am == 'zeigen' and not re.search(r'\bbild:', seg):
                            fehler('STORY', "Karte %s: 'zeigen' ohne bild" % kid)
                # v21: Prismen und Würfel – Modus, Stil, 3 bis 8 Seiten, Lösung muss einstellbar sein
                for pm in re.finditer(r"\bart:\s*'prisma'", t):
                    anf = t.rfind('raetsel:', 0, pm.start())
                    end = t.find('tipps:', pm.end())
                    seg = t[anf if anf >= 0 else pm.start():end if end >= 0 else len(t)]
                    def _q(x):
                        return re.findall(r"'((?:[^'\\]|\\.)*)'", x)
                    mo = re.search(r"\bmodus:\s*'([^']*)'", seg)
                    modus = mo.group(1) if mo else ('luecke' if re.search(r'\bsatz:', seg) else 'wort')
                    if modus not in ('luecke', 'wort', 'wuerfel'):
                        fehler('STORY', "Karte %s: 'prisma' mit unbekanntem modus '%s' (luecke, wort, wuerfel)" % (kid, modus))
                        continue
                    sm = re.search(r"\bstil:\s*'([^']*)'", seg)
                    if sm and sm.group(1) not in ('kristall', 'messing', 'stein', 'holz'):
                        fehler('STORY', "Karte %s: 'prisma' mit unbekanntem stil '%s' (kristall, messing, stein, holz)" % (kid, sm.group(1)))
                    pr = re.search(r'\bprismen:\s*\[(.*)\]', seg, re.S)
                    prismen = []
                    if pr:
                        for pb in re.findall(r'\{([^{}]*)\}', pr.group(1)):
                            se = re.search(r'\bseiten:\s*\[(.*?)\]', pb, re.S)
                            so = re.search(r"\bsoll:\s*'((?:[^'\\]|\\.)*)'", pb)
                            prismen.append((_q(se.group(1)) if se else [], so.group(1) if so else None))
                    wm = re.search(r"\bwort:\s*(?:'((?:[^'\\]|\\.)*)'|\[(.*?)\])", seg, re.S)
                    wort = None
                    if wm:
                        wort = list(wm.group(1)) if wm.group(1) is not None else _q(wm.group(2))
                    if not prismen and wort is not None:          # Kurzform: jedes Prisma trägt alle Buchstaben
                        menge = []
                        ex = re.search(r"\bextra:\s*'([^']*)'", seg)
                        for c in ''.join(wort).upper() + (ex.group(1).upper() if ex else ''):
                            if c.strip() and c not in menge:
                                menge.append(c)
                        if len(menge) > 8:
                            fehler('STORY', "Karte %s: 'prisma' – das Wort hat %d verschiedene Zeichen, ein Prisma hat "
                                            "höchstens 8 Seiten (kürzeres Wort oder prismen angeben)" % (kid, len(menge)))
                        continue
                    if not prismen:
                        fehler('STORY', "Karte %s: 'prisma' ohne prismen (bzw. wort)" % kid)
                        continue
                    dm = re.search(r'\bdrehen:\s*(\d+)', seg)
                    if dm and dm.group(1) not in ('1', '2'):
                        fehler('STORY', "Karte %s: 'prisma' – drehen: %s, erlaubt sind 1 und 2" % (kid, dm.group(1)))
                    zwei = bool(dm and dm.group(1) == '2')
                    if zwei and modus != 'wuerfel':
                        fehler('STORY', "Karte %s: 'prisma' – drehen: 2 gibt es nur bei modus 'wuerfel'" % kid)
                    if zwei and any(len(se) != 6 for se, so in prismen):
                        fehler('STORY', "Karte %s: 'prisma' – Würfel mit drehen: 2 brauchen genau 6 seiten "
                                        "(vorne, unten, hinten, oben, links, rechts)" % kid)
                    if re.search(r'\baufrecht:\s*true', seg) and not zwei:
                        hinweis('STORY', "Karte %s: 'prisma' – aufrecht: true wirkt nur bei Würfeln mit drehen: 2" % kid)
                    if modus in ('wort', 'wuerfel') and len(set(len(se) for se, so in prismen)) > 1:
                        fehler('STORY', "Karte %s: 'prisma' – benachbarte Prismen brauchen gleich viele Seiten (%s)"
                                        % (kid, ', '.join(str(len(se)) for se, so in prismen)))
                    for k, (se, so) in enumerate(prismen):
                        if not 2 <= len(se) <= 8:
                            fehler('STORY', "Karte %s: 'prisma' – Prisma %d hat %d Seiten, vorgesehen sind 2 (Flipkarte) bis 8" % (kid, k + 1, len(se)))
                        elif len(se) == 2 and modus == 'wuerfel':
                            fehler('STORY', "Karte %s: 'prisma' – ein Würfel braucht mindestens 3 Seiten (2 Seiten = Flipkarte, "
                                            "nur bei 'luecke' und 'wort')" % (kid,))
                        if len(set(se)) < len(se):
                            hinweis('STORY', "Karte %s: 'prisma' – Prisma %d hat doppelte Seiten" % (kid, k + 1))
                    if modus == 'luecke':
                        sz = re.search(r"\bsatz:\s*'((?:[^'\\]|\\.)*)'", seg)
                        n_l = sz.group(1).count('{}') if sz else 0
                        if n_l != len(prismen):
                            fehler('STORY', "Karte %s: 'prisma' (luecke) – %d Lücken {} im satz, aber %d Prismen" % (kid, n_l, len(prismen)))
                    if wort is None:
                        if modus == 'wuerfel':
                            fehler('STORY', "Karte %s: 'prisma' (wuerfel) braucht wort (was vorne stehen soll)" % kid)
                        for k, (se, so) in enumerate(prismen):
                            if so is None:
                                fehler('STORY', "Karte %s: 'prisma' – Prisma %d ohne soll" % (kid, k + 1))
                            elif so not in se:
                                fehler('STORY', "Karte %s: 'prisma' – soll '%s' steht auf keiner Seite von Prisma %d" % (kid, so, k + 1))
                        continue
                    if len(wort) != len(prismen):
                        fehler('STORY', "Karte %s: 'prisma' – das Wort hat %d Stellen, aber es gibt %d Prismen" % (kid, len(wort), len(prismen)))
                        continue
                    gl = (lambda a, b: a == b) if modus == 'luecke' else (lambda a, b: a.upper() == b.upper())
                    if modus == 'wuerfel':                          # jede Stelle braucht einen eigenen Würfel mit dem Zeichen
                        frei = {}
                        def _pass(stelle, besucht):
                            for k, (se, so) in enumerate(prismen):
                                if k in besucht or not any(gl(x, wort[stelle]) for x in se):
                                    continue
                                besucht.add(k)
                                if k not in frei or _pass(frei[k], besucht):
                                    frei[k] = stelle
                                    return True
                            return False
                        if not all(_pass(st, set()) for st in range(len(wort))):
                            fehler('STORY', "Karte %s: 'prisma' (wuerfel) – mit diesen Würfeln lässt sich '%s' nicht legen"
                                            % (kid, ''.join(wort)))
                        if len(prismen) < 2:
                            hinweis('STORY', "Karte %s: 'prisma' (wuerfel) mit nur einem Würfel – nichts zu ordnen" % kid)
                    else:
                        for k, (se, so) in enumerate(prismen):
                            if not any(gl(x, wort[k]) for x in se):
                                fehler('STORY', "Karte %s: 'prisma' – Prisma %d hat keine Seite '%s'" % (kid, k + 1, wort[k]))
                # v12: Lückenfelder – 2 bis 6 Zeilen, jede mit soll
                for lm in re.finditer(r"\bart:\s*'luecken'", t):
                    end = t.find('tipps:', lm.end())
                    seg = t[lm.start():end if end >= 0 else len(t)]
                    n_z = len(re.findall(r'\{\s*(?:vor:[^{}]*?)?soll:\s*\[', seg))
                    if not 2 <= n_z <= 6:
                        fehler('STORY', "Karte %s: 'luecken' mit %d Zeilen (je mit soll) – vorgesehen sind 2 bis 6" % (kid, n_z))
                # v14: Fangspiel – 2 bis 6 Sorten, mindestens eine mit ok: true, Ziel und Zeit im Rahmen
                for fm in re.finditer(r"\bart:\s*'fang'", t):
                    anf = t.rfind('raetsel:', 0, fm.start())
                    end = t.find('tipps:', fm.end())
                    seg = t[anf if anf >= 0 else fm.start():end if end >= 0 else len(t)]
                    te = re.search(r'\bteilchen:\s*\[(.*?)\]', seg, re.S)
                    sorten = re.findall(r'\{[^{}]*\}', te.group(1)) if te else []
                    if not 2 <= len(sorten) <= 6:
                        fehler('STORY', "Karte %s: 'fang' mit %d Teilchen-Sorten – vorgesehen sind 2 bis 6" % (kid, len(sorten)))
                    if not any(re.search(r'\bok:\s*true', x) for x in sorten):
                        fehler('STORY', "Karte %s: 'fang' ohne Teilchen mit ok: true" % kid)
                    formen = [re.search(r"\bform:\s*'([^']*)'", x) for x in sorten]
                    for fo in formen:
                        if fo and fo.group(1) not in ('stern', 'kreis', 'dreieck', 'quadrat', 'raute', 'sechseck', 'ypsilon'):
                            fehler('STORY', "Karte %s: 'fang' – unbekannte form '%s'" % (kid, fo.group(1)))
                    if any(formen):                                    # v18: Formen – jede Sorte braucht Form und Farbe, keine doppelt
                        paare = [(re.search(r"\bform:\s*'([^']*)'", x) or [None, ''])[1] + '/' +
                                 (re.search(r"\bfarbe:\s*'([^']*)'", x) or [None, ''])[1] for x in sorten]
                        if not all(formen):
                            fehler('STORY', "Karte %s: 'fang' – bei Formen braucht jede Teilchen-Sorte eine form" % kid)
                        elif len(set(paare)) < len(paare):
                            fehler('STORY', "Karte %s: 'fang' – zwei Sorten mit gleicher Form und Farbe (%s)" % (kid, ', '.join(paare)))
                    for x in sorten:
                        fb = re.search(r"\bfarbe:\s*'([^']*)'", x)
                        if fb and fb.group(1) not in ('violett', 'gruen', 'blau', 'rot', 'gold', 'grau', 'orange'):
                            fehler('STORY', "Karte %s: 'fang' – unbekannte farbe '%s'" % (kid, fb.group(1)))
                    zm = re.search(r'\bziel:\s*(\d+)', seg)
                    if zm and not 3 <= int(zm.group(1)) <= 30:
                        fehler('STORY', "Karte %s: 'fang' mit ziel %s – vorgesehen sind 3 bis 30" % (kid, zm.group(1)))
                    zt = re.search(r'\bzeit:\s*(\d+)', seg)
                    if zt and not 15 <= int(zt.group(1)) <= 90:
                        fehler('STORY', "Karte %s: 'fang' mit zeit %s s – vorgesehen sind 15 bis 90" % (kid, zt.group(1)))
                # v15: Suchbild – Bild, 1 bis 12 Punkte mit x und y zwischen 0 und 100
                for sm2 in re.finditer(r"\bart:\s*'suchbild'", t):
                    anf = t.rfind('raetsel:', 0, sm2.start())
                    end = t.find('tipps:', sm2.end())
                    seg = t[anf if anf >= 0 else sm2.start():end if end >= 0 else len(t)]
                    if not re.search(r'\bbild:', seg):
                        fehler('STORY', "Karte %s: 'suchbild' ohne bild" % kid)
                    pu = re.search(r'\bpunkte:\s*\[(.*?)\]', seg, re.S)
                    pk = re.findall(r'\{[^{}]*\}', pu.group(1)) if pu else []
                    if not 1 <= len(pk) <= 12:
                        fehler('STORY', "Karte %s: 'suchbild' mit %d Punkten – vorgesehen sind 1 bis 12" % (kid, len(pk)))
                    for x in pk:
                        xy = re.search(r'\bx:\s*([\d.]+)\s*,\s*y:\s*([\d.]+)', x)
                        if not xy or not (0 <= float(xy.group(1)) <= 100 and 0 <= float(xy.group(2)) <= 100):
                            fehler('STORY', "Karte %s: 'suchbild' – Punkt ohne gültige x/y-Angabe (0 bis 100): %s" % (kid, x[:40]))
                if n_soll < n_r:
                    fehler('STORY', 'Karte %s: nicht jedes Rätsel hat soll (bzw. eine Option mit ok: true)' % kid)
                if len(re.findall(r'\btipps:\s*\[', t)) < n_r:
                    fehler('STORY', 'Karte %s: nicht jedes Rätsel hat tipps' % kid)
                if len(re.findall(r'\bweg:', t)) < n_r:
                    fehler('STORY', 'Karte %s: nicht jedes Rätsel hat einen Lösungsweg (weg)' % kid)
                for e in re.findall(r"\beingabe:\s*'([^']*)'", t):
                    if e not in ('formel', 'getrennt', 'gemischt', 'linear'):
                        fehler('STORY', "Karte %s: unbekannte eingabe '%s'" % (kid, e))
                c = re.search(r"\bcode:\s*'([^']*)'", t)
                if not c or not re.sub(r'[^A-Za-z0-9ÄÖÜäöüß]', '', c.group(1)):
                    fehler('STORY', 'Karte %s ohne Codewort (code)' % kid)
                else:
                    codes.append(re.sub(r'[^A-Z0-9ÄÖÜß]', '', c.group(1).upper()))
                haupt = t.split('umwege:', 1)[0]
                if re.search(r"\bkk:\s*'K", haupt):
                    n_kk += 1
            for c in sorted(set(x for x in codes if codes.count(x) > 1)):
                fehler('STORY', 'Codewort %s mehrfach vergeben' % c)
            if meta.get('fach') == 'mathe' and karten and kern_modus == 'ja':
                soll_kk = max(2, -(-len(karten) // 3))
                if n_kk < min(soll_kk, len(karten)):
                    hinweis('KERN', 'Story: %d von %d Haupträtseln mit Kernkompetenz (kk) – vorgesehen ist '
                                    'mindestens ein Drittel, mindestens zwei (TEIL 2.11)' % (n_kk, len(karten)))
                for k in sorted(set(re.findall(r"\bkk:\s*'([^']+)'", d))):
                    if k not in kern_meta:
                        hinweis('KERN', 'Story-kk %s steht nicht im Meta-Tag kernkompetenzen' % k)
            zr = re.search(r'zeitraum:\s*\{([^}]*)\}', d)
            if zr:
                von = re.search(r"von:\s*'([^']*)'", zr.group(1))
                bis = re.search(r"bis:\s*'([^']*)'", zr.group(1))
                for w in (von, bis):
                    if w and not re.match(r'^\d{4}-\d{2}-\d{2}$', w.group(1)):
                        fehler('STORY', "Datum '%s' nicht im Format JJJJ-MM-TT" % w.group(1))
                if von and bis and von.group(1) > bis.group(1):
                    fehler('STORY', 'Zeitraum: von liegt nach bis')
                for w in re.findall(r"\bab:\s*'([^']*)'", d):
                    if not re.match(r'^\d{4}-\d{2}-\d{2}$', w):
                        fehler('STORY', "Freischalttag '%s' nicht im Format JJJJ-MM-TT" % w)
                if not re.search(r"\bvorschau:\s*'[^']+'", d):
                    fehler('STORY', 'Zeitraum ohne Freischaltcode (vorschau) – die Lehrkraft kann die Story '
                                    'nicht jederzeit testen (TEIL 2.11)')
            # v26: englische Fassung (STORY.en) – Pflicht für neue Storys außer in Sprachfächern
            sf = re.search(r'\bsprachfach:\s*(true|false)', d)
            sprachfach = (sf.group(1) == 'true') if sf else \
                meta.get('fach', '').strip().lower().startswith(SPRACHFAECHER)
            if not name.startswith('baustein_'):
                if sprachfach and story_en:
                    hinweis('STORYEN', 'Sprachfach: STORY.en wird nicht benutzt (dort schaltet nur die Bedienung um) '
                                       '– entfernen (TEIL 2.11)')
                elif not sprachfach and not story_en:
                    hinweis('STORYEN', 'Story ohne englische Fassung STORY.en – Pflicht für neue Storys '
                                       '(außer Sprachfächer), Bestand nach und nach (TEIL 2.11)')
                elif not sprachfach:
                    km = re.search(r'\bkarten\s*:\s*\[', story_en)
                    en_k = _liste_objekte(story_en[km.end() - 1:_klammer_ende(story_en, km.end() - 1)]) if km else []
                    if len(en_k) != len(karten):
                        hinweis('STORYEN', 'STORY.en hat %d Karte(n), STORY hat %d – gleiche Reihenfolge, je Karte ein '
                                           'Eintrag' % (len(en_k), len(karten)))
                    for nr, (tk, te) in enumerate(zip(karten, en_k), 1):
                        fehlt = [fn for fn, mind in (('titel', 1), ('geschichte', 3), ('frage', 3), ('geschafft', 1))
                                 if len(re.findall(r'\b%s\s*:' % fn, te)) < mind]
                        if re.search(r"\bart:\s*'(?:text|luecken)'", tk) and not re.search(r'\b(?:soll|zeilen)\s*:', te):
                            fehlt.append('soll (Text-Antwort)')
                        if fehlt:
                            hinweis('STORYEN', 'STORY.en, Karte %d: fehlt %s (Karte und beide Umwege)'
                                    % (nr, ', '.join(fehlt)))
                    def _ohne_karten(t):
                        m = re.search(r'\bkarten\s*:\s*\[', t)
                        return t if not m else t[:m.start()] + t[_klammer_ende(t, m.end() - 1):]
                    oben_de, oben_en = _ohne_karten(d), _ohne_karten(story_en)
                    for feld in ('titel', 'untertitel', 'intro', 'ende'):
                        if re.search(r'(?<![\w.])%s\s*:' % feld, oben_de) and not re.search(r'(?<![\w.])%s\s*:' % feld, oben_en):
                            hinweis('STORYEN', 'STORY.en ohne %s' % feld)
            fc = re.search(r"\bvorschau:\s*'([^']+)'", d)
            if fc and re.sub(r'[^A-Z0-9ÄÖÜß]', '', fc.group(1).upper()) in codes:
                fehler('STORY', 'Freischaltcode ist zugleich Codewort einer Karte')
            tc = re.search(r"\btestcode:\s*'([^']+)'", d)
            if tc and any(c + 'S' in codes for c in codes):
                fehler('STORY', 'Ein Codewort ist ein anderes Codewort + S – mit Testcode nicht eindeutig '
                                '(Test-Codewörter enden auf S)')
            if tc:
                tcn = re.sub(r'[^A-Z0-9ÄÖÜß]', '', tc.group(1).upper())
                if tcn in codes:
                    fehler('STORY', 'Testcode ist zugleich Codewort einer Karte')
                if fc and tcn == re.sub(r'[^A-Z0-9ÄÖÜß]', '', fc.group(1).upper()):
                    fehler('STORY', 'Testcode und Freischaltcode der Lehrkraft sind gleich')
            if re.search(r"\b(?:kktag|Kernkompetenz\s*·)", h):
                fehler('STORY', 'Kernkompetenzen werden den SuS angezeigt – nur im Meta-Tag/Datenblock (TEIL 2.11)')
    elif story:
        fehler('TYP', 'Seite nutzt die Story-Engine, trägt aber typ="%s" – richtig ist typ="Story" '
                      'und Suffix _story' % typ)

    # Formeltool (TEIL 4.7): nur aus dem Baustein, aktuelle Fassung
    if FT_MARKE in h:
        if '%s (%s' % (FT_MARKE, FT_VERSION) not in h:
            hinweis('FTALT', 'Formeltool ist nicht die aktuelle Fassung %s – Baustein ersetzen' % FT_VERSION)
    elif re.search(r'\bFT\.feld\(', js) or 'class="ft-zeile"' in h:
        fehler('FT', 'Formeltool genutzt, aber baustein_formeltool.html fehlt – unverändert in den <head> setzen')

    # Bruchrechnung Klasse 5–10 (TEIL 4.7, seit 07.12.2026): kein Freitextfeld ohne Formeltool –
    # Brüche nur in getrennte Felder oder ins Formeltool. Nur HINWEIS: Bestand wird nicht von
    # selbst umgestellt, beim Debuggen fragt Claude.
    # Bruch-Thema: Oberthema, Thema oder Pfad (Stichwörter allein zählen nicht – zu breit);
    # GeoGebra-Seiten nicht: dort wird in GeoGebra eingegeben.
    thema_txt = ' '.join([meta.get('oberthema', ''), meta.get('thema', ''), pfad]).lower()
    if (kl_zahl is not None and 5 <= kl_zahl <= 10 and re.search(r'br[uü]ch', thema_txt)
            and typ != EXAM_TYP and meta.get('oberthema') != 'GeoGebra Suite'):
        frei = 0
        ohne_kom = re.sub(r'<!--.*?-->', ' ', eigen, flags=re.S)
        html_ohne_js = re.sub(r'<script.*?</script>', ' ', ohne_kom, flags=re.S)
        js_ok = _js_ohne_kommentare(js)
        if FT_MARKE not in h:
            # auch <input …> in JS-Zeichenketten; getrennte Zähler/Nenner-Felder zählen nicht
            frei += len([m for m in re.finditer(r'<input\b[^>]*>', ohne_kom)
                         if not re.search(r'type="(?:checkbox|radio|button|submit|range|hidden|color)"'
                                          r'|aria-label="(?:Zähler|Nenner|Ganze)', m.group(0))])
            frei += len(re.findall(r'createElement\([\'"]input[\'"]\)', js_ok))
        else:
            # Engines (Rückblick KA, Story): art 'bruch'/'zahl' ohne eingabe = einfaches Textfeld
            for m in re.finditer(r"\bart:\s*'(?:bruch|zahl)'", js_ok):
                a = js_ok.rfind('{', 0, m.start())
                b = js_ok.find('}', m.end())
                if 'eingabe:' not in js_ok[a:b] and 'schloss:' not in js_ok[a:b]:
                    frei += 1
            # Schritt für Schritt: Wiederholung mit input.in statt span.ftfeld
            frei += len(re.findall(r'<input\b[^>]*class="in\b', html_ohne_js))
        if frei:
            hinweis('FTBRUCH', 'Bruchrechnung (Klasse 5–10): %d Freitextfeld(er) ohne Formeltool – '
                               'Brüche nur in getrennte Felder oder ins Formeltool (TEIL 4.7); '
                               'bei bestehenden Seiten nachfragen, ob umgestellt wird' % frei)

    if typ == 'Test' and 'TESTZEIT_MIN' not in js:
        fehler('TIMER', 'Wissenstest ohne Orientierungstimer-Konstante TESTZEIT_MIN')

    # Operatoren (TEIL 3.2a): die aufgehobene Hausregel „bestimme = kein Rechenweg“ darf
    # auf keiner Seite mehr erklärt werden – bestimmen/ermitteln verlangen das Vorgehen.
    alt_op = re.search(r'(?:[Bb]estimm|[Ee]rmittl)\w*[^.!?<]{0,80}?(?:kein(?:en)?\s+Rechenweg|ohne\s+Rechenweg)',
                       text)
    if alt_op:
        fehler('OPERATOR', '„%s" – aufgehobene Regel: bei bestimmen/ermitteln ist das Vorgehen '
                           'darzustellen, nur der Weg ist frei (TEIL 3.2a)' % alt_op.group(0).strip()[:90])

    if meta.get('klasse') in ('EF', 'Q1', 'Q2'):
        aufgaben = len(re.findall(r'class="aufgabe"', h))
        kennz = len(re.findall(r'class="(?:kennz|op-tags)"', h))
        if kennz == 0 and aufgaben:
            fehler('KENNZ', 'Oberstufe ohne Kennzeichnung (Hilfsmittel/Lösungsart)')
        elif aufgaben and kennz < aufgaben:
            hinweis('KENNZ', '%d Aufgaben-Blöcke, aber nur %d Kennzeichnungs-Zeilen – '
                             'prüfen, ob jede Aufgabenkarte eine hat' % (aufgaben, kennz))
        sfs = SFS_MARKE in h
        if sfs and 'data-anrede="sie"' not in h:
            fehler('ANREDE', 'Schritt-für-Schritt-Seite der Oberstufe ohne <body data-anrede="sie"> (TEIL 3.7)')
        if story and not re.search(r'<body\b[^>]*data-anrede="sie"', h):
            fehler('ANREDE', 'Story der Oberstufe ohne <body data-anrede="sie"> (TEIL 3.7)')
        if story:
            # Engine-Texte schalten über data-anrede um; geprüft werden Seitentext und Datenblock
            du = _du_formen(re.sub(r'<script>.*?</script>', ' ', eigen, flags=re.S), story_daten, True)
        elif exam:
            du = _du_formen('', exam_inhalt, True)
            if not re.search(r"\banrede:\s*'sie'", exam_inhalt):
                fehler('ANREDE', "EXAM der Oberstufe ohne anrede: 'sie' im EXAM-INHALT (TEIL 3.7)")
        else:
            du = _du_formen(eigen, js, not sfs)
        if du:
            zahl = {}
            for w in du:
                zahl[w] = zahl.get(w, 0) + 1
            fehler('ANREDE', 'Oberstufe wird gesiezt (TEIL 3.7) – Du-Formen gefunden: ' +
                   ', '.join('„%s" ×%d' % (w, n) for w, n in sorted(zahl.items(), key=lambda x: -x[1])))

    # Ablaufplan (TEIL 3.8): eingeklappter <details class="plan"> über der Reiterleiste
    koerper = re.sub(r'<!--.*?-->', ' ', text, flags=re.S)
    koerper = koerper[koerper.find('<body'):] if '<body' in koerper else koerper
    # Als Ablaufplan gilt eine Tabelle mit Zeit-/Dauer-Spalte oder der Wortlaut „Ablaufplan“ –
    # nicht jede Tabelle mit der CSS-Klasse ablauf (Merk-Tabellen). Ausgenommen sind Lehrerseiten
    # und Seiten ohne <meta name="typ"> (Orga-/Workshop-Skripte): dort ist der Plan Inhalt eines
    # eigenen Reiters.
    zeitplan = any(re.search(r'<th>\s*(?:Zeit|Dauer)\s*</th>', t)
                   for t in re.findall(r'<table\b.*?</table>', koerper, re.S))
    if 'lehrer' not in name.lower() and '<meta name="typ"' in text and (
            zeitplan or re.search(r'Ablaufplan|So läuft die (?:Doppel)?[Ss]tunde', koerper)):
        plan = re.search(r'<details\b[^>]*class="[^"]*\bplan\b[^"]*"[^>]*>', koerper)
        reiter = re.search(r'<(?:nav|div)\b[^>]*(?:class="[^"]*\btabs\b|role="tablist")', koerper)
        karte = re.search(r'<(?:section|div)\b[^>]*class="[^"]*\bcard\b', koerper)
        oben = min([m.start() for m in (reiter, karte) if m] or [len(koerper)])
        if not plan:
            fehler('ABLAUF', 'Ablaufplan nicht aufklappbar oben – als <details class="plan"> '
                             'über die Reiterleiste setzen (TEIL 3.8)')
        elif plan.start() > oben:
            fehler('ABLAUF', 'Ablaufplan steht unter der Reiterleiste bzw. in einer Karte – '
                             'gehört über die Reiterleiste (TEIL 3.8)')
        elif re.search(r'\sopen\b', plan.group(0)):
            hinweis('ABLAUF', 'Ablaufplan startet aufgeklappt – eingeklappt beginnen (TEIL 3.8)')

    # Zeitbudget (TEIL 2.12, 3.8): Phasen bis zur Präsentation höchstens 70 % der Stunde
    plan_m = re.search(r'<details\b[^>]*class="[^"]*\bplan\b[^"]*"[^>]*>.*?</details>', koerper, re.S)
    if plan_m and 'lehrer' not in name.lower() and '<meta name="typ"' in text:
        plan_kopf = re.match(r'<details\b[^>]*>', plan_m.group(0)).group(0)
        stunde = re.search(r'data-stunde="(\d+)"', plan_kopf)
        zeilen = []
        for attr in re.findall(r'<tr\b([^>]*)>', plan_m.group(0)):
            dm = re.search(r'data-min="(\d+(?:[.,]\d+)?)"', attr)
            if dm:
                zeilen.append((float(dm.group(1).replace(',', '.')),
                               bool(re.search(r'\bdata-rest\b', attr))))
        if not stunde or not zeilen:
            hinweis('ZEIT', 'Ablaufplan ohne Zeitbudget – data-stunde am <details class="plan"> und '
                            'data-min je Zeile (data-rest ab der Präsentation), TEIL 3.8')
        else:
            gesamt = int(stunde.group(1))
            arbeit = sum(m for m, r in zeilen if not r)
            alle = sum(m for m, r in zeilen)
            if arbeit > 0.7 * gesamt + 1e-9:
                fehler('ZEIT', 'Phasen bis zur Präsentation: %g von %d min (%d %%) – höchstens 70 %% '
                               '(%g min), TEIL 2.12' % (arbeit, gesamt, round(100.0 * arbeit / gesamt),
                                                        int(0.7 * gesamt)))
            if alle > gesamt + 1e-9:
                fehler('ZEIT', 'Ablaufplan verplant %g min, die Stunde hat %d min' % (alle, gesamt))
            if not any(r for m, r in zeilen):
                hinweis('ZEIT', 'keine Zeile mit data-rest – Präsentation, Sicherung und Puffer '
                                'gehören in den Plan (TEIL 3.8)')

    # Phasen-Uhren des Gruppen-Bausteins (v3) übernehmen die Zeiten des Ablaufplans (TEIL 3.8)
    uhren = re.findall(r'<div\b[^>]*class="gc-uhr"[^>]*>', eigen)
    if uhren and plan_m:
        plan_min = set(re.findall(r'data-min="(\d+(?:[.,]\d+)?)"', plan_m.group(0)))
        for u in uhren:
            um = re.search(r'data-min="(\d+(?:[.,]\d+)?)"', u)
            if not um:
                fehler('GCUHR', 'Phasen-Uhr ohne data-min: %s' % u[:60])
            elif plan_min and um.group(1) not in plan_min:
                hinweis('GCUHR', 'Phasen-Uhr mit %s min – im Ablaufplan gibt es keine Phase mit dieser '
                                 'Dauer (TEIL 3.8)' % um.group(1))
    if 'data-titel="ANPASSEN' in eigen:
        fehler('GCUHR', 'Phasen-Uhr noch mit Platzhalter-Titel „ANPASSEN“')

    # Drei Wege auf Lernseiten (TEIL 2.12): Umweg, Abkürzung, Profi-Material
    if typ == 'Lernseite':
        fehlt = [n for k, n in (('umweg', '🪜 Umweg'), ('abkuerzung', '⏩ Abkürzung'),
                                ('profi', '🚀 Profi-Material'))
                 if not re.search(r'class="[^"]*\b%s\b' % k, eigen)]
        if fehlt:
            hinweis('DIFF', 'Lernseite ohne ' + ', '.join(fehlt) + ' (class="umweg" / "abkuerzung" / '
                            '"profi", TEIL 2.12)')

    # EA/PA als eigene Aufträge (TEIL 2.10): außerhalb der Baustein-Texte
    if 'id="gc-box"' in h:
        rest = re.sub(r'<section\b[^>]*id="gc-box".*?</section>', ' ', eigen, flags=re.S)
        rest = re.sub(r'<p class="gc-nur-ea"><b>Allein:</b> Die Teampunkte entfallen.*?</p>', ' ', rest, flags=re.S)
        rest = re.sub(r'<!--.*?-->', ' ', rest, flags=re.S)
        for k, n in (('gc-nur-ea', 'EA'), ('gc-nur-pa', 'PA')):
            if not re.search(r'class="[^"]*\b%s\b' % k, rest):
                hinweis('SOZIAL', 'Sozialform-Wahl, aber kein eigener %s-Auftrag (.%s) auf den Karten – '
                                  'EA und PA laufen anders als GA (TEIL 2.10)' % (n, k))

    if 'href="#"' in h or "location.href='#'" in h or 'location.href="#"' in h:
        fehler('WEITER', 'toter Weiter-Button (Ziel "#")')

    # ---------------------------------------------------- 4 Antwortlogik
    if 'mcwahl' in h or 'data-ok' in h:
        if 'mische(' not in js and 'shuffle(' not in js and 'Fisher' not in js:
            fehler('MCMISCHEN', 'MC-Optionen werden nicht gemischt')
        if re.search(r"dataset\.(?:ok|c)\s*===?\s*['\"]0['\"]", js):
            fehler('DATAOK', 'data-ok invertiert und im Prüf-Code kompensiert')
        if re.search(r'(?:wahl|antwort|index)\s*===?\s*0\b', js):
            hinweis('MCINDEX', 'Auswertung könnte an einem festen Index hängen')
    if 'btn-pruefen' in h and 'btn-leeren' not in h:
        fehler('LEEREN', 'Prüfen-Button ohne Leeren-Button')
    if re.search(r'class="(?:stufen-tipps|tipp-box)"', h) and \
       not re.search(r'\.(?:stufen-tipps|tipp-inhalt)\s*\{[^}]*display:\s*none', css):
        hinweis('TIPPZU', 'Tipp-Block ist womöglich schon vor dem Prüfen offen')

    # ---------------------------------------------------- 7 Grafiken
    for m in re.finditer(r'<svg[^>]*role="img"[^>]*>(.*?)</svg>', h, re.S):
        inhalt = m.group(1)
        label = re.search(r'aria-label="([^"]*)"', m.group(0))
        label = label.group(1) if label else '(ohne Beschriftung)'
        if not inhalt.strip():
            hinweis('SVGLEER', 'SVG wird erst per JavaScript gefüllt (%s) – Achsen, '
                                'Einheiten und Pfeile nur im Browser prüfbar' % label[:45])
            continue
        # Als Koordinatensystem gilt nur, was Achsennamen x und y beschriftet hat.
        beschriftungen = re.findall(r'<text[^>]*>([^<]*)</text>', inhalt)
        istkoord = 'x' in beschriftungen and 'y' in beschriftungen
        if istkoord:
            if '<polygon' not in inhalt:
                fehler('KOORD', 'Koordinatensystem ohne Pfeilspitzen: %s' % label[:45])
            # Skalenzahlen aus einer JS-Schablone (${fmt(x)}) zählen ebenfalls
            zahlen = [t for t in beschriftungen if re.match(r'^[−-]?\d', t) or '${' in t]
            if len(zahlen) < 2:
                fehler('KOORD', 'Koordinatensystem ohne beschriftete Einheiten: %s' % label[:45])
    for m in re.finditer(r'<svg(?![^>]*(?:role=|aria-hidden=))', h):   # aria-hidden: nur Schmuck (v26)
        hinweis('SVGLABEL', 'SVG ohne role="img"/aria-label')
        break

    # ---------------------------------------------------- 8 Layout & Abschluss
    # Zustand (TEIL 6): nur sessionStorage, jeder Zugriff in try/catch.
    # Kommentare zählen nicht („kein localStorage" im Kopfkommentar ist kein Verstoß, 01.12.2026)
    # Nur Skriptcode zählt (ein Datenschutztext darf das Wort nennen, 07.12.2026)
    ohne_komm = re.sub(r'<!--.*?-->', ' ', _skript_bloecke(DS_BLOCK.sub(' ', h)), flags=re.S)
    ohne_komm = re.sub(r'/\*.*?\*/', ' ', ohne_komm, flags=re.S)
    ohne_komm = re.sub(r'(?<![:\'"\\])//[^\n]*', ' ', ohne_komm)
    if 'localStorage' in ohne_komm:
        fehler('STORAGE', 'localStorage im Seitencode – erlaubt ist nur sessionStorage; die '
                          'Sicherung über 7 Tage macht allein baustein_dauerspeicher.html (TEIL 6.2)')
    if re.search(r'document\.cookie', js):
        fehler('STORAGE', 'Cookies verwendet – erlaubt ist nur sessionStorage (TEIL 6)')
    for m in re.finditer(r'sessionStorage\s*\.\s*(?:getItem|setItem|removeItem|clear)\s*\(', js):
        davor = js[max(0, m.start() - 200):m.start()]
        if 'try' not in davor:
            fehler('SPEICHERTRY', 'sessionStorage-Zugriff ohne try/catch – bei blockiertem '
                                  'Speicher bricht das Skript ab (TEIL 6)')
            break
    interaktiv = ('btn-pruefen' in eigen or 'mcwahl' in eigen or 'data-ok' in eigen
                  or re.search(r'<input|<textarea', eigen))
    # Neulade-Schutz (TEIL 6.1): Stufe 2 = eigener Status-Speicher (Pflicht für neue Seiten),
    # Stufe 1 = baustein_neuladeschutz.html (nur Nachrüstung für Bestandsseiten).
    n1 = NS1_BLOCK.findall(h)
    if interaktiv and 'sessionStorage' not in js:
        hinweis('NEULADEN', 'interaktive Seite ohne sessionStorage – der Stand geht beim '
                            'Neuladen verloren. Neue/überarbeitete Seite: Status-Objekt (Stufe 2); '
                            'Bestandsseite: baustein_neuladeschutz.html (Stufe 1) einsetzen (TEIL 6.1)')
    if NS1_MARKE in h:
        if len(n1) != 1 or h.count(NS1_MARKE) != 1:
            fehler('NEULADEN', 'Neulade-Schutz Stufe 1 unvollständig oder mehrfach – Baustein '
                               'baustein_neuladeschutz.html einmal unverändert einsetzen (TEIL 6.1)')
        elif 'Neulade-Schutz Stufe 1  (%s' % NS1_VERSION not in n1[0] or 'var SCHLUESSEL' not in n1[0]:
            fehler('NEULADEN', 'Neulade-Schutz Stufe 1 verändert oder alte Fassung – Baustein '
                               'neu einsetzen (TEIL 6.1)')
        elif not re.search(r'sessionStorage\s*\.\s*setItem', _skript_bloecke(NS1_BLOCK.sub(' ', eigen))):
            hinweis('NEULADEN1', 'nur Neulade-Schutz Stufe 1 (Prüfergebnisse kommen nach dem Neuladen '
                                 'nicht zurück) – beim Überarbeiten auf Stufe 2 umstellen (TEIL 6.1)')
    # Dauer-Speicher (TEIL 6.2): jede Seite mit sessionStorage, direkt nach <meta charset>, nie EXAM
    ds = DS_BLOCK.findall(h)
    if exam or typ == EXAM_TYP or '/intern/EXAM/' in os.path.abspath(pfad).replace('\\', '/'):
        if DS_MARKE in h:
            fehler('DAUER', 'Dauer-Speicher auf einer EXAM-Seite – dort nie einsetzen (TEIL 6.2)')
    elif 'sessionStorage' in js or DS_MARKE in h:
        if not ds:
            fehler('DAUER', 'Seite speichert im sessionStorage, aber baustein_dauerspeicher.html fehlt – '
                            'nach dem iPad-Neustart von Safari wäre der Stand weg (TEIL 6.2, '
                            'nachruesten_dauerspeicher.py)')
        elif len(ds) != 1 or h.count(DS_MARKE) != 1:
            fehler('DAUER', 'Dauer-Speicher mehrfach oder unvollständig – Baustein einmal unverändert '
                            'einsetzen (TEIL 6.2)')
        elif ('Dauer-Speicher  (%s' % DS_VERSION not in ds[0] or "'aszym7|'" not in ds[0]
              or 'DAUER = 7 * 24 * 3600 * 1000' not in ds[0]):
            fehler('DAUER', 'Dauer-Speicher verändert oder alte Fassung – Baustein neu einsetzen (TEIL 6.2)')
        else:
            vorher = re.sub(r'<!--.*?-->', ' ', h[:h.find(DS_MARKE)], flags=re.S)
            if '<head' not in vorher.lower() or re.search(r'<script\b', vorher, re.I):
                fehler('DAUER', 'Dauer-Speicher steht nicht am Anfang des <head> – direkt nach '
                                '<meta charset> setzen, vor jedes andere Skript (TEIL 6.2)')
    if meta.get('rahmen') == 'ohne':
        pass   # Seite für fremde Websites (z. B. Schulhomepage): ohne Dino und Navigation (TEIL 3.6)
    elif 'dino-ikon' not in h:
        if re.search(r'''(?:id|class)="[^"]*\b(?:t?rex|dino)\b[^"]*"[^>]*>\s*(?:\U0001F996|&#129430;)''', h):
            hinweis('TREX', 'altes 🦖-Emoji statt Dino-Baustein – nachruesten_dino.py '
                            'laufen lassen (8.3)')
        else:
            fehler('TREX', 'Dino fehlt – baustein_dino.html einsetzen (8.3)')
    elif 'Made by ASzym' not in h:
        fehler('TREX', 'T-Rex ohne Hinweis „Made by ASzym"')
    if '<style>-Block im <head>' in h:
        fehler('TREX', 'Dino-CSS samt Kommentarzeile aus baustein_dino.html übernommen – die Regel '
                       '.trex{position:fixed…} wird ungültig, der Dino rutscht ans Seitenende (8.3)')
    if 'backface-visibility' in css and 'min-height' not in css:
        fehler('FLIP', 'Flip-Card ohne min-height')
    # iPad: disabled-Textfelder werden nach dem Wieder-Einblenden blass gezeichnet (18.11.2026)
    if (re.search(r'\.disabled\s*=[^=]', js) and re.search(r'<input|createElement\([\'"]input', h)
            and 'BAUSTEIN: iPad-Feldsperre' not in h and 'readOnly' not in js):
        hinweis('IPADSPERRE', 'Eingabefelder werden per disabled gesperrt – am iPad verblassen die '
                              'Zahlen nach einem Kartenwechsel; readOnly + .zu verwenden oder '
                              'baustein_ipad_feldsperre.html einsetzen')

    # EXAM-Seiten (anweisung_exam.md): Engine unverändert, keine Leiste, kein Lösungsblock
    if exam or typ == EXAM_TYP:
        if not exam:
            fehler('EXAM', 'typ="Exam" ohne EXAM-Engine – Seite aus _wartung/exam/baustein_exam.html bauen')
        else:
            if typ != EXAM_TYP:
                fehler('TYP', 'Seite nutzt die EXAM-Engine, trägt aber typ="%s" – richtig ist typ="Exam" '
                              'und Suffix _exam' % typ)
            if 'EXAM-Seite  (%s' % EXAM_VERSION not in h:
                hinweis('EXAM', 'EXAM-Engine ist nicht die aktuelle Fassung %s' % EXAM_VERSION)
            if 'noindex' not in h:
                fehler('EXAM', 'EXAM-Seite ohne <meta name="robots" content="noindex, nofollow">')
            if not exam_inhalt:
                fehler('EXAM', 'Block „var EXAM = {…};" fehlt oder ist verändert')
            ids = re.findall(r"\bid:\s*'([^']+)'\s*,\s*typ:", exam_inhalt)
            for x in sorted(set(i for i in ids if ids.count(i) > 1)):
                fehler('EXAM', 'Teil-Kennung id="%s" mehrfach vergeben' % x)
            if re.search(r'\b(?:loesung|lösung|richtig|korrekt)\w*\s*:', exam_inhalt, re.I):
                fehler('EXAM', 'Lösungsangaben im EXAM-INHALT – Lösungen gehören nur in den Erwartungshorizont')
            if NAV_BLOCK.search(h):
                fehler('EXAM', 'Navigationsleiste auf einer EXAM-Seite – jeder Link nach draußen sperrt den Test')
            n_aufg = len(re.findall(r"\bkurz:\s*'", exam_inhalt))
            n_pkt = len(re.findall(r"\bpunkte:\s*\d", exam_inhalt))
            if n_pkt < n_aufg:
                hinweis('EXAM', 'Nicht jede Aufgabe hat punkte: (Höchstpunkte, wie im Schlüssel)')
            teile_pfad = os.path.normpath(pfad).replace(os.sep, '/').split('/')
            if 'EXAM' in teile_pfad and 'intern' in teile_pfad:
                kl = meta.get('klasse', '')
                kl_ordner = 'klasseQ1_Q2' if kl in ('Q1', 'Q2') else 'klasse' + kl
                soll = '/'.join(['intern', 'EXAM', meta.get('fach', ''), kl_ordner])
                ist = '/'.join(teile_pfad[teile_pfad.index('intern'):-1])
                if ist != soll and not ist.startswith('intern/EXAM/probe'):
                    hinweis('EXAM', 'Ablage: EXAM-Seite gehört nach %s/ (liegt in %s/)' % (soll, ist))
            if 'localStorage' in exam_inhalt:
                fehler('STORAGE', 'localStorage im EXAM-INHALT')

    # Navigationsleiste (TEIL 3.6) – nicht auf Ordner-Übersichten/Weiterleitungen (hubignore)
    if meta.get('rahmen') == 'ohne':
        if 'class="dino-home"' in h or '<nav class="dino-nav"' in h or 'id="trex"' in h:
            fehler('NAV', 'rahmen="ohne", aber 🏠-Knopf, Leiste oder Dino stehen noch in der Seite '
                          '(QR-Knopf und Feedback-Mailknopf dürfen bleiben, TEIL 3.6)')
        if 'id="dino-fb"' in h and 'id="dino-nav-fb"' not in h:
            fehler('NAV', 'rahmen="ohne": Feedback-Fenster ohne Knopf (id="dino-nav-fb") – Knopf ergänzen oder Fenster entfernen (TEIL 3.6)')
    elif 'name="hubignore"' not in h and not exam:
        nav = NAV_BLOCK.search(h)
        if not nav:
            fehler('NAV', 'Navigationsleiste fehlt – baustein_navigation.html unverändert vor '
                          'dem T-Rex bzw. vor </body> einfügen (TEIL 3.6)')
        else:
            n = nav.group(0)
            if ('class="dino-nav"' not in n or 'class="dino-home"' not in n
                    or NAV_START not in n or 'dino-nav-fb' not in n):
                fehler('NAV', 'Navigationsleiste unvollständig oder verändert – Baustein neu '
                              'einsetzen (TEIL 3.6)')
            elif 'Navigationsleiste  (v7' in n and ('id="dino-qr"' not in n or 'function dinoQr' not in n):
                fehler('NAV', 'Navigationsleiste v7 ohne QR-Knopf – Baustein neu einsetzen (TEIL 3.6)')
            elif 'Navigationsleiste  (%s' % NAV_VERSION not in n:
                hinweis('NAVALT', 'Navigationsleiste ist nicht die aktuelle Fassung %s – '
                                  'Baustein ersetzen' % NAV_VERSION)
            if len(NAV_BLOCK.findall(h)) > 1:
                fehler('NAV', 'Navigationsleiste steht mehrfach in der Seite')
            if re.search(r'<main\b', h) and h.find('</main>') > nav.start():
                fehler('NAV', 'Navigationsleiste steht innerhalb von <main> – gehört ans '
                              'Seitenende vor den T-Rex')

    return f


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    kurz = '--kurz' in sys.argv
    ziele = []
    for a in (args or ['.']):
        if os.path.isdir(a):
            ziele += sorted(glob.glob(os.path.join(a, '*.html')))
        else:
            ziele.append(a)

    gesamt_f = gesamt_h = 0
    zaehler = {}
    sauber = []
    for pfad in ziele:
        funde = pruefe(pfad)
        fs = [x for x in funde if x[0] == 'FEHLER']
        hs = [x for x in funde if x[0] == 'HINWEIS']
        gesamt_f += len(fs)
        gesamt_h += len(hs)
        for stufe, k, _ in funde:
            zaehler[k] = zaehler.get(k, 0) + 1
        if not funde:
            sauber.append(os.path.basename(pfad))
            continue
        if kurz and not fs:
            continue
        print('\n%s' % os.path.basename(pfad))
        for stufe, k, m in funde:
            print('   %-8s [%s] %s' % ('FEHLER' if stufe == 'FEHLER' else 'Hinweis', k, m))

    print('\n' + '=' * 70)
    print('%d Dateien geprüft · %d Fehler · %d Hinweise · %d ohne Befund'
          % (len(ziele), gesamt_f, gesamt_h, len(sauber)))
    if zaehler:
        print('\nnach Regel:')
        for k, n in sorted(zaehler.items(), key=lambda x: -x[1]):
            print('   %-14s %d' % (k, n))
    return 1 if gesamt_f else 0


if __name__ == '__main__':
    sys.exit(main())
