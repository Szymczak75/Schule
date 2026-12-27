#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_hub.py – Generiert dino_hub.html aus dem Ordner Schule/.

Scannt alle *.html unter Schule/, liest die Metatags direkt aus den Seiten,
und baut die Übersichtsseite (Kacheln, Klassen, Suche, Tooltips) neu auf.

Aufruf:
    python build_hub.py                # nutzt ./Schule und schreibt ./Schule/dino_hub.html
    python build_hub.py --root PFAD --out DATEI

Konventionen (Pfad 3 – Politur lebt in den Metatags):
- Einsortierung (Fach/Klasse/Thema/Kachel) kommt aus dem PFAD.
- Icon kommt aus <meta name="typ">, sonst neutral 📄.
- Link-Titel kommt aus <title> der Seite (Fallback: Dateiname).
- Tooltip-Text: <meta name="description">, Fallback <title>.
- Zweisprachig (seit 11.12.2026, Lernseiten-Anweisung TEIL 3.9): alle erzeugten Seiten tragen den
  Sprach-Baustein (_wartung/allgemein/baustein_sprache.html) und zeigen Texte als data-sp-Paare;
  englische Titel/Beschreibungen aus <meta name="titel-en"> / "description-en" / "kachel-en".
  Seiten ohne titel-en bekommen auf Englisch das Kürzel „DE“.
- Suche: title + description + keywords. ?suche=… öffnet die Suche mit Begriff.
- Storys (typ="Story"): Kernkompetenzen aus <meta name="kernkompetenzen"> mit Namen aus
  _wartung/allgemein/kernkompetenzen.md – im Kachel-Mouseover, in der Suche (sichtbar und
  suchbar) und als title in den Ordner-Übersichten (TEIL 2.11).
- storys.html und adventskalender.html: Übersichten aller Storys bzw. Adventskalender mit
  <meta name="voraussetzungen"> (zugeklappt) (Adventskalender nach <meta name="jahr">,
  neuestes Jahr oben, darin Klasse 5 → 10), siehe build_spiele_uebersichten().
  <meta name="uebersicht" content="nein"> blendet eine Story dort aus (z. B. MCG-Funken).
- lernwelten.html: Übersicht aller Lernwelten (Basislager, typ="Lernwelt" ohne hubignore) nach
  Klasse → Fach: Umfang (<meta name="umfang">), Kernkompetenzen, zugeklappt „🗺️ Das wird erarbeitet“
  (Gegenden und Stufen aus dem Datenblock WELT und den Stufen-Titeln der Gegend-Seiten) und
  „🧩 Das wird gebraucht“ (<meta name="voraussetzungen">), siehe build_lernwelten_uebersicht().
- 404.html: wird mit erzeugt (Vorschläge bei falscher Adresse), siehe build_404().
- Kachel = letzter Ordner. Kachelname aus Ordnername (übersteuerbar per
  <meta name="kachel">). Emoji aus Lookup, Fallback 📂.
- Ordner aus ORDNER_UNTEN (klassenarbeiten, spiele, arbeiten, kernkompetenzen) stehen im Schuljahr immer ganz unten.
- Reihenfolge: Blöcke und Kacheln werden immer sortiert – jahrgangsartige
  Namen (7_Klasse, 10 Klasse, EF, Q1, Q2) numerisch/schulisch, alles
  andere alphabetisch. Siehe block_sortkey().
- Aufgeklappte Kachel: volle Zeilenbreite, Spalten Lernseite | Übung |
  Wissenstest (| Sonstiges). Zusammengehörige Seiten stehen in EINER Zeile.
  Zusammengehörig = gleicher <meta name="gruppe">, sonst gleicher
  Dateinamen-Stamm (ohne _ls/_ue/_sfs/_test/_bonus/_lehrer). Siehe
  gruppen_schluessel().
"""

import os, re, sys, json, argparse, html
from datetime import date
from collections import defaultdict, OrderedDict

# ──────────────────────────────────────────────────────────────────────────────
#  Konfiguration
# ──────────────────────────────────────────────────────────────────────────────

ALT_ORDNER = {"uebungen", "lernseiten", "tests"}
FACH_MAIN  = {"mathe", "bio", "kompass"}

# typ (Metatag) → (Icon, Badge-Klasse, Badge-Emoji)
TYP_ICON = {
    "Lernseite": ("📖", "ls",    "📖"),
    "Übung":     ("✏️", "ue",    "✏️"),
    "Schritt für Schritt": ("🪜", "sfs", "🪜"),
    "Test":      ("🔍", "test",  "🔍"),
    "Rückblick KA":    ("📋", "rbka", "📋"),
    "Story":           ("🗝️", "story", "🗝️"),
    "Lernwelt":        ("⛺", "lw", "⛺"),
    "Schreibwerkstatt": ("✍️", "sw", "✍️"),
    "KA-Vorbereitung": ("🎯", "kavb", "🎯"),
    "Rückblick":       ("🔁", "rb",   "🔁"),
    "Bonus":     ("⭐", "bonus", "⭐"),
    "Lehrer":    ("👨‍🏫", "lehrer", "👨‍🏫"),
}
ICON_NEUTRAL = "📄"

# Spalten der aufgeklappten Kachel: (Schlüssel, Überschrift, CSS-Klasse)
KACHEL_SPALTEN = [
    ("ls",   "📖 Lernseite",   "lernen"),
    ("ue",   "✏️ Übung",       "uebung"),
    ("test", "🔍 Wissenstest", "test"),
]
SPALTE_EN = {"ls": "📖 Learning page", "ue": "✏️ Practice", "test": "🔍 Quiz", "sonst": "📎 Other"}
# Vierte Spalte nur, wenn die Kachel Bonus-/Lehrer-/typlose Seiten enthält
SPALTE_SONST = ("sonst", "📎 Sonstiges", "sonstig")
# Schritt-für-Schritt-Seiten (_sfs) sind Übungsaufgaben → Spalte Übung, aber mit eigenem Icon
TYP_SPALTE = {"Lernseite": "ls", "Übung": "ue", "Schritt für Schritt": "ue", "Story": "ue", "Lernwelt": "ue", "Schreibwerkstatt": "ue", "Test": "test"}
TYP_MIT_ICON = {"Schritt für Schritt", "Story", "Lernwelt", "Schreibwerkstatt"}   # in ihrer Spalte trotzdem mit Icon kennzeichnen

# Emoji-Lookup für Themen (oberthema / Ordnername, lower, ohne Umlaute-Sonderfälle)
# Hinweis: Der Lookup greift auch, wenn der Ordnername zusätzliche Wörter
# enthält (z. B. "Geogebra alle JgSt" → Treffer über das Wort "geogebra").
THEMA_EMOJI = {
    "rechnen": "🔢", "geometrie": "📐", "brueche": "➗", "brueche_rechnen": "➗",
    "muster": "🔵", "muster_figuren": "🔵", "rationale_zahlen": "🔢",
    "lernwelt": "⛺",
    "zuordnungen": "📈", "prozent": "💯", "prozent_zinsen": "💯",
    "terme_gleichungen": "🔤", "konstruieren": "📐", "wahrscheinlichkeit": "🎲",
    "lineare_funktionen": "📈", "terme_mehrere_variablen": "🔤",
    "flaechen": "⬛", "flaecheninhalt": "⬛", "lgs": "⚖️", "lineare_gls": "⚖️",
    "kreise_dreiecke": "⭕", "quadratische_gleichungen": "🧮",
    "analysis": "📈", "funktionen": "🔄", "potenzfunktionen": "📈",
    "transformationen": "🔀", "ganzrationale_funktionen": "📉",
    "geogebra": "🧮", "lineare_algebra": "📐", "vektorrechnung": "📐",
    "herz": "❤️", "herz_kreislauf": "❤️", "sexualerziehung": "🌱",
    "blutzucker": "🍬", "blutzucker_hormone": "🍬", "hormone": "🍬",
    "immunsystem": "🦠", "fortpflanzung": "👶",
    "koerper": "📦", "grundlagen": "📐", "sachaufgaben": "📝",
    "klassenarbeiten": "📝",
    "teilbarkeit_primzahlen": "🔍", "rechengesetze": "⚙️",
    "differentialrechnung": "📉", "cybergrooming": "🛡️",
    "taschenrechner": "🧮", "gtr": "🧮", "cas": "🧮", "geogebra_tool": "🧮",
}
# Kachel-Emoji-Fallback (letzter Ordner) – nutzt dieselbe Tabelle, sonst 📂
KACHEL_EMOJI_FALLBACK = "📂"

FACH_LABEL = {"mathe": "📐 Mathematik", "bio": "🧬 Biologie",
              "kompass": "🧭 Kompass", "sonst": "📁 Sonstiges"}
FACH_LABEL_EN = {"mathe": "📐 Mathematics", "bio": "🧬 Biology",
                 "kompass": "🧭 Kompass", "sonst": "📁 Other"}

# ── Zweisprachig (Lernseiten-Anweisung TEIL 3.9) ─────────────────────────────
# Die Startseite trägt den Sprach-Baustein (Kopie in _wartung/allgemein/) und zeigt jeden Text als
# data-sp-Paar. Seitentitel auf Englisch kommen aus <meta name="titel-en">; Seiten ohne englische
# Fassung bekommen auf Englisch das Kürzel „DE“ (Klasse nur-de).
TYP_EN = {"Lernseite": "Learning page", "Übung": "Practice", "Schritt für Schritt": "Step by step",
          "Test": "Quiz", "Rückblick KA": "Test review", "Story": "Story", "Lernwelt": "Learning world",
          "Schreibwerkstatt": "Writing workshop", "KA-Vorbereitung": "Test preparation", "Rückblick": "Review", "Bonus": "Bonus",
          "Lehrer": "Teacher", "Datei": "File"}

# Häufige Ordnernamen auf Englisch (Themen/Kacheln ohne <meta name="kachel-en">); sonst bleibt der deutsche Name.
ORDNER_EN = {"spiele": "Games", "grundlagen": "Basics", "lernwelt": "Learning world", "tests": "Quizzes",
             "lernseiten": "Learning pages", "uebungen": "Practice", "uebergreifend": "Cross-topic",
             "rechnen": "Arithmetic", "geometrie": "Geometry", "vermischtes": "Mixed",
             "kernkompetenzen": "Core skills", "arbeiten": "Tests", "klassenarbeiten": "Class tests", "wahrscheinlichkeit": "Probability",
             "genetik": "Genetics", "zellbiologie": "Cell biology", "neurobiologie": "Neurobiology"}

def ordner_html(name):
    """Anzeigename eines Ordners, auf Englisch aus ORDNER_EN, falls vorhanden."""
    en = ORDNER_EN.get(_norm_key(name))
    return zw(prettify(name), en)

def zw(de, en):
    """Text als Paar <span data-sp="de">…</span><span data-sp="en">…</span> (escaped)."""
    if not en or en == de:
        return esc(de)
    return f'<span data-sp="de">{esc(de)}</span><span data-sp="en">{esc(en)}</span>'

def lade_sprach_baustein(root):
    """baustein_sprache.html aus _wartung/allgemein/ (eine Quelle, kein Nachbau)."""
    pfad = os.path.join(root, "_wartung", "allgemein", "baustein_sprache.html")
    with open(pfad, encoding="utf-8") as f:
        t = f.read()
    a = t.rfind("<!--", 0, t.index("BAUSTEIN: Sprache"))
    e = t.index("-->", t.index("ENDE BAUSTEIN Sprache")) + 3
    return t[a:e]

SPRACH_BAUSTEIN = ""   # wird in build() aus _wartung/allgemein/ geladen

def mit_sprache(seite):
    """Sprach-Baustein direkt nach <meta charset>, Sprach-CSS vor das erste </style>."""
    if not SPRACH_BAUSTEIN or "BAUSTEIN: Sprache" in seite:
        return seite
    seite = seite.replace('<meta charset="UTF-8">', '<meta charset="UTF-8">\n' + SPRACH_BAUSTEIN, 1)
    return seite.replace('</style>', SPRACH_CSS + '</style>', 1)

def sprach_knopf():
    """Umschalter 🇩🇪/🇬🇧 für die Übersichtsseiten (gleiche Flagge wie die Navigationsleiste v8)."""
    return ('<button type="button" class="sprach-knopf" id="sprachKnopf" '
            'onclick="SPRACHE.setze(SPRACHE.en ? \'de\' : \'en\')">'
            '<svg viewBox="0 0 60 40" aria-hidden="true" focusable="false"><defs>'
            '<clipPath id="sk-rund"><rect width="60" height="40" rx="7"/></clipPath>'
            '<clipPath id="sk-uk"><polygon points="60,0 60,40 0,40"/></clipPath></defs>'
            '<g clip-path="url(#sk-rund)"><rect width="60" height="13.4" fill="#000"/><rect y="13.3" width="60" height="13.4" fill="#dd0000"/>'
            '<rect y="26.6" width="60" height="13.4" fill="#ffce00"/><g clip-path="url(#sk-uk)"><rect width="60" height="40" fill="#012169"/>'
            '<path d="M0,0 L60,40 M60,0 L0,40" stroke="#fff" stroke-width="8"/><path d="M0,0 L60,40 M60,0 L0,40" stroke="#c8102e" stroke-width="3"/>'
            '<path d="M30,0 V40 M0,20 H60" stroke="#fff" stroke-width="12"/><path d="M30,0 V40 M0,20 H60" stroke="#c8102e" stroke-width="7"/></g>'
            '<path d="M60,0 L0,40" stroke="#fff" stroke-width="2.5"/></g>'
            '<rect x=".8" y=".8" width="58.4" height="38.4" rx="6.4" fill="none" stroke="rgba(0,0,0,.35)" stroke-width="1.6"/></svg>'
            '<span data-sp="de" lang="en">English</span><span data-sp="en" lang="de">Deutsch</span></button>')

SPRACH_CSS = """
.sprach-knopf{display:inline-flex;align-items:center;gap:.35rem;height:34px;padding:0 .6rem 0 .45rem;margin:0;
  border-radius:17px;border:2px solid currentColor;background:rgba(255,255,255,.95);color:#22303f;cursor:pointer;
  font:700 .85rem system-ui,-apple-system,'Segoe UI',Roboto,sans-serif;-webkit-tap-highlight-color:transparent;}
.sprach-knopf svg{width:27px;height:18px;display:block;}
.sprach-knopf:active{transform:scale(.95);}
html[lang^="en"] a.nur-de::after,html[lang^="en"] .sri-title.nur-de::after{content:"DE";display:inline-block;margin-left:.35em;padding:0 .3em;border-radius:4px;
  font-size:.68em;font-weight:700;line-height:1.5;vertical-align:.1em;background:#e8e2d6;color:#6b5f4b;}
"""
FACH_ICON  = {"mathe": "📐", "bio": "🧬", "kompass": "🧭", "sonst": "📁"}

# ──────────────────────────────────────────────────────────────────────────────
#  Metatags aus einer HTML-Datei lesen
# ──────────────────────────────────────────────────────────────────────────────

def read_meta(fp):
    # Bis </head> lesen: bei Storys stehen die Meta-Tags hinter dem langen Baustein-Kommentar
    # (über 12 KB) – die frühere Grenze von 8 KB ließ Typ, Beschreibung und Klasse weg.
    try:
        with open(fp, encoding="utf-8") as f:
            h = f.read(262144)
    except Exception:
        try:
            with open(fp, encoding="cp1252") as f:
                h = f.read(262144)
        except Exception:
            h = ""
    ende = h.lower().find("</head>")
    if ende >= 0:
        h = h[:ende]
    def m(name):
        for pat in (
            r'<meta\s+name\s*=\s*["\']' + re.escape(name) + r'["\'][^>]*?content\s*=\s*["\']([^"\']*)["\']',
            r'<meta\s+content\s*=\s*["\']([^"\']*)["\'][^>]*?name\s*=\s*["\']' + re.escape(name) + r'["\']',
        ):
            # Baustein-Kommentare im <head> nennen die Tags mit content="…" als Beispiel – überspringen
            for mm in re.finditer(pat, h, re.I):
                wert = html.unescape(mm.group(1).strip())
                if wert != "…":
                    return wert
        return ""
    tm = re.search(r"<title[^>]*>(.*?)</title>", h, re.I | re.S)
    title = html.unescape(re.sub(r"\s+", " ", tm.group(1)).strip()) if tm else ""
    return {
        "title": title,
        "description": m("description"),
        "keywords": m("keywords"),
        "typ": m("typ"),
        "klasse": m("klasse"),
        "fach": m("fach"),
        "oberthema": m("oberthema"),
        "thema": m("thema"),
        "kachel": m("kachel"),
        "gruppe": m("gruppe"),
        "anzeigename": m("anzeigename"),
        "kernkompetenzen": m("kernkompetenzen"),
        "voraussetzungen": m("voraussetzungen"),
        "umfang": m("umfang"),
        "jahr": m("jahr"),
        "uebersicht": m("uebersicht"),
        "titel_en": m("titel-en"),            # zweisprachige Seiten (Lernseiten-Anweisung TEIL 3.9)
        "kachel_en": m("kachel-en"),
        "description_en": m("description-en"),
    }

# ──────────────────────────────────────────────────────────────────────────────
#  Pfad-Analyse
# ──────────────────────────────────────────────────────────────────────────────

# Zentrale Klassen-Erkennung. Erlaubte Ordnernamen:
#   klasse05 … klasse10   → "5" … "10"
#   klasseEF              → "EF"
#   klasseQ1, klasseQ2    → "Q1", "Q2"
#   klasseQ1_Q2           → "Q1_Q2"   (Anzeige: "Q1/Q2")
KLASSE_RE = re.compile(r"klasse(\d{2}|EF|Q1_Q2|Q1|Q2)$")

def klasse_key(seg):
    """Gibt den normalisierten Klassen-Schlüssel zurück oder None."""
    m = KLASSE_RE.match(seg)
    if not m:
        return None
    g = m.group(1)
    if g.isdigit():
        return str(int(g))
    return g  # EF, Q1, Q2, Q1_Q2

def klasse_label(key):
    """Anzeigename für einen Klassen-Schlüssel."""
    if key in ("EF", "Q1", "Q2"):
        return key
    if key == "Q1_Q2":
        return "Q1/Q2"
    return f"Klasse {key}"

def klasse_label_en(key):
    if key in ("EF", "Q1", "Q2", "Q1_Q2"):
        return klasse_label(key)
    return f"Grade {key}"

def klasse_html(key):
    return zw(klasse_label(key), klasse_label_en(key))

def klasse_sortkey(key):
    """Sortierung: Zahlenklassen zuerst, dann EF, Q1, Q2, Q1_Q2."""
    order = {"EF": 99, "Q1": 101, "Q2": 102, "Q1_Q2": 103}
    if key in order:
        return order[key]
    try:
        return int(key)
    except (ValueError, TypeError):
        return 200

# ──────────────────────────────────────────────────────────────────────────────
#  Sortierung von Block- und Kachelnamen (wörtliche Ordnernamen)
# ──────────────────────────────────────────────────────────────────────────────

# Oberstufen-Kürzel in wörtlichen Ordnernamen (nach klassen_sortkey-Logik)
JGST_ORDER = {"ef": 99, "q1": 101, "q2": 102, "q1_q2": 103, "q12": 103}

def _norm_key(s):
    """Klein, ohne Umlaute, alles Nicht-Alphanumerische zu '_'."""
    s = (s or "").lower()
    for a, b in (("ä", "ae"), ("ö", "oe"), ("ü", "ue"), ("ß", "ss")):
        s = s.replace(a, b)
    return re.sub(r"[^a-z0-9]+", "_", s).strip("_")

def _jahrgang_num(n):
    """Erkennt jahrgangsartige Namen: '7', '7_klasse', 'klasse_7', '10 Klasse'…"""
    m = re.match(r"^(\d{1,2})$", n)
    if m:
        return int(m.group(1))
    m = re.match(r"^(\d{1,2})_?(klasse|kl|jgst|jg)", n)
    if m:
        return int(m.group(1))
    m = re.match(r"^(klasse|kl|jgst|jg)_?(\d{1,2})", n)
    if m:
        return int(m.group(2))
    return None

def jahrgang_key(name):
    """Klassen-Schlüssel ("7", "EF", "Q1" …) aus einem wörtlichen Ordnernamen
    wie '7_Klasse' oder 'EF' – sonst "". Für den Filter ?klasse=… im Hub."""
    n = _norm_key(name)
    num = _jahrgang_num(n)
    if num is not None:
        return str(num)
    if n in JGST_ORDER:
        return {"q12": "Q1_Q2"}.get(n, n.upper())
    return ""

def block_sortkey(name):
    """Sortierschlüssel für wörtliche Ordnernamen (Blöcke & Kacheln).

    Jahrgangsartige Namen zuerst und schulisch geordnet
    (5 … 10, EF, Q1, Q2, Q1/Q2), alles andere danach alphabetisch.
    """
    n = _norm_key(name)
    num = _jahrgang_num(n)
    if num is not None:
        return (0, num, n)
    if n in JGST_ORDER:
        return (0, JGST_ORDER[n], n)
    return (1, 0, n)

def parse_path(rel):
    parts = rel.split("/")
    fach = parts[0]
    main = fach if fach in FACH_MAIN else "sonst"
    kl = ""
    for seg in parts:
        k = klasse_key(seg)
        if k:
            kl = k
            break
    alt = any(seg in ALT_ORDNER for seg in parts)
    kachel_dir = parts[-2] if len(parts) >= 2 else fach

    # Einheit auf Klassenebene: ein Ordner direkt unter einem Fach, der KEINE
    # Klasse ist und NICHT zur alten Struktur gehört. Wird wie eine Klasse
    # (aufklappbarer Button) dargestellt, aber unter eigenem Namen, ganz unten.
    einheit = ""
    if main in FACH_MAIN and not kl and not alt and len(parts) >= 2:
        seg1 = parts[1]
        if not klasse_key(seg1) and seg1 not in ALT_ORDNER:
            einheit = seg1

    # thema = Segment direkt nach klasseNN (neue Struktur), sonst kachel_dir
    thema_seg = ""
    for i, seg in enumerate(parts):
        if klasse_key(seg) and i + 1 < len(parts) - 1:
            thema_seg = parts[i + 1]
            break
    return main, fach, kl, alt, kachel_dir, thema_seg, einheit

def prettify(name):
    name = name.replace("_", " ").replace("-", " ").strip()
    # Klassenarbeit IV etc. beibehalten, sonst Titel-Case für erstes Wort
    if not name:
        return name
    return name[0].upper() + name[1:]

def thema_emoji(key):
    """Emoji für einen Themen-/Ordnernamen.

    Erst exakter Treffer in THEMA_EMOJI, danach Wort-Treffer innerhalb des
    Namens ("Geogebra alle JgSt" → 'geogebra'). Mehrwort-Schlüssel
    (z. B. 'lineare_funktionen') greifen als Teilzeichenkette. Kein Treffer
    → None (Aufrufer setzt den Fallback 📂).
    """
    if not key:
        return None
    k = _norm_key(key)
    if k in THEMA_EMOJI:
        return THEMA_EMOJI[k]
    woerter = set(k.split("_"))
    treffer = [w for w in THEMA_EMOJI
               if (w in woerter) or ("_" in w and w in k)]
    if treffer:
        return THEMA_EMOJI[max(treffer, key=len)]
    return None

# ──────────────────────────────────────────────────────────────────────────────
#  Icons / Link-Titel
# ──────────────────────────────────────────────────────────────────────────────

KERN_NAMEN = {}   # "K6-1" -> "Brüche kürzen und erweitern" (aus kernkompetenzen.md)


def lade_kern_namen(root):
    """Liest die Tabelle | K6-1 | Name | aus _wartung/allgemein/kernkompetenzen.md."""
    KERN_NAMEN.clear()
    pfad = os.path.join(root, "_wartung", "allgemein", "kernkompetenzen.md")
    try:
        with open(pfad, encoding="utf-8") as fh:
            for zeile in fh:
                mm = re.match(r"\|\s*\**(K\d{1,2}-\d{1,2})\**\s*\|\s*(.*?)\s*\|\s*$", zeile)
                if mm:
                    KERN_NAMEN[mm.group(1)] = mm.group(2)
    except OSError:
        pass


def kern_liste(info):
    """Storys und Lernwelten: [(Kürzel, Name)] aus <meta name="kernkompetenzen">; sonst []."""
    if info.get("typ") not in ("Story", "Lernwelt"):
        return []
    roh = (info.get("kernkompetenzen") or "").strip()
    if roh.lower().startswith("passend:"):
        roh = roh.split(":", 1)[1]
    if not roh or roh.lower() == "keine":
        return []
    return [(k, KERN_NAMEN.get(k, "")) for k in (x.strip() for x in roh.split(",")) if k]


def kern_text(info):
    """„K6-1 Brüche kürzen und erweitern · K6-6 Dreisatz“ – für Suche und title."""
    return " · ".join((k + " " + n).strip() for k, n in kern_liste(info))


def link_icon(typ):
    return TYP_ICON.get(typ, (ICON_NEUTRAL, "", ICON_NEUTRAL))[0]

def link_title(info, fname):
    # Vorrang: <meta name="anzeigename"> → <title> → Dateiname
    if info.get("anzeigename"):
        return info["anzeigename"]
    if info.get("title"):
        return info["title"]
    # Fallback: Dateiname ohne Suffix, hübsch
    base = re.sub(r"\.html$", "", fname)
    base = re.sub(r"_(ls|ue|sfs|test|bonus)\d*$", "", base)
    return prettify(base)

def esc(s):
    return html.escape(s, quote=True)

def gruppen_schluessel(info, fname):
    """Bestimmt, welche Seiten einer Kachel in dieselbe Zeile gehören.

    1. <meta name="gruppe" content="…"> gewinnt (normalisiert).
    2. Sonst der Dateinamen-Stamm ohne Typ-Suffix:
       gewinn_ls.html / gewinn_ue.html / gewinn_ue2.html / gewinn_test.html
       → alle 'gewinn'.
    Beide Varianten landen im selben Namensraum: Ein Metatag
    'gewinn' fasst also auch mit der Datei gewinn_ue.html (ohne Tag) zusammen.
    """
    g = (info.get("gruppe") or "").strip()
    if g:
        return _norm_key(g)
    base = re.sub(r"\.html?$", "", fname, flags=re.I).strip()
    base = re.sub(r"[_\-\s](ls|ue|sfs|test|bonus|lehrer)\d*$", "", base, flags=re.I)
    return _norm_key(base)

# ──────────────────────────────────────────────────────────────────────────────
#  Kachel bauen
# ──────────────────────────────────────────────────────────────────────────────

def build_kachel_tabelle(files, metas):
    """Links einer Kachel als Spalten-Raster.

    Spalten: Lernseite | Übung | Wissenstest (| Sonstiges).
    Zeilen:  zusammengehörige Seiten (siehe gruppen_schluessel).
    Mehrere Seiten gleichen Typs in einer Gruppe stehen untereinander
    in derselben Zelle.
    """
    def sortkey(item):
        rel, fname = item
        typ = metas[rel].get("typ", "")
        order = {"Lernseite": 0, "Übung": 1, "Schritt für Schritt": 2, "Story": 2, "Schreibwerkstatt": 2, "Test": 3, "Bonus": 4}.get(typ, 5)
        return (order, fname.lower())

    # Zeilen in der Reihenfolge ihres ersten Auftretens: Gruppen mit
    # Lernseite zuerst, dann solche, die mit einer Übung beginnen, usw.
    zeilen = OrderedDict()
    for rel, fname in sorted(files, key=sortkey):
        info = metas[rel]
        key = gruppen_schluessel(info, fname)
        spalte = TYP_SPALTE.get(info.get("typ", ""), "sonst")
        zeilen.setdefault(key, defaultdict(list))[spalte].append((rel, fname))

    sonst_eintraege = [metas[rel].get("typ", "")
                       for z in zeilen.values() for rel, _ in z.get("sonst", [])]
    spalten = list(KACHEL_SPALTEN)
    if sonst_eintraege:
        spalten.append(SPALTE_SONST)
    # Sonstiges-Spalte enthält nur Lehrerseiten → für Schüler ausblenden
    sonst_nur_lehrer = bool(sonst_eintraege) and all(t == "Lehrer" for t in sonst_eintraege)

    def link_html(rel, fname, mit_icon):
        info = metas[rel]
        typ = info.get("typ", "")
        title = link_title(info, fname)
        if typ == "Lehrer":
            return (f'<a href="{esc(rel)}" class="lehrer-link" target="_blank" '
                    f'rel="noopener">{esc(title)}</a>')
        icon = f"{link_icon(typ)} " if (mit_icon or typ in TYP_MIT_ICON) else ""
        en = info.get("titel_en", "")
        cls = '' if en else ' class="nur-de"'
        return f'<a href="{esc(rel)}"{cls} target="_blank" rel="noopener">{esc(icon)}{zw(title, en)}</a>'

    ind = "                  "
    kt_cls = "kt sonst-lehrer" if sonst_nur_lehrer else "kt"
    out = [f'                <div class="{kt_cls}" style="--kt-cols:{len(spalten)}">']
    # Kopfzeile
    out.append(ind + '<div class="kt-row kt-head">' + "".join(
        f'<div class="kt-cell {css} spalte-{key}">{zw(head, SPALTE_EN.get(key))}</div>'
        for key, head, css in spalten) + '</div>')
    # Datenzeilen
    for key, zeile in zeilen.items():
        alle_typen = [metas[rel].get("typ", "") for cell in zeile.values() for rel, _ in cell]
        row_cls = "kt-row nur-lehrer" if all(t == "Lehrer" for t in alle_typen) else "kt-row"
        cells = []
        for skey, _, _ in spalten:
            eintraege = zeile.get(skey, [])
            if eintraege:
                inner = "".join(link_html(rel, fn, skey == "sonst") for rel, fn in eintraege)
            else:
                inner = '<span class="kt-leer">–</span>'
            cells.append(f'<div class="kt-cell spalte-{skey}">{inner}</div>')
        out.append(ind + f'<div class="{row_cls}">' + "".join(cells) + '</div>')
    out.append('                </div>')
    return "\n".join(out)


def build_kachel(kachel_dir, files, metas):
    """files: Liste (rel, fname); metas: dict rel->info"""
    # Kachelname: <meta kachel> (erste gesetzte gewinnt) sonst Ordnername
    kachel_meta = kachel_en = ""
    for rel, _ in files:
        if metas[rel].get("kachel"):
            kachel_meta = metas[rel]["kachel"]; kachel_en = metas[rel].get("kachel_en", ""); break
    if kachel_meta:
        name = kachel_meta
    else:
        em = thema_emoji(kachel_dir) or KACHEL_EMOJI_FALLBACK
        name = f"{em} {prettify(kachel_dir)}"
        en_k = ORDNER_EN.get(_norm_key(kachel_dir))
        kachel_en = f"{em} {en_k}" if en_k else ""

    # Badges zählen
    cnt = defaultdict(int)
    for rel, _ in files:
        typ = metas[rel].get("typ", "")
        if typ in TYP_ICON:
            cnt[typ] += 1
        else:
            cnt["_neutral"] += 1
    badge_parts = []
    for typ, (_, cls, em) in TYP_ICON.items():
        if cnt.get(typ):
            badge_parts.append(f'<span class="kbadge {cls}">{em} {cnt[typ]}</span>')
    if cnt.get("_neutral"):
        badge_parts.append(f'<span class="kbadge">{ICON_NEUTRAL} {cnt["_neutral"]}</span>')
    badges = "".join(badge_parts)

    tabelle = build_kachel_tabelle(files, metas)
    return (
        '            <div class="kachel" onclick="toggleKachel(this, event)">\n'
        f'              <div class="kachel-name">{zw(name, kachel_en)}</div>\n'
        f'              <div class="kachel-badges">{badges}</div>\n'
        '              <div class="kachel-links" style="display:none">\n'
        f'{tabelle}\n'
        '              </div>\n'
        '            </div>'
    )

# ──────────────────────────────────────────────────────────────────────────────
#  Hauptaufbau
# ──────────────────────────────────────────────────────────────────────────────

def klasse_sortkey_str(k):
    # Einheiten (#name) alphabetisch untereinander
    return k.lstrip("#").lower()

# Ordner, die NIE auf der Startseite erscheinen:
#   intern/   – nicht gelistet (Kollegen bekommen den Link), aber öffentlich erreichbar
#   _…/       – z. B. _privat/ (per .gitignore gar nicht im Repo)
def ordner_versteckt(name):
    return name.lower() == "intern" or name.startswith("_") or name.startswith(".")

def ist_hubignore(full):
    """Seiten mit <meta name="hubignore"> erscheinen nicht auf der Startseite."""
    try:
        with open(full, encoding="utf-8", errors="ignore") as f:
            return 'name="hubignore"' in f.read(16384)   # Kopf mit Dauer-Speicher und Sprach-Baustein
    except Exception:
        return False

def build(root, out):
    global SPRACH_BAUSTEIN
    root = os.path.abspath(root)
    lade_kern_namen(root)
    SPRACH_BAUSTEIN = lade_sprach_baustein(root)
    files = []
    for dirpath, dirs, fnames in os.walk(root):
        dirs[:] = [d for d in dirs if not ordner_versteckt(d)]
        for fn in fnames:
            if not fn.lower().endswith(".html"):
                continue
            full = os.path.join(dirpath, fn)
            rel = os.path.relpath(full, root).replace(os.sep, "/")
            if rel.lower() == "dino_hub.html":
                continue
            if fn.lower().startswith("xxx"):
                continue
            if fn.startswith("_"):        # ausgeblendet (z. B. generierte Ordner-Übersichten)
                continue
            if ist_hubignore(full):       # z. B. Weiterleitungen umgezogener Seiten
                continue
            files.append((rel, fn, full))

    metas = {}
    for rel, fn, full in files:
        metas[rel] = read_meta(full)

    # Gruppieren: fach -> klasse -> thema -> kachel_dir -> [(rel,fn)]
    tree = defaultdict(lambda: defaultdict(lambda: defaultdict(lambda: defaultdict(list))))
    alt_tree = defaultdict(lambda: defaultdict(lambda: defaultdict(list)))  # fach->klasse->ordner(lernseiten/uebungen/tests)->[..]
    sonst = defaultdict(list)  # kachel_dir -> [(rel,fn)]
    search_index = OrderedDict()   # rel -> {...}
    tooltip_index = OrderedDict()  # fname -> {typ,desc}

    einheit_namen = {}  # main -> {einheit_key -> ordnername}
    for rel, fn, full in files:
        main, fach, kl, alt, kdir, thema, einheit = parse_path(rel)
        info = metas[rel]
        # Such-/Tooltip-Index
        typ = info.get("typ") or ""
        desc = info.get("description") or info.get("title") or ""
        search_index[rel] = {
            "title": link_title(info, fn),
            "desc": desc,
            "kw": " ".join(x for x in (info.get("keywords", ""),
                                       info.get("voraussetzungen", "") if typ in ("Story", "Lernwelt") else "") if x),
            "typ": typ,
            "kl": kl,
            "fach": main if main in FACH_MAIN else "",
            "kern": kern_text(info),
            "en": info.get("titel_en", ""),
            "desc_en": info.get("description_en", ""),
        }
        tooltip_index[fn] = {"typ": typ or "Datei", "desc": desc, "kern": kern_liste(info),
                             "desc_en": info.get("description_en", "")}

        if main == "sonst":
            sonst[kdir].append((rel, fn))
        elif alt:
            # ordner = welches der drei
            ordner = next((s for s in rel.split("/") if s in ALT_ORDNER), "lernseiten")
            alt_tree[fach][kl][ordner].append((rel, fn))
        elif einheit:
            # Einheit auf Klassenebene: Pseudo-Klasse "#<einheit>" (sortiert zuletzt).
            # Innere Ebene = zweites Pfadsegment nach der Einheit (wörtlich),
            # z. B. "7_Klasse", "EF". Kachel = letzter Ordner wie üblich.
            ekey = "#" + einheit
            einheit_namen.setdefault(main, {})[ekey] = einheit
            parts = rel.split("/")
            inner = parts[2] if len(parts) > 3 else einheit  # Gruppierungsebene
            tree[main][ekey][inner][kdir].append((rel, fn))
        else:
            tree[main][kl][thema or kdir][kdir].append((rel, fn))

    # ── HTML zusammensetzen ──
    tpl_head = TPL_HEAD
    # Datum aktualisieren
    heute = date.today().strftime("%d.%m.%Y")
    tpl_head = re.sub(r'(<span class="ts">)(.*?)(</span>)',
                      lambda m: m.group(1) + zw('aktualisiert ' + heute, 'updated ' + heute) + m.group(3), tpl_head, count=1)
    # Sprach-Baustein direkt nach <meta charset> (TEIL 3.9), Umschalter und CSS
    tpl_head = mit_sprache(tpl_head)
    tpl_head = tpl_head.replace('<!--SPRACHKNOPF-->', sprach_knopf(), 1)

    cards = []
    fach_order = ["mathe", "bio", "kompass", "sonst"]
    for fach in fach_order:
        if fach == "sonst":
            if not sonst:
                continue
            cards.append(build_sonst_card(sonst, metas))
            continue
        if fach not in tree and fach not in alt_tree:
            continue
        cards.append(build_fach_card(fach, tree.get(fach, {}), alt_tree.get(fach, {}), metas, einheit_namen.get(fach, {})))

    card_area = '<div class="card-area" id="cardArea">\n\n' + "\n\n".join(cards) + "\n\n</div>"

    # JS-Objekte
    mi_lines = []
    for fn, v in tooltip_index.items():
        kern = f",kern:{json.dumps(v['kern'],ensure_ascii=False)}" if v["kern"] else ""
        den = f",desc_en:{json.dumps(v['desc_en'],ensure_ascii=False)}" if v.get("desc_en") else ""
        mi_lines.append(f"  {json.dumps(fn, ensure_ascii=False)}: {{typ:{json.dumps(v['typ'],ensure_ascii=False)},desc:{json.dumps(v['desc'],ensure_ascii=False)}{den}{kern}}},")
    meta_info_js = "const META_INFO = {\n" + "\n".join(mi_lines) + "\n};"

    m2_lines = []
    for rel, v in search_index.items():
        m2_lines.append(
            f"  {json.dumps(rel,ensure_ascii=False)}:{{title:{json.dumps(v['title'],ensure_ascii=False)},"
            f"desc:{json.dumps(v['desc'],ensure_ascii=False)},kw:{json.dumps(v['kw'],ensure_ascii=False)},"
            f"typ:{json.dumps(v['typ'],ensure_ascii=False)},kl:{json.dumps(v['kl'],ensure_ascii=False)},"
            f"fach:{json.dumps(v['fach'],ensure_ascii=False)}"
            + (f",kern:{json.dumps(v['kern'],ensure_ascii=False)}" if v["kern"] else "")
            + (f",en:{json.dumps(v['en'],ensure_ascii=False)}" if v["en"] else "")
            + (f",desc_en:{json.dumps(v['desc_en'],ensure_ascii=False)}" if v["desc_en"] else "") + "},"
        )
    meta_js = "const META = {\n" + "\n".join(m2_lines) + "\n};"

    js_head = TPL_JS_HEAD
    js_mid  = TPL_JS_MID
    js_tail = TPL_JS_TAIL

    full_html = (
        tpl_head + "\n" + card_area + "\n\n" +
        js_head + meta_info_js + js_mid + meta_js + js_tail
    )

    with open(out, "w", encoding="utf-8") as f:
        f.write(full_html)

    # ── 404-Seite (Vorschläge bei falscher Adresse) ──
    build_404(root, search_index)

    # ── Übersichten Storys und Adventskalender ──
    build_spiele_uebersichten(root, files, metas, heute)
    build_lernwelten_uebersicht(root, files, metas, heute)

    # ── Teilbaum-Übersichten aus linking.txt ──
    uebersichten = build_linking_overviews(root, heute)

    # Liste erkannter Einheiten (für Kontroll-Hinweis im Log)
    erkannte_einheiten = []
    for f, emap in einheit_namen.items():
        for ekey, name in emap.items():
            erkannte_einheiten.append(f"{f}/{name}")

    return len(files), out, uebersichten, erkannte_einheiten


def build_linking_overviews(root, heute):
    """Sucht in allen Ordnern nach 'linking.txt' und baut je eine
    Ordner-Übersicht über den Teilbaum ab diesem Ordner."""
    gebaut = []
    for dirpath, dirs, fnames in os.walk(root):
        dirs[:] = [d for d in dirs if not (d.startswith("_") or d.startswith("."))]
        # Trigger-Datei: 'linking.txt' – toleriert auch die von Windows erzeugte
        # Doppel-Endung 'linking.txt.txt'.
        trigger = next((f for f in fnames
                        if f.lower() in ("linking.txt", "linking.txt.txt")), None)
        if not trigger:
            continue
        # Ausgabenamen bestimmen: erste nichtleere Zeile
        lp = os.path.join(dirpath, trigger)
        outname = ""
        try:
            with open(lp, encoding="utf-8") as f:
                for line in f:
                    line = line.strip()
                    if line:
                        outname = line
                        break
        except Exception:
            with open(lp, encoding="cp1252") as f:
                for line in f:
                    line = line.strip()
                    if line:
                        outname = line
                        break
        if not outname:
            outname = "_uebersicht.html"
        # Sicherheit: nur Dateiname, .html erzwingen, _-Präfix erzwingen
        outname = os.path.basename(outname)
        if not outname.lower().endswith(".html"):
            outname += ".html"
        if not outname.startswith("_"):
            outname = "_" + outname

        # Teilbaum ab dirpath sammeln (relativ zu diesem Ordner)
        sub = []
        for dp, _, fns in os.walk(dirpath):
            for fn in fns:
                if not fn.lower().endswith(".html"):
                    continue
                if fn.startswith("_") or fn.lower().startswith("xxx"):
                    continue
                if fn.lower() == "dino_hub.html":
                    continue
                full = os.path.join(dp, fn)
                rel_here = os.path.relpath(full, dirpath).replace(os.sep, "/")
                sub.append((rel_here, fn, full))
        if not sub:
            continue

        html_out = mit_sprache(render_overview(dirpath, root, sub, heute))
        with open(os.path.join(dirpath, outname), "w", encoding="utf-8") as f:
            f.write(html_out)
        gebaut.append((os.path.relpath(dirpath, root).replace(os.sep, "/"), outname, len(sub)))
    return gebaut


def render_overview(dirpath, root, sub, heute):
    """Baut eine Übersicht im Dino-Hub-Kachelstil über den Teilbaum.
    Ebenen werden automatisch erkannt: <thema>/<kachel>/datei, wobei
    fehlende Ebenen zusammenfallen. Kacheln zeigen ihre Links offen.
    Links relativ zum Ordner."""
    metas = {rel: read_meta(full) for rel, fn, full in sub}
    ordner_name = os.path.basename(dirpath.rstrip(os.sep)) or "Übersicht"

    # Gruppierung: thema (vorletzte Verzeichnisebene relativ) → kachel (letzte).
    # Für jede Datei den relativen Pfad in Segmente zerlegen:
    #   [] direkt im Ordner                → thema="", kachel="(direkt)"
    #   [a]/datei                          → thema="",  kachel=a
    #   [a,b,...]/datei                    → thema=a,   kachel=(letzter Ordner)
    themen = defaultdict(lambda: defaultdict(list))  # thema -> kachel_dir -> [(rel,fn)]
    for rel, fn, full in sub:
        segs = rel.split("/")[:-1]  # Ordnersegmente ohne Dateiname
        if not segs:
            thema, kdir = "", "(direkt)"
        elif len(segs) == 1:
            thema, kdir = "", segs[0]
        else:
            thema, kdir = segs[0], segs[-1]
        themen[thema][kdir].append((rel, fn))

    def seg_label(seg):
        k = klasse_key(seg)
        if k:
            return klasse_html(k)
        return ordner_html(seg)

    # Kacheln über den vorhandenen Baustein bauen (offen dargestellt).
    def kachel_html(kdir, files):
        # build_kachel liefert die Hub-Kachel; wir zeigen die Links offen,
        # indem wir style="display:none" entfernen und 'open' setzen.
        h = build_kachel(kdir if kdir != "(direkt)" else ordner_name, files, metas)
        h = h.replace('style="display:none"', "")
        h = h.replace('class="kachel"', 'class="kachel open"')
        # Storys: Kernkompetenzen beim Darüberfahren (title), TEIL 2.11
        for rel, _fn in files:
            kt = kern_text(metas[rel])
            if kt:
                h = re.sub(r'<a href="' + re.escape(esc(rel)) + '"',
                           lambda _m: f'<a href="{esc(rel)}" title="{esc("🧠 Kernkompetenzen: " + kt)}"', h, count=1)
        return h

    blocks = []
    # Reihenfolge: erst direkte/kachel-only (thema=""), dann Themen sortiert
    # (jahrgangsartig 7_Klasse … EF vor alphabetisch – siehe block_sortkey)
    for thema in [""] + sorted((k for k in themen if k), key=block_sortkey):
        kacheln = themen[thema]
        grid = "\n".join(kachel_html(kd, fl) for kd, fl in
                         sorted(kacheln.items(), key=lambda x: block_sortkey(x[0])))
        if thema:
            em = thema_emoji(thema) or KACHEL_EMOJI_FALLBACK
            blocks.append(
                '  <div class="thema-block">\n'
                f'    <div class="thema-header"><span class="thema-icon">{em}</span>'
                f'<span class="thema-title">{seg_label(thema)}</span></div>\n'
                f'    <div class="kachel-grid">\n{grid}\n    </div>\n'
                '  </div>'
            )
        else:
            # ohne Thema-Überschrift, aber gleiche Grid-Optik
            blocks.append(f'  <div class="kachel-grid">\n{grid}\n  </div>')
    body = "\n".join(blocks)

    return f"""<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="hubignore" content="1">
<title>{esc(prettify(ordner_name))} – Übersicht</title>
<style>
  :root{{--bg:#f0f2f8;--surface:#fff;--border:#d4daf0;--bl:#e8ecf8;
    --mathe:#1d4ed8;--ml:#eff6ff;--bio:#15803d;--biol:#f0fdf4;--text:#1f2a37;}}
  *{{box-sizing:border-box}}
  body{{font-family:system-ui,-apple-system,"Segoe UI",sans-serif;
    max-width:1000px;margin:0 auto;padding:24px 18px;background:var(--bg);color:var(--text)}}
  h1{{font-size:1.5rem;margin:0 0 4px}}
  .ts{{color:#6b7280;font-size:.85rem;margin-bottom:18px}}
  .search{{width:100%;padding:10px 12px;font-size:1rem;margin-bottom:18px;
    border:1px solid #d1d9e6;border-radius:10px}}
  .thema-block{{background:var(--surface);border:1px solid var(--bl);border-radius:14px;
    overflow:hidden;margin-bottom:14px}}
  .thema-header{{display:flex;align-items:center;gap:.6rem;padding:.6rem 1rem;
    border-bottom:1px solid var(--bl);background:var(--ml)}}
  .thema-title{{font-weight:700;font-size:.95rem;flex:1;color:var(--mathe)}}
  .kachel-grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));
    gap:.5rem;padding:.6rem;margin-bottom:14px}}
  .thema-block .kachel-grid{{margin-bottom:0}}
  .kachel{{background:#f8fafd;border:1px solid var(--bl);border-radius:10px;padding:.55rem .7rem}}
  .kachel.open{{grid-column:1/-1}}
  .kachel-name{{font-size:.85rem;font-weight:600;color:var(--text);margin-bottom:.35rem;line-height:1.3}}
  .kachel-badges{{display:flex;gap:.3rem;flex-wrap:wrap}}
  .kbadge{{font-size:.65rem;padding:.15rem .45rem;border-radius:20px;font-weight:600}}
  .kbadge.ls{{background:#dbeafe;color:#1d4ed8}}
  .kbadge.ue{{background:#ccfbf1;color:#0f766e}}
  .kbadge.sfs{{background:#e0e7ff;color:#3730a3}}
  .kbadge.story{{background:#fce7f3;color:#9d174d}}
  .kbadge.lw{{background:#ecfccb;color:#3f6212}}
  .kbadge.sw{{background:#e0e7ff;color:#3730a3}}
  .kbadge.test{{background:#fee2e2;color:#b91c1c}}
  .kbadge.bonus{{background:#ede9fe;color:#6d28d9}}
  .kbadge.lehrer{{background:#fef3c7;color:#92400e}}
  .kachel-links{{margin-top:.5rem;border-top:1px solid var(--bl);padding-top:.4rem;
    display:flex;flex-direction:column;gap:.2rem}}
  .kachel-links a{{font-size:.82rem;color:var(--mathe);text-decoration:none;padding:.2rem .1rem;display:block}}
  .kachel-links a:hover{{text-decoration:underline}}
  .lehrer-link{{color:#92400e !important;font-style:italic}}
  /* Spalten Lernseite / Übung / Wissenstest */
  .kt{{display:flex;flex-direction:column;border:1px solid var(--bl);border-radius:8px;overflow:hidden;background:#fff}}
  .kt-row{{display:grid;grid-template-columns:repeat(var(--kt-cols,3),minmax(0,1fr));border-top:1px solid var(--bl)}}
  .kt-row:first-child{{border-top:none}}
  .kt-cell{{padding:.3rem .5rem;border-left:1px solid var(--bl);min-width:0;display:flex;flex-direction:column;gap:.1rem}}
  .kt-cell:first-child{{border-left:none}}
  .kt-head .kt-cell{{font-size:.62rem;text-transform:uppercase;letter-spacing:.08em;font-weight:700;border-bottom:2px solid}}
  .kt-head .lernen{{color:#1d4ed8;background:#eff6ff;border-bottom-color:#1d4ed8}}
  .kt-head .uebung{{color:#0f766e;background:#f0fdfa;border-bottom-color:#0f766e}}
  .kt-head .test{{color:#b91c1c;background:#fff1f2;border-bottom-color:#b91c1c}}
  .kt-head .sonstig{{color:#7c3aed;background:#f5f3ff;border-bottom-color:#7c3aed}}
  .kt a{{overflow-wrap:break-word;-webkit-hyphens:auto;hyphens:auto}}
  .kt-leer{{color:#cbd5e1;font-size:.8rem;padding:.2rem .1rem}}
  .foot{{color:#9aa4b2;font-size:.8rem;text-align:center;margin-top:24px}}
</style>
</head>
<body>
  <h1>📂 {esc(prettify(ordner_name))}</h1>
  <div class="ts">{zw(f"Übersicht · aktualisiert {heute} · {len(sub)} Seiten", f"Overview · updated {heute} · {len(sub)} pages")}</div>
  <input class="search" placeholder="🔍 filtern…" oninput="ovFilter(this.value)">
  <script>document.querySelector('input.search').placeholder = SP('🔍 filtern…', '🔍 filter…');</script>
{body}
  <div class="foot">{zw("Automatisch erzeugt · Links relativ zu diesem Ordner", "Generated automatically · links relative to this folder")}</div>
<script>
function ovFilter(q){{
  q=q.toLowerCase();
  document.querySelectorAll('.kachel').forEach(k=>{{
    const t=k.textContent.toLowerCase();
    k.style.display=t.includes(q)?'':'none';
  }});
  // Thema-Blöcke ausblenden, wenn keine Kachel sichtbar
  document.querySelectorAll('.thema-block').forEach(b=>{{
    const vis=[...b.querySelectorAll('.kachel')].some(k=>k.style.display!=='none');
    b.style.display=vis?'':'none';
  }});
}}
</script>
</body>
</html>"""


# Ordner, die innerhalb eines Schuljahres immer ganz unten stehen (Reihenfolge = Liste)
ORDNER_UNTEN = ["klassenarbeiten", "spiele", "arbeiten", "kernkompetenzen"]

def ordner_unten(name):
    """0 = normal einsortieren; 1, 2 … = ans Ende (in der Reihenfolge von ORDNER_UNTEN)."""
    k = _norm_key(name)
    for i, u in enumerate(ORDNER_UNTEN, 1):
        if k == u or k.startswith(u):
            return i
    return 0


def build_fach_card(fach, klassen, alt_klassen, metas, einheiten=None):
    einheiten = einheiten or {}
    label = FACH_LABEL[fach].split(" ", 1)[1]
    label_en = FACH_LABEL_EN[fach].split(" ", 1)[1]
    icon = FACH_ICON[fach]
    parts = [
        f'<div class="card" data-fach="{fach}" id="card-{fach}">',
        '  <div class="card-header">',
        f'    <span class="card-icon">{icon}</span>',
        f'    <span class="card-title">{zw(label, label_en)}</span>',
        '  </div>',
    ]

    def sortkey(k):
        # Einheiten (#...) immer nach allen Klassen einsortieren
        if k.startswith("#"):
            return (1, klasse_sortkey_str(k))
        return (0, klasse_sortkey(k))

    for kl in sorted(klassen.keys(), key=sortkey):
        themen = klassen[kl]
        n_files = sum(len(kd) for th in themen.values() for kd in th.values())
        if kl.startswith("#"):
            ordnername = einheiten.get(kl, kl[1:])
            em = thema_emoji(ordnername) or KACHEL_EMOJI_FALLBACK
            klabel = esc(f"{em} {prettify(ordnername)}")
            btn_icon = ""            # Emoji steckt schon im Label
        else:
            klabel = klasse_html(kl)
            btn_icon = "📚 "
        dk = "" if kl.startswith("#") else kl
        parts.append(f'  <div class="klasse-wrap" data-klasse="{esc(dk)}">')
        parts.append(f'    <button class="klasse-btn" aria-expanded="false" onclick="toggleKlasse(this)">')
        parts.append(f'      <span class="klasse-label">{btn_icon}{klabel}</span><span class="klasse-count">{n_files}</span><span class="klasse-arrow">▼</span>')
        parts.append('    </button>')
        parts.append('    <div class="klasse-panel">')
        parts.append('      <div class="themen-bereich">')
        # Themen-/Jahrgangsblöcke sortiert: 7_Klasse … 10_Klasse, EF, Q1, Q2,
        # danach alles Übrige alphabetisch (siehe block_sortkey).
        for thema in sorted(themen.keys(), key=lambda t: (ordner_unten(t), block_sortkey(t))):
            em = thema_emoji(thema) or KACHEL_EMOJI_FALLBACK
            # Bei Einheiten bleiben innere Ordnernamen wörtlich stehen
            thema_title = esc(thema) if kl.startswith("#") else ordner_html(thema)
            jk = jahrgang_key(thema) if kl.startswith("#") else ""
            parts.append(f'        <div class="thema-block" data-klasse="{esc(jk)}">')
            parts.append(f'          <div class="thema-header"><span class="thema-icon">{em}</span><span class="thema-title">{thema_title}</span></div>')
            parts.append('          <div class="kachel-grid">')
            for kdir, flist in sorted(themen[thema].items(), key=lambda x: block_sortkey(x[0])):
                parts.append(build_kachel(kdir, flist, metas))
            parts.append('          </div>')
            parts.append('        </div>')
        parts.append('      </div>')
        parts.append('    </div>')
        parts.append('  </div>')

    # Alte Struktur
    if alt_klassen:
        parts.append('  <div class="alt-wrap">')
        parts.append('    <button class="alt-btn" aria-expanded="false" onclick="toggleAlt(this)">')
        parts.append('      <span style="flex:1">📁 ' + zw('Alte Struktur – Migration ausstehend', 'Old structure – migration pending') + '</span><span class="alt-arrow">▼</span>')
        parts.append('    </button>')
        parts.append('    <div class="alt-panel">')
        COL = {"lernseiten": ("lernen", zw("📖 Lernseiten", "📖 Learning pages")),
               "uebungen": ("uebung", zw("✏️ Übungen", "✏️ Practice")),
               "tests": ("test", zw("🔍 Tests", "🔍 Quizzes"))}
        for kl in sorted(alt_klassen.keys(), key=klasse_sortkey):
            ordner = alt_klassen[kl]
            n = sum(len(v) for v in ordner.values())
            klabel = klasse_html(kl)
            parts.append('      <div class="jgst">')
            parts.append('        <button class="jgst-toggle" aria-expanded="false" onclick="toggleJgst(this)">')
            parts.append(f'          <span class="jgst-label">{klabel} – {zw("alt", "old")}</span><span class="jgst-count">{n}</span><span class="jgst-arrow">▼</span>')
            parts.append('        </button>')
            parts.append('        <div class="jgst-panel">')
            ncols = len(ordner)
            parts.append(f'          <div class="col-grid c{max(1,ncols)}">')
            for okey in ("lernseiten", "uebungen", "tests"):
                if okey not in ordner:
                    continue
                cls, head = COL[okey]
                parts.append(f'            <div class="col-group"><div class="col-head {cls}">{head}</div><div class="links">')
                for rel, fn in sorted(ordner[okey], key=lambda x: x[1]):
                    title = link_title(metas[rel], fn)
                    en = metas[rel].get("titel_en", "")
                    nd = "" if en else " nur-de"
                    parts.append(f'              <a class="link-row{nd}" href="{esc(rel)}" target="_blank" rel="noopener"><span class="link-icon">📄</span><span class="link-name">{zw(title, en)}</span></a>')
                parts.append('            </div></div>')
            parts.append('          </div>')
            parts.append('        </div>')
            parts.append('      </div>')
        parts.append('    </div>')
        parts.append('  </div>')

    parts.append('</div>')
    return "\n".join(parts)


def build_sonst_card(sonst, metas):
    parts = [
        '<div class="card" data-fach="sonst" id="card-sonst">',
        '  <div class="card-header">',
        '    <span class="card-icon">📁</span>',
        '    <span class="card-title">' + zw('Sonstiges', 'Other') + '</span>',
        '  </div>',
        '  <div class="themen-bereich">',
        '    <div class="thema-block">',
        '      <div class="kachel-grid">',
    ]
    for kdir, flist in sorted(sonst.items(), key=lambda x: block_sortkey(x[0])):
        parts.append(build_kachel(kdir, flist, metas))
    parts.append('      </div>')
    parts.append('    </div>')
    parts.append('  </div>')
    parts.append('</div>')
    return "\n".join(parts)


TPL_HEAD = r"""<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>🦖 Dinos Lernwerkstatt</title>
<style>
  :root {
    --bg:#f0f2f8;--surface:#fff;--border:#d4daf0;--bl:#e8ecf8;
    --mathe:#1d4ed8;--ml:#eff6ff;--bio:#15803d;--biol:#f0fdf4;
    --kompass:#be185d;--kl:#fdf2f8;--sonst:#475569;--sl:#f8fafc;
    --text:#0f172a;--muted:#64748b;
    --shadow:0 4px 12px rgba(15,23,42,.10),0 12px 40px rgba(15,23,42,.08);
  }
  *,*::before,*::after{box-sizing:border-box;margin:0;padding:0}
  body{background:var(--bg);color:var(--text);font-family:system-ui,-apple-system,'Segoe UI',Roboto,'Helvetica Neue',Arial,sans-serif;font-weight:400;min-height:100vh;padding:0 0 6rem;overflow-x:hidden}

  /* topbar */
  .topbar{background:#0f1f0f;padding:1rem 1.5rem .9rem;position:sticky;top:0;z-index:50;box-shadow:0 2px 12px rgba(15,23,42,.4);border-bottom:3px solid #22c55e}
  .topbar-inner{max-width:960px;margin:0 auto}
  .topbar h1{font-family:Georgia,'Times New Roman',serif;font-size:1rem;color:#e2e8f0;margin-bottom:.7rem;display:flex;align-items:center;gap:.5rem;flex-wrap:wrap}
  .topbar h1 .ts{margin-left:auto;font-size:.7rem;opacity:.5;font-family:system-ui,-apple-system,'Segoe UI',Roboto,'Helvetica Neue',Arial,sans-serif;font-weight:400}
  .lehrer-badge{background:#f59e0b;color:#0f172a;font-size:.7rem;font-weight:700;padding:.2rem .6rem;border-radius:20px;display:none}
  .lehrer-badge.visible{display:inline-block}
  .tabs{display:flex;gap:.5rem;overflow-x:auto;scrollbar-width:none;-webkit-overflow-scrolling:touch}
  .tabs::-webkit-scrollbar{display:none}
  .tab-btn{display:flex;align-items:center;gap:.45rem;padding:.52rem 1rem;border-radius:10px;border:1.5px solid rgba(255,255,255,.12);background:rgba(255,255,255,.06);color:#94a3b8;font-family:system-ui,-apple-system,'Segoe UI',Roboto,'Helvetica Neue',Arial,sans-serif;font-size:.82rem;font-weight:600;cursor:pointer;white-space:nowrap;transition:all .18s;-webkit-tap-highlight-color:transparent;min-height:40px}
  .tab-btn:hover{background:rgba(255,255,255,.12);color:#e2e8f0}
  .tab-btn.active[data-fach="mathe"]{background:var(--mathe);color:#fff;border-color:var(--mathe)}
  .tab-btn.active[data-fach="bio"]{background:var(--bio);color:#fff;border-color:var(--bio)}
  .tab-btn.active[data-fach="kompass"]{background:var(--kompass);color:#fff;border-color:var(--kompass)}
  .tab-btn.active[data-fach="sonst"]{background:var(--sonst);color:#fff;border-color:var(--sonst)}
  .tab-btn.active[data-fach="suche"]{background:#7c3aed;color:#fff;border-color:#7c3aed}

  /* Lehrermodus */
  .lehrer-only{display:none}
  body.lehrer-mode .lehrer-only{display:block}
  body.lehrer-mode .kachel-links a.lehrer-link{display:block}
  .kachel-links a.lehrer-link{display:none;color:#92400e !important;font-style:italic}
  .kachel-links a.lehrer-link::before{content:'👨‍🏫 '}

  /* search */
  .search-bar{max-width:960px;margin:1.25rem auto 0;padding:0 1.25rem;display:none}
  .search-bar.visible{display:block}
  .search-row{display:flex;gap:.6rem;flex-wrap:wrap;align-items:center;background:var(--surface);border:1px solid var(--border);border-radius:14px;padding:.75rem 1rem;box-shadow:var(--shadow);margin-bottom:.75rem}
  .search-input{flex:1;min-width:180px;border:none;outline:none;font-family:system-ui,-apple-system,'Segoe UI',Roboto,'Helvetica Neue',Arial,sans-serif;font-size:.95rem;color:var(--text);background:transparent}
  .search-input::placeholder{color:var(--muted)}
  .filter-group{display:flex;gap:.4rem;flex-wrap:wrap}
  .filter-btn{padding:.3rem .7rem;border-radius:20px;border:1.5px solid var(--border);background:#f8fafd;color:var(--muted);font-size:.75rem;font-weight:600;cursor:pointer;transition:all .15s;-webkit-tap-highlight-color:transparent}
  .filter-btn.active{background:#7c3aed;color:#fff;border-color:#7c3aed}
  .fach-filter-btn{padding:.3rem .7rem;border-radius:20px;border:1.5px solid var(--border);background:#f8fafd;color:var(--muted);font-size:.75rem;font-weight:600;cursor:pointer;transition:all .15s;-webkit-tap-highlight-color:transparent}
  .fach-filter-btn.active[data-val="mathe"]{background:var(--mathe);color:#fff;border-color:var(--mathe)}
  .fach-filter-btn.active[data-val="bio"]{background:var(--bio);color:#fff;border-color:var(--bio)}
  .fach-filter-btn.active[data-val=""]{background:#7c3aed;color:#fff;border-color:#7c3aed}
  .search-results{background:var(--surface);border:1px solid var(--border);border-radius:14px;overflow:hidden;box-shadow:var(--shadow)}
  .sri{display:flex;align-items:center;gap:.75rem;padding:.65rem 1.2rem;text-decoration:none;color:var(--text);border-bottom:1px solid var(--bl);transition:background .12s;min-height:48px}
  .sri:last-child{border-bottom:none}
  .sri:hover{background:#f0f4ff}
  .sri-icon{font-size:.8rem;opacity:.3;flex-shrink:0}
  .sri-info{flex:1;min-width:0}
  .sri-title{font-size:.9rem;font-weight:600}
  .sri-kern{font-size:.75rem;color:#92400e;background:#fef3c7;border-radius:6px;padding:.15rem .4rem;margin-top:.2rem;display:inline-block}
  .sri-desc{font-size:.75rem;color:var(--muted);margin-top:.1rem;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
  .sri-tags{display:flex;gap:.3rem;flex-shrink:0}
  .no-results{padding:2rem;text-align:center;color:var(--muted);font-size:.9rem}

  /* meta hint */
  .klassen-filter{max-width:960px;margin:1.25rem auto 0;padding:.8rem 1.25rem;display:flex;flex-wrap:wrap;gap:.6rem;align-items:center;justify-content:space-between;background:#fff;border:2px solid var(--mathe);border-radius:14px;font-size:1.05rem;font-weight:700}
  .klassen-filter[hidden]{display:none}
  .klassen-filter a{display:inline-flex;align-items:center;min-height:44px;padding:.4rem 1rem;border-radius:10px;background:var(--mathe);color:#fff;text-decoration:none;font-size:1rem}
  @media(max-width:1000px){.klassen-filter{margin-left:1.25rem;margin-right:1.25rem}}
  .meta-hinweis{max-width:960px;margin:0 auto 1.5rem;padding:0 1.25rem;display:none}
  .meta-hinweis.visible{display:block}
  .meta-box{background:#fffbeb;border:1.5px solid #f59e0b;border-radius:14px;padding:1rem 1.25rem}
  .meta-box h3{font-size:.85rem;font-weight:700;color:#92400e;margin-bottom:.6rem}
  .meta-box ul{list-style:none;display:flex;flex-direction:column;gap:.35rem}
  .meta-box li{display:flex;align-items:center;gap:.6rem}
  .meta-box a{font-size:.83rem;font-weight:600;color:#1d4ed8;text-decoration:none}
  .meta-box .path{font-size:.7rem;color:var(--muted)}

  /* cards */
  .card-area{padding:1.5rem 1.25rem;max-width:960px;margin:0 auto}
  .card{display:none;background:var(--surface);border:1px solid var(--border);border-radius:20px;overflow:hidden;box-shadow:var(--shadow);animation:fadeIn .2s ease}
  .card.active{display:block}
  @keyframes fadeIn{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}
  .card[data-fach="mathe"]{border-top:4px solid var(--mathe)}
  .card[data-fach="bio"]{border-top:4px solid var(--bio)}
  .card[data-fach="kompass"]{border-top:4px solid var(--kompass)}
  .card[data-fach="sonst"]{border-top:4px solid var(--sonst)}
  .card-header{display:flex;align-items:center;gap:1rem;padding:1.1rem 1.5rem;border-bottom:1px solid var(--bl)}
  .card[data-fach="mathe"] .card-header{background:var(--ml)}
  .card[data-fach="bio"] .card-header{background:var(--biol)}
  .card[data-fach="kompass"] .card-header{background:var(--kl)}
  .card[data-fach="sonst"] .card-header{background:var(--sl)}
  .card-icon{font-size:1.5rem}
  .card-title{font-family:Georgia,'Times New Roman',serif;font-size:1.3rem;flex:1;font-weight:900}
  .card[data-fach="mathe"] .card-title{color:var(--mathe)}
  .card[data-fach="bio"] .card-title{color:var(--bio)}
  .card[data-fach="kompass"] .card-title{color:var(--kompass)}
  .card[data-fach="sonst"] .card-title{color:var(--sonst)}
  .card-meta{font-size:.7rem;color:var(--muted);background:#fff;padding:.2rem .6rem;border-radius:20px;border:1px solid var(--border);font-weight:600}

  /* klassen */
  .klasse-wrap{border-bottom:1px solid var(--bl)}
  .klasse-wrap:last-child{border-bottom:none}
  .klasse-btn{width:100%;display:flex;align-items:center;gap:.75rem;padding:.85rem 1.5rem;background:none;border:none;cursor:pointer;text-align:left;font-family:system-ui,-apple-system,'Segoe UI',Roboto,'Helvetica Neue',Arial,sans-serif;font-size:1rem;font-weight:700;color:var(--text);-webkit-tap-highlight-color:transparent;transition:background .12s;min-height:52px}
  .klasse-btn:hover{background:#f8fafd}
  .card[data-fach="mathe"] .klasse-btn:hover{background:var(--ml)}
  .card[data-fach="bio"] .klasse-btn:hover{background:var(--biol)}
  .klasse-label{flex:1}
  .klasse-count{font-size:.7rem;font-weight:600;color:#fff;padding:.15rem .5rem;border-radius:12px;background:#94a3b8}
  .card[data-fach="mathe"] .klasse-count{background:var(--mathe)}
  .card[data-fach="bio"] .klasse-count{background:var(--bio)}
  .card[data-fach="kompass"] .klasse-count{background:var(--kompass)}
  .card[data-fach="sonst"] .klasse-count{background:var(--sonst)}
  .klasse-arrow{font-size:.65rem;color:var(--muted);transition:transform .22s;margin-left:.3rem}
  .klasse-btn[aria-expanded="true"] .klasse-arrow{transform:rotate(180deg)}
  .klasse-panel{display:none;border-top:2px solid var(--bl)}
  .klasse-panel.open{display:block}

  /* themen kacheln */
  .themen-bereich{padding:.75rem 1rem 1rem;display:flex;flex-direction:column;gap:.6rem}
  .thema-block{background:var(--surface);border:1px solid var(--bl);border-radius:14px;overflow:hidden}
  .thema-header{display:flex;align-items:center;gap:.6rem;padding:.6rem 1rem;border-bottom:1px solid var(--bl)}
  .card[data-fach="mathe"] .thema-header{background:var(--ml)}
  .card[data-fach="bio"] .thema-header{background:var(--biol)}
  .thema-icon{font-size:1.1rem}
  .thema-title{font-weight:700;font-size:.9rem;flex:1}
  .card[data-fach="mathe"] .thema-title{color:var(--mathe)}
  .card[data-fach="bio"] .thema-title{color:var(--bio)}
  .thema-leer{font-size:.7rem;color:var(--muted);font-style:italic}
  .kachel-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(148px,1fr));gap:.5rem;padding:.6rem}
  .kachel{position:relative;background:#f8fafd;border:1px solid var(--bl);border-radius:10px;padding:.55rem .7rem;cursor:pointer;transition:background .12s,border-color .12s;-webkit-tap-highlight-color:transparent}
  .kachel:not(.kachel-leer):hover{background:var(--ml);border-color:#93c5fd}
  .kachel.open{background:var(--ml);border-color:#93c5fd;grid-column:1/-1}
  .kachel-leer{opacity:.4;cursor:default}
  .kachel-name{font-size:.82rem;font-weight:600;color:var(--text);margin-bottom:.35rem;line-height:1.3}
  .kachel-badges{display:flex;gap:.3rem;flex-wrap:wrap}
  .kbadge{font-size:.65rem;padding:.15rem .45rem;border-radius:20px;font-weight:600}
  .kbadge.ls{background:#dbeafe;color:#1d4ed8}
  .kbadge.ue{background:#ccfbf1;color:#0f766e}
  .kbadge.sfs{background:#e0e7ff;color:#3730a3}
  .kbadge.story{background:#fce7f3;color:#9d174d}
  .kbadge.lw{background:#ecfccb;color:#3f6212}
  .kbadge.sw{background:#e0e7ff;color:#3730a3}
  .kbadge.test{background:#fee2e2;color:#b91c1c}
  .kbadge.bonus{background:#ede9fe;color:#6d28d9}
  .kbadge.rbka{background:#fef2f2;color:#9f1239}
  .kbadge.rb{background:#fff7ed;color:#9a3412}
  .kbadge.leer{background:#f1f5f9;color:#94a3b8}
  .kbadge.lehrer{background:#fef3c7;color:#92400e;display:none}
  .kbadge.rbka{background:#fef3c7;color:#b45309}
  .kbadge.kavb{background:#dcfce7;color:#166534}
  body.lehrer-mode .kbadge.lehrer{display:inline-block}
  .kachel-links{margin-top:.5rem;border-top:1px solid var(--bl);padding-top:.5rem;display:flex;flex-direction:column;gap:.2rem;cursor:default}
  .kachel-links a{font-size:.78rem;color:var(--mathe);text-decoration:none;padding:.2rem .1rem;display:block}
  .kachel-links a:hover{text-decoration:underline}
  .card[data-fach="bio"] .kachel-links a{color:var(--bio)}

  /* ── Aufgeklappte Kachel: Spalten Lernseite / Übung / Wissenstest ── */
  .kt{display:flex;flex-direction:column;border:1px solid var(--bl);border-radius:8px;overflow:hidden;background:#fff}
  .kt-row{display:grid;grid-template-columns:repeat(var(--kt-cols,3),minmax(0,1fr));border-top:1px solid var(--bl)}
  .kt-row:first-child{border-top:none}
  .kt-row:not(.kt-head):hover{background:#f8fafd}
  .kt-cell{padding:.3rem .55rem;border-left:1px solid var(--bl);min-width:0;display:flex;flex-direction:column;gap:.1rem}
  .kt-cell:first-child{border-left:none}
  .kt-head .kt-cell{font-size:.64rem;text-transform:uppercase;letter-spacing:.1em;font-weight:700;padding:.4rem .55rem;border-bottom:2px solid}
  .kt-head .lernen{color:#1d4ed8;background:#eff6ff;border-bottom-color:#1d4ed8}
  .kt-head .uebung{color:#0f766e;background:#f0fdfa;border-bottom-color:#0f766e}
  .kt-head .test{color:#b91c1c;background:#fff1f2;border-bottom-color:#b91c1c}
  .kt-head .sonstig{color:#7c3aed;background:#f5f3ff;border-bottom-color:#7c3aed}
  .kt a{overflow-wrap:break-word;-webkit-hyphens:auto;hyphens:auto;line-height:1.3}
  .kt-leer{color:#cbd5e1;font-size:.8rem;padding:.2rem .1rem}
  /* Zeilen nur aus Lehrerseiten: nur im Lehrermodus */
  .kt-row.nur-lehrer{display:none}
  body.lehrer-mode .kt-row.nur-lehrer{display:grid}
  /* Sonstiges-Spalte, die nur Lehrerseiten enthält: für Schüler ausblenden */
  body:not(.lehrer-mode) .kt.sonst-lehrer{--kt-cols:3 !important}
  body:not(.lehrer-mode) .kt.sonst-lehrer .spalte-sonst{display:none}

  /* ── Tooltip / Long-Press Info ── */
  .kachel-tooltip{display:none;position:absolute;top:0;left:0;width:220px;max-width:60vw;padding:.5rem .65rem;background:#1e293b;color:#e2e8f0;border-radius:8px;font-size:.72rem;line-height:1.4;box-shadow:0 8px 24px rgba(15,23,42,.35);z-index:30}
  .kachel-tooltip .tt-typ{font-weight:700;color:#94a3b8;font-size:.65rem;text-transform:uppercase;letter-spacing:.08em;margin-bottom:.15rem}
  .kachel-tooltip .tt-desc{color:#cbd5e1}
  .kachel-tooltip .tt-kern{margin-top:.35rem;padding-top:.3rem;border-top:1px solid #334155;color:#e2e8f0}
  .kachel-tooltip .tt-kern-titel{font-weight:700;color:#fde68a;margin-bottom:.1rem}
  .kachel-tooltip .tt-kern b{color:#fde68a}
  .kachel-tooltip:has(.tt-kern){width:300px}
  .kachel-tooltip .tt-path{color:#475569;font-size:.62rem;margin-top:.2rem;word-break:break-all}
  .kachel.tooltip-open .kachel-tooltip{display:block}
  @media (hover:hover){.kachel-tooltip{pointer-events:none}}

  /* Long-press highlight */
  .kachel.pressing{outline:2px solid #f59e0b;outline-offset:2px}

  /* alt */
  .alt-wrap{border-top:2px dashed #cbd5e1}
  .alt-btn{width:100%;display:flex;align-items:center;gap:.75rem;padding:.75rem 1.5rem;background:#f8fafc;border:none;cursor:pointer;text-align:left;font-family:system-ui,-apple-system,'Segoe UI',Roboto,'Helvetica Neue',Arial,sans-serif;font-size:.8rem;font-weight:700;color:#64748b;text-transform:uppercase;letter-spacing:.1em;-webkit-tap-highlight-color:transparent;transition:background .12s;min-height:48px}
  .alt-btn:hover{background:#f1f5f9}
  .alt-arrow{font-size:.65rem;transition:transform .22s;margin-left:.3rem}
  .alt-btn[aria-expanded="true"] .alt-arrow{transform:rotate(180deg)}
  .alt-panel{display:none}
  .alt-panel.open{display:block}

  /* jgst (alte Struktur) */
  .jgst{border-bottom:1px solid var(--bl)}
  .jgst:last-child{border-bottom:none}
  .jgst-toggle{width:100%;display:flex;align-items:center;gap:.75rem;padding:.85rem 1.5rem;background:none;border:none;cursor:pointer;text-align:left;color:var(--text);font-family:system-ui,-apple-system,'Segoe UI',Roboto,'Helvetica Neue',Arial,sans-serif;font-size:.92rem;font-weight:700;-webkit-tap-highlight-color:transparent;transition:background .12s;min-height:48px}
  .jgst-toggle:hover{background:#f8fafd}
  .jgst-label{flex:1}
  .jgst-count{font-size:.7rem;font-weight:600;color:#fff;padding:.15rem .5rem;border-radius:12px;background:#94a3b8}
  .card[data-fach="mathe"] .jgst-count{background:var(--mathe)}
  .jgst-arrow{font-size:.65rem;color:var(--muted);transition:transform .22s;margin-left:.3rem}
  .jgst-toggle[aria-expanded="true"] .jgst-arrow{transform:rotate(180deg)}
  .jgst-panel{display:none;border-top:1px solid var(--bl);background:#f8fafd}
  .jgst-panel.open{display:block}

  /* cols */
  .col-grid{display:grid;grid-template-columns:repeat(3,1fr);align-items:start}
  .col-grid.c4{grid-template-columns:repeat(4,1fr)}
  .col-grid.c1{grid-template-columns:1fr}
  .col-group{border-right:1px solid var(--bl);min-width:0}
  .col-group:last-child{border-right:none}
  .col-head{padding:.5rem 1rem .45rem;font-size:.68rem;text-transform:uppercase;letter-spacing:.13em;font-weight:700;border-bottom:2px solid;display:flex;align-items:center;gap:.35rem}
  .col-head.lernen{color:#1d4ed8;background:#eff6ff;border-color:#1d4ed8}
  .col-head.uebung{color:#0f766e;background:#f0fdfa;border-color:#0f766e}
  .col-head.sonstig{color:#7c3aed;background:#f5f3ff;border-color:#7c3aed}
  .col-head.test{color:#b91c1c;background:#fff1f2;border-color:#b91c1c}
  .col-head.arbeit{color:#c2410c;background:#fff7ed;border-color:#c2410c}
  .col-head.ha{color:#854d0e;background:#fefce8;border-color:#854d0e}
  .links{display:flex;flex-direction:column}
  .link-row{display:flex;align-items:flex-start;gap:.55rem;padding:.6rem 1rem;text-decoration:none;color:var(--text);border-top:1px solid var(--bl);transition:background .1s;-webkit-tap-highlight-color:transparent;min-height:44px}
  .link-row:first-child{border-top:none}
  .link-row:hover{background:#e8f0fe}
  .link-icon{font-size:.72rem;opacity:.3;flex-shrink:0;margin-top:.18rem}
  .link-name{flex:1;font-size:.88rem;font-weight:600;color:var(--text);line-height:1.35}
  .link-row:hover .link-name{color:var(--mathe)}
  .empty-col{padding:.7rem 1rem;font-size:.78rem;font-style:italic;color:#94a3b8}
  .link-tag{font-size:.6rem;padding:.13rem .42rem;border-radius:20px;font-weight:700;text-transform:uppercase;letter-spacing:.05em;flex-shrink:0;margin-top:.18rem}
  .tag-arbeit{background:#ffedd5;color:#c2410c}
  .tag-entwurf{background:#f1f5f9;color:#475569}
  .tag-bonus{background:#ede9fe;color:#6d28d9}
  .tag-sfs{background:#e0e7ff;color:#3730a3}
  .tag-story{background:#fce7f3;color:#9d174d}
  .tag-lw{background:#ecfccb;color:#3f6212}
  .tag-sw{background:#e0e7ff;color:#3730a3}
  .tag-test{background:#fee2e2;color:#b91c1c}
  .tag-orga{background:#fef9c3;color:#854d0e}

  @media(max-width:600px){
    .col-grid,.col-grid.c4{grid-template-columns:1fr}
    .col-group{border-right:none;border-bottom:1px solid var(--bl)}
    .col-group:last-child{border-bottom:none}
    .kachel-grid{grid-template-columns:repeat(2,1fr)}
    /* Spalten bleiben, werden nur kompakter */
    .kachel.open{padding:.5rem .4rem}
    .kt-cell{padding:.25rem .3rem}
    .kt-head .kt-cell{font-size:.55rem;letter-spacing:.02em;padding:.35rem .3rem}
    .kt a{font-size:.7rem}
  }

  /* Dino */
  #dino{position:fixed;bottom:1.5rem;right:1.5rem;cursor:pointer;user-select:none;transition:transform .25s cubic-bezier(.34,1.56,.64,1);z-index:100;filter:drop-shadow(0 3px 6px rgba(0,0,0,.25))}
  #dino .dino-ikon{display:block;width:72px;height:72px;-webkit-user-drag:none}
  /* Dino hält die Fähnchen 🇩🇪/🇬🇧 wie in zweisprachigen Storys (Startseite zweisprachig, 11.12.2026) */
  #dino .dino-fahnen{position:absolute;left:0;top:0;width:72px;height:72px;overflow:visible;pointer-events:none}
  #dino:hover{transform:scale(1.12) rotate(-6deg)}
  #dino:active{transform:scale(.92) rotate(5deg)}
  body.lehrer-mode #dino{filter:drop-shadow(0 3px 12px rgba(245,158,11,.6))}
  #dino-tip{position:fixed;bottom:calc(1.5rem + 80px);right:1.5rem;background:#0f172a;color:#e2e8f0;font-family:system-ui,-apple-system,'Segoe UI',Roboto,'Helvetica Neue',Arial,sans-serif;font-size:.78rem;font-weight:600;padding:.45rem .9rem;border-radius:10px;white-space:nowrap;pointer-events:none;opacity:0;transform:translateY(6px);transition:opacity .2s,transform .2s}
  #dino-tip.visible{opacity:1;transform:translateY(0)}
  .spezial-links{display:flex;flex-wrap:wrap;gap:.5rem;margin:-.2rem 0 .7rem}
  .spezial-links a{display:inline-flex;align-items:center;min-height:44px;padding:.35rem .9rem;border-radius:22px;background:#1f3a1f;color:#e2e8f0;border:1.5px solid #22c55e;text-decoration:none;font-size:.9rem;font-weight:700}
  .spezial-links a:hover{background:#22c55e;color:#0f1f0f}
  .hub-footer{text-align:center;padding:1.5rem 1rem 0.5rem;margin-top:1rem}
  .hub-footer a{color:var(--muted);font-size:.85rem;font-weight:600;text-decoration:none;border-bottom:1px solid transparent;padding:.3rem .2rem;min-height:44px;display:inline-flex;align-items:center}
  .hub-footer a:hover{color:var(--text);border-bottom-color:var(--muted)}
  #dino-tip::after{content:'';position:absolute;top:100%;right:1.1rem;border:5px solid transparent;border-top-color:#0f172a}
</style>
</head>
<body>

<div class="topbar">
  <div class="topbar-inner">
    <h1>🦖 Dinos Lernwerkstatt <span>· <span data-sp="de">Materialübersicht</span><span data-sp="en">Learning materials</span></span>
      <span class="lehrer-badge" id="lehrerBadge"><span data-sp="de">👨‍🏫 Lehrermodus</span><span data-sp="en">👨‍🏫 Teacher mode</span></span>
      <span class="ts">aktualisiert 16.07.2026</span>
    </h1>
    <div class="spezial-links">
      <a href="https://szymczak75.github.io/Schule/adventskalender.html"><span data-sp="de">🎄 Adventskalender</span><span data-sp="en">🎄 Advent calendars</span></a>
      <a href="https://szymczak75.github.io/Schule/storys.html"><span data-sp="de">🗝️ Escape Rooms &amp; Storys</span><span data-sp="en">🗝️ Escape rooms &amp; stories</span></a>
      <a href="https://szymczak75.github.io/Schule/lernwelten.html"><span data-sp="de">⛺ Lernwelten</span><span data-sp="en">⛺ Learning worlds</span></a>
      <!--SPRACHKNOPF-->
    </div>
    <div class="tabs" id="tabBar"></div>
  </div>
</div>

<div class="search-bar" id="searchBar">
  <div class="search-row">
    <span style="font-size:1rem;opacity:.5">🔍</span>
    <input class="search-input" id="searchInput" type="search" placeholder="Schlagwort suchen…" oninput="doSearch()">
    <script>document.getElementById('searchInput').placeholder = SP('Schlagwort suchen…', 'Search for a keyword…');</script>
  </div>
  <div class="search-row" style="gap:.5rem;padding:.5rem .75rem;">
    <span style="font-size:.75rem;color:var(--muted);font-weight:600;white-space:nowrap;"><span data-sp="de">Fach:</span><span data-sp="en">Subject:</span></span>
    <div class="filter-group" id="filterFach">
      <button class="fach-filter-btn active" data-val=""><span data-sp="de">Alle</span><span data-sp="en">All</span></button>
      <button class="fach-filter-btn" data-val="mathe"><span data-sp="de">📐 Mathe</span><span data-sp="en">📐 Maths</span></button>
      <button class="fach-filter-btn" data-val="bio">🧬 Bio</button>
      <button class="fach-filter-btn" data-val="kompass">🧭 Kompass</button>
    </div>
    <span style="font-size:.75rem;color:var(--muted);font-weight:600;white-space:nowrap;margin-left:.5rem;"><span data-sp="de">Klasse:</span><span data-sp="en">Grade:</span></span>
    <div class="filter-group" id="filterKlasse">
      <button class="filter-btn active" data-val=""><span data-sp="de">Alle</span><span data-sp="en">All</span></button>
      <button class="filter-btn" data-val="5">5</button>
      <button class="filter-btn" data-val="6">6</button>
      <button class="filter-btn" data-val="7">7</button>
      <button class="filter-btn" data-val="8">8</button>
      <button class="filter-btn" data-val="9">9</button>
      <button class="filter-btn" data-val="10">10</button>
      <button class="filter-btn" data-val="EF">EF</button>
    </div>
    <span style="font-size:.75rem;color:var(--muted);font-weight:600;white-space:nowrap;margin-left:.5rem;"><span data-sp="de">Typ:</span><span data-sp="en">Type:</span></span>
    <div class="filter-group" id="filterTyp">
      <button class="filter-btn active" data-val=""><span data-sp="de">Alle</span><span data-sp="en">All</span></button>
      <button class="filter-btn" data-val="Lernseite"><span data-sp="de">Lernseite</span><span data-sp="en">Learning page</span></button>
      <button class="filter-btn" data-val="Übung"><span data-sp="de">Übung</span><span data-sp="en">Practice</span></button>
      <button class="filter-btn" data-val="Schritt für Schritt"><span data-sp="de">🪜 Schritt für Schritt</span><span data-sp="en">🪜 Step by step</span></button>
      <button class="filter-btn" data-val="Schreibwerkstatt"><span data-sp="de">✍️ Schreibwerkstatt</span><span data-sp="en">✍️ Writing workshop</span></button>
      <button class="filter-btn" data-val="Story">🗝️ Story</button>
      <button class="filter-btn" data-val="Test"><span data-sp="de">Test</span><span data-sp="en">Quiz</span></button>
      <button class="filter-btn" data-val="Bonus">Bonus</button>
    </div>
  </div>
  <div class="search-results" id="searchResults"></div>
</div>

<div class="klassen-filter" id="klassenFilter" hidden>
  <span id="klassenFilterText"></span>
  <a href="dino_hub.html"><span data-sp="de">Alles anzeigen</span><span data-sp="en">Show everything</span></a>
</div>

<div class="meta-hinweis" id="metaHinweis">
  <div class="meta-box">
    <h3><span data-sp="de">🛠️ Vorschlag: Metadaten ergänzen</span><span data-sp="en">🛠️ Suggestion: add metadata</span></h3>
    <ul id="metaList"></ul>
  </div>
</div>

"""

TPL_JS_HEAD = r"""<div id="dino" onclick="dinoClick()"><img class="dino-ikon" src="data:image/webp;base64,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" alt="Dino" width="72" height="72" draggable="false"><svg class="dino-fahnen" viewBox="0 0 72 72" aria-hidden="true" focusable="false"><defs><clipPath id="fahne-de"><path d="M-14,8 Q-9,5 -4,8 T6,8 V20 Q1,17 -4,20 T-14,20 z"/></clipPath><clipPath id="fahne-uk"><path d="M52,8 Q57,5 62,8 T72,8 V20 Q67,17 62,20 T52,20 z"/></clipPath></defs><path d="M13,41 L6,7" stroke="#6b4a1f" stroke-width="2" stroke-linecap="round"/><path d="M32,44 L52,7" stroke="#6b4a1f" stroke-width="2" stroke-linecap="round"/><g clip-path="url(#fahne-de)"><svg x="-14" y="5" width="20" height="16" viewBox="0 0 60 40" preserveAspectRatio="none"><rect width="60" height="13.4" fill="#000"/><rect y="13.3" width="60" height="13.4" fill="#dd0000"/><rect y="26.6" width="60" height="13.4" fill="#ffce00"/></svg></g><g clip-path="url(#fahne-uk)"><svg x="52" y="5" width="20" height="16" viewBox="0 0 60 40" preserveAspectRatio="none"><rect width="60" height="40" fill="#012169"/><path d="M0,0 L60,40 M60,0 L0,40" stroke="#fff" stroke-width="8"/><path d="M0,0 L60,40 M60,0 L0,40" stroke="#c8102e" stroke-width="3"/><path d="M30,0 V40 M0,20 H60" stroke="#fff" stroke-width="12"/><path d="M30,0 V40 M0,20 H60" stroke="#c8102e" stroke-width="7"/></svg></g><path d="M-14,8 Q-9,5 -4,8 T6,8 V20 Q1,17 -4,20 T-14,20 z M52,8 Q57,5 62,8 T72,8 V20 Q67,17 62,20 T52,20 z" fill="none" stroke="rgba(0,0,0,.4)" stroke-width=".8"/></svg></div>
<div id="dino-tip">Made by ASzym 🦖</div>

<script>
// ── Lehrermodus ──────────────────────────────────────────────────────────────
let dinoClicks = 0, dinoTimer;
function dinoClick() {
  dinoClicks++;
  clearTimeout(dinoTimer);
  dinoTimer = setTimeout(() => { dinoClicks = 0; }, 1200);
  if (dinoClicks >= 3) {
    dinoClicks = 0;
    toggleLehrerModus();
  }
  // Tip bei Einfachklick
  document.getElementById('dino-tip').classList.toggle('visible');
  setTimeout(() => document.getElementById('dino-tip').classList.remove('visible'), 1500);
}

function setLehrerModus(aktiv) {
  document.body.classList.toggle('lehrer-mode', aktiv);
  document.getElementById('lehrerBadge').classList.toggle('visible', aktiv);
  document.getElementById('dino-tip').textContent = aktiv ? SP('👨‍🏫 Lehrermodus aktiv!', '👨‍🏫 Teacher mode on!') : 'Made by ASzym 🦖';
}

function toggleLehrerModus() {
  const aktiv = !document.body.classList.contains('lehrer-mode');
  setLehrerModus(aktiv);
}

// URL-Parameter ?lehrer=1
const params = new URLSearchParams(window.location.search);
if (params.get('lehrer') === '1') setLehrerModus(true);
const fachParam = (params.get('fach') || 'alle').toLowerCase();
// ?start=bio – von der Navigationsleiste: zuerst den Reiter des Herkunftsfachs zeigen
const startParam = (params.get('start') || '').trim().toLowerCase();

// ── Klassen-Filter ?klasse=… (gesetzt von der Navigationsleiste der Seiten) ──
const order = ['mathe','bio','kompass','sonst'];
const klasseParam = (params.get('klasse') || '').trim().toUpperCase().replace('/', '_');
const istQ = k => k === 'Q1' || k === 'Q2' || k === 'Q1_Q2';
const passt = k => !!k && (k.toUpperCase() === klasseParam || (istQ(klasseParam) && istQ(k.toUpperCase())));
let filterFaecher = null;
if (klasseParam) {
  filterFaecher = [];
  order.forEach(f => {
    const card = document.getElementById('card-' + f);
    if (!card) return;
    let treffer = 0;
    card.querySelectorAll('.klasse-wrap').forEach(w => {
      let zeigen = passt(w.dataset.klasse);
      if (!zeigen) {
        const gute = [...w.querySelectorAll('.thema-block')].filter(b => passt(b.dataset.klasse));
        if (gute.length) {
          zeigen = true;
          w.querySelectorAll('.thema-block').forEach(b => { if (!gute.includes(b)) b.remove(); });
        }
      }
      if (zeigen) {
        treffer++;
        w.querySelector('.klasse-btn').setAttribute('aria-expanded', 'true');
        w.querySelector('.klasse-panel').classList.add('open');
      } else w.remove();
    });
    card.querySelectorAll('.alt-wrap').forEach(a => a.remove());
    if (treffer) filterFaecher.push(f);
  });
  const name = /^\d+$/.test(klasseParam) ? SP('Klasse ', 'grade ') + klasseParam : (istQ(klasseParam) ? 'Q1/Q2' : klasseParam);
  document.getElementById('klassenFilterText').textContent = filterFaecher.length
    ? SP('📚 Alles für ', '📚 Everything for ') + name
    : SP('🦖 Für ' + name + ' gibt es noch keine Seiten.', '🦖 There are no pages for ' + name + ' yet.');
  document.getElementById('klassenFilter').hidden = false;
}

// ── Tabs ─────────────────────────────────────────────────────────────────────
const allowed0 = fachParam === 'alle' ? order : fachParam.split(',').map(f=>f.trim()).filter(f=>order.includes(f));
const allowed = filterFaecher ? allowed0.filter(f => filterFaecher.includes(f)) : allowed0;
let suchFach = (fachParam !== 'alle' && allowed.length === 1) ? allowed[0] : '';

const tabBar = document.getElementById('tabBar');
const sb = document.createElement('button'); sb.className='tab-btn'; sb.dataset.fach='suche'; sb.textContent=SP('🔍 Suche','🔍 Search'); sb.onclick=()=>showCard('suche',sb); tabBar.appendChild(sb);
const labels = SPRACHE.en ? {mathe:'📐 Mathematics',bio:'🧬 Biology',kompass:'🧭 Kompass',sonst:'📁 Other'}
  : {mathe:'📐 Mathematik',bio:'🧬 Biologie',kompass:'🧭 Kompass',sonst:'📁 Sonstiges'};
const startFach = allowed.includes(startParam) ? startParam : allowed[0];
allowed.forEach((f,i)=>{const b=document.createElement('button');b.className='tab-btn'+(f===startFach?' active':'');b.dataset.fach=f;b.textContent=labels[f];b.onclick=()=>showCard(f,b);tabBar.appendChild(b);});
order.forEach(f=>{if(!allowed.includes(f)){const c=document.getElementById('card-'+f);if(c)c.remove();}});
const firstCard=document.getElementById('card-'+startFach);if(firstCard)firstCard.classList.add('active');

if(suchFach){document.querySelectorAll('#filterFach .fach-filter-btn').forEach(b=>{b.classList.toggle('active',b.dataset.val===suchFach);});}
let fF=suchFach,fK='',fT='';

function showCard(fach,btn){
  document.querySelectorAll('.card').forEach(c=>c.classList.remove('active'));
  document.querySelectorAll('.tab-btn').forEach(b=>b.classList.remove('active'));
  btn.classList.add('active');
  if(fach==='suche'){
    document.getElementById('searchBar').classList.add('visible');
    document.getElementById('cardArea').style.display='none';
    document.getElementById('searchInput').focus();
    showMetaHinweis();
  } else {
    document.getElementById('searchBar').classList.remove('visible');
    document.getElementById('metaHinweis').classList.remove('visible');
    document.getElementById('cardArea').style.display='';
    const c=document.getElementById('card-'+fach);if(c)c.classList.add('active');
    window.scrollTo({top:0,behavior:'smooth'});
  }
}

function toggleKlasse(btn){const p=btn.nextElementSibling;const open=p.classList.toggle('open');btn.setAttribute('aria-expanded',open);}
function toggleJgst(btn){const p=btn.nextElementSibling;const open=p.classList.toggle('open');btn.setAttribute('aria-expanded',open);}
function toggleAlt(btn){const p=btn.nextElementSibling;const open=p.classList.toggle('open');btn.setAttribute('aria-expanded',open);}
function toggleKachel(k, event){
  if(k.classList.contains('kachel-leer'))return;
  // Klick auf einen Link oder in die Spalten-Tabelle soll die Kachel NICHT schließen
  if(event && (event.target.closest('a') || event.target.closest('.kt'))) return;
  const l=k.querySelector('.kachel-links');if(!l)return;
  const open=l.style.display!=='none';
  l.style.display=open?'none':'flex';
  k.classList.toggle('open',!open);
  hideTooltip(k);
  // Aufgeklappte Kachel (volle Breite) ins Blickfeld holen
  if(!open) setTimeout(()=>k.scrollIntoView({block:'nearest',behavior:'smooth'}),30);
}

// ── Long-Press / Mouseover Info ─────────────────────────────────────────────
"""

TPL_JS_MID = r"""

const TYP_EN = {'Lernseite':'Learning page','Übung':'Practice','Schritt für Schritt':'Step by step','Test':'Quiz',
  'Rückblick KA':'Test review','Story':'Story','Lernwelt':'Learning world','Schreibwerkstatt':'Writing workshop','KA-Vorbereitung':'Test preparation',
  'Rückblick':'Review','Bonus':'Bonus','Lehrer':'Teacher','Datei':'File'};
const typText = t => SPRACHE.en ? (TYP_EN[t] || t) : t;
function getInfo(href){
  const file = href.split('/').pop();
  return META_INFO[file] || META_INFO[decodeURIComponent(file)] || null;
}

function showTooltip(kachel, href, link){
  // Remove old tooltip
  const old = kachel.querySelector('.kachel-tooltip');
  if(old) old.remove();
  const info = getInfo(href);
  const file = href.split('/').pop();
  const div = document.createElement('div');
  div.className = 'kachel-tooltip';
  const ttDesc = info ? (SPRACHE.en && info.desc_en ? info.desc_en : info.desc) : '';
  div.innerHTML = `<div class="tt-typ">${typText(info ? info.typ : 'Datei')}${SPRACHE.en && info && !info.desc_en ? ' · <span lang="de">Deutsch</span>' : ''}</div>
    ${info ? `<div class="tt-desc">${ttDesc}</div>` : ''}
    ${info && info.kern ? `<div class="tt-kern"><div class="tt-kern-titel">${SP('🧠 Kernkompetenzen','🧠 Core skills')}</div>${info.kern.map(([k,n])=>`<div><b>${k}</b> ${n}</div>`).join('')}</div>` : ''}
    <div class="tt-path">📄 ${file}</div>`;
  kachel.appendChild(div);
  kachel.classList.add('tooltip-open');
  // Unter dem Link anzeigen (Kachel ist aufgeklappt volle Breite);
  // reicht der Platz im Themenblock nicht, über dem Link.
  const kr = kachel.getBoundingClientRect();
  const lr = (link || kachel).getBoundingClientRect();
  const w = div.offsetWidth, h = div.offsetHeight;
  let left = lr.left - kr.left;
  left = Math.max(0, Math.min(left, kr.width - w));
  const block = kachel.closest('.thema-block') || kachel;
  const br = block.getBoundingClientRect();
  let top = lr.bottom - kr.top + 4;
  if(lr.bottom + 4 + h > br.bottom) top = lr.top - kr.top - h - 4;
  // Passt das Fenster weder unter noch über den Link in den Themenblock (lange
  // Kernkompetenz-Liste), wird es am Bildschirm ausgerichtet – sonst schneidet der
  // Themenblock (overflow:hidden) es ab.
  if(lr.bottom + 4 + h > br.bottom && lr.top - h - 4 < br.top){
    div.style.position = 'fixed';
    const vh = window.innerHeight, vw = window.innerWidth;
    let ft = (lr.bottom + 4 + h <= vh) ? lr.bottom + 4 : lr.top - h - 4;
    ft = Math.max(4, Math.min(ft, vh - h - 4));
    div.style.left = Math.max(4, Math.min(lr.left, vw - w - 4)) + 'px';
    div.style.top = ft + 'px';
    return;
  }
  div.style.left = left + 'px';
  div.style.top = top + 'px';
}

function hideTooltip(kachel){
  if(!kachel) return;
  kachel.classList.remove('tooltip-open');
  const t = kachel.querySelector('.kachel-tooltip');
  if(t) t.remove();
}

// Long-press für iPad
let pressTimer, pressTarget, pressHref;
document.addEventListener('pointerdown', e=>{
  const link = e.target.closest('.kachel-links a');
  if(!link) return;
  const kachel = link.closest('.kachel');
  if(!kachel) return;
  pressTarget = kachel;
  pressHref = link.getAttribute('href');
  kachel.classList.add('pressing');
  pressTimer = setTimeout(()=>{
    showTooltip(kachel, pressHref, link);
    kachel.classList.remove('pressing');
  }, 600);
}, {passive:true});

document.addEventListener('pointerup', e=>{
  clearTimeout(pressTimer);
  if(pressTarget) pressTarget.classList.remove('pressing');
}, {passive:true});

document.addEventListener('pointermove', e=>{
  clearTimeout(pressTimer);
  if(pressTarget) pressTarget.classList.remove('pressing');
}, {passive:true});

// Mouseover für Desktop
document.addEventListener('mouseover', e=>{
  const link = e.target.closest('.kachel-links a');
  if(!link) return;
  const kachel = link.closest('.kachel');
  if(!kachel) return;
  showTooltip(kachel, link.getAttribute('href'), link);
});

document.addEventListener('mouseout', e=>{
  const link = e.target.closest('.kachel-links a');
  if(!link) return;
  const related = e.relatedTarget;
  const kachel = link.closest('.kachel');
  if(!kachel) return;
  if(!related || !related.closest || !related.closest('.kachel-links a')) hideTooltip(kachel);
});

// Klick auf Tooltip schließt ihn
document.addEventListener('click', e=>{
  if(e.target.closest('.kachel-tooltip')){
    hideTooltip(e.target.closest('.kachel'));
  }
});

// ── Filter ───────────────────────────────────────────────────────────────────
document.querySelectorAll('#filterFach .fach-filter-btn').forEach(b=>b.addEventListener('click',()=>{document.querySelectorAll('#filterFach .fach-filter-btn').forEach(x=>x.classList.remove('active'));b.classList.add('active');fF=b.dataset.val;doSearch();}));
document.querySelectorAll('#filterKlasse .filter-btn').forEach(b=>b.addEventListener('click',()=>{document.querySelectorAll('#filterKlasse .filter-btn').forEach(x=>x.classList.remove('active'));b.classList.add('active');fK=b.dataset.val;doSearch();}));
document.querySelectorAll('#filterTyp .filter-btn').forEach(b=>b.addEventListener('click',()=>{document.querySelectorAll('#filterTyp .filter-btn').forEach(x=>x.classList.remove('active'));b.classList.add('active');fT=b.dataset.val;doSearch();}));

"""

TPL_JS_TAIL = r"""

function doSearch(){
  const q=document.getElementById('searchInput').value.trim().toLowerCase();
  const res=document.getElementById('searchResults');
  const hits=Object.entries(META).filter(([path,m])=>{
    if(fF&&m.fach!==fF)return false;
    if(fK&&m.kl!==fK)return false;
    if(fT&&m.typ!==fT)return false;
    if(!q)return true;
    return q.split(/\s+/).every(w=>(m.title+' '+(m.en||'')+' '+m.desc+' '+(m.desc_en||'')+' '+m.kw+' '+(m.kern||'')).toLowerCase().includes(w));
  });
  if(!q&&!fF&&!fK&&!fT){res.innerHTML='';return;}
  if(!hits.length){res.innerHTML='<div class="no-results">'+SP('🦖 Keine Ergebnisse gefunden','🦖 No results found')+'</div>';return;}
  const tagMap={'Lernseite':'tag-lernen','Übung':'tag-uebung','Schritt für Schritt':'tag-sfs','Story':'tag-story','Lernwelt':'tag-lw','Schreibwerkstatt':'tag-sw','Test':'tag-test','Bonus':'tag-bonus'};
  const emoji={mathe:'📐',bio:'🧬',kompass:'🧭'};
  res.innerHTML=hits.map(([path,m])=>`<a class="sri" href="${path}" target="_blank" rel="noopener"><span class="sri-icon">${emoji[m.fach]||'📄'}</span><div class="sri-info"><div class="sri-title${SPRACHE.en&&!m.en?' nur-de':''}">${SPRACHE.en&&m.en?m.en:m.title}</div><div class="sri-desc">${SPRACHE.en&&m.desc_en?m.desc_en:m.desc}</div>${m.kern?`<div class="sri-kern">🧠 ${m.kern}</div>`:''}</div><div class="sri-tags"><span class="link-tag ${tagMap[m.typ]||''}">${typText(m.typ)}</span><span style="font-size:.6rem;padding:.13rem .42rem;border-radius:20px;font-weight:700;background:#f1f5f9;color:#475569">${SP('Kl. ','Gr. ')}${m.kl}</span></div></a>`).join('');
}

function showMetaHinweis(){
  const keys=Object.keys(META).sort(()=>Math.random()-.5).slice(0,2);
  document.getElementById('metaList').innerHTML=keys.map(p=>{const m=META[p];return`<li><a href="${p}" target="_blank">${m.title}</a><span class="path"> ${p}</span></li>`;}).join('');
  document.getElementById('metaHinweis').classList.add('visible');
}

// ?suche=… (z. B. von der 404-Seite): Suche öffnen und Begriff eintragen
const suchParam = params.get('suche');
if (suchParam !== null) {
  showCard('suche', sb);
  const si = document.getElementById('searchInput');
  si.value = suchParam.trim();
  doSearch();
  si.focus();
}

// Swipe
let tx=0;
document.addEventListener('touchstart',e=>{tx=e.touches[0].clientX;},{passive:true});
document.addEventListener('touchend',e=>{
  const dx=e.changedTouches[0].clientX-tx;if(Math.abs(dx)<60)return;
  const cur=document.querySelector('.card.active')?.dataset.fach;if(!cur)return;
  const i=allowed.indexOf(cur);const n=dx<0?Math.min(i+1,allowed.length-1):Math.max(i-1,0);
  if(n!==i){const b=document.querySelector(`.tab-btn[data-fach="${allowed[n]}"]`);if(b)showCard(allowed[n],b);}
},{passive:true});
</script>
<footer class="hub-footer">
  <a href="https://szymczak75.github.io/Schule/impressum.html"><span data-sp="de">Impressum &amp; Datenschutz</span><span data-sp="en">Legal notice &amp; privacy (in German)</span></a>
</footer>
</body>
</html>
"""

# ──────────────────────────────────────────────────────────────────────────────
#  404-Seite („Seite nicht gefunden")
#  GitHub Pages zeigt /404.html automatisch bei jeder falschen Adresse. Die Seite
#  zerlegt die falsche Adresse in Suchwörter, vergleicht sie tippfehlertolerant
#  mit allen gelisteten Seiten (ohne intern/ und ohne Lehrer-Seiten) und schlägt
#  die besten Treffer vor. Der Knopf führt zur Suche der Startseite (?suche=…).
#  Wird bei jedem Lauf neu erzeugt – nie von Hand ändern.
# ──────────────────────────────────────────────────────────────────────────────

# ──────────────────────────────────────────────────────────────────────────────
#  Übersichten: Storys (storys.html) und Adventskalender (adventskalender.html)
# ──────────────────────────────────────────────────────────────────────────────

SPIELE_FACH = OrderedDict([
    ("mathe", "📐 Mathematik"), ("deutsch", "📝 Deutsch"), ("englisch", "🇬🇧 Englisch"),
    ("bio", "🧬 Biologie"), ("geschichte", "🏺 Geschichte"), ("kompass", "🧭 Kompass"),
])
SPIELE_FACH_EN = {"mathe": "📐 Mathematics", "deutsch": "📝 German", "englisch": "🇬🇧 English",
                  "bio": "🧬 Biology", "geschichte": "🏺 History", "kompass": "🧭 Kompass",
                  "physik": "📁 Physics", "chemie": "📁 Chemistry"}


def spiele_fach_label(fach):
    return SPIELE_FACH.get(fach, "📁 " + (fach.capitalize() if fach else "Sonstiges"))


def spiele_fach_label_en(fach):
    return SPIELE_FACH_EN.get(fach, "📁 " + (fach.capitalize() if fach else "Other"))


def spiele_fach_html(fach):
    return zw(spiele_fach_label(fach), spiele_fach_label_en(fach))


def spiele_fach_sortkey(fach):
    keys = list(SPIELE_FACH)
    return (keys.index(fach), "") if fach in keys else (len(keys), fach)


def spiele_klasse_sortkey(kl):
    """1 … 13 numerisch, dann EF, Q1, Q2, Q1/Q2, dann alles andere (z. B. DaZ)."""
    kl = (kl or "").strip()
    if kl.isdigit():
        return (0, int(kl), "")
    order = {"EF": 1, "Q1": 2, "Q2": 3, "Q1_Q2": 4, "Q1/Q2": 4}
    if kl in order:
        return (1, order[kl], "")
    return (2, 0, kl.lower())


def spiele_klasse_label(kl):
    kl = (kl or "").strip()
    if kl.isdigit():
        return f"Klasse {kl}"
    if kl == "Q1_Q2":
        return "Q1/Q2"
    return kl or "ohne Jahrgangsstufe"


def spiele_klasse_html(kl):
    kl2 = (kl or "").strip()
    en = f"Grade {kl2}" if kl2.isdigit() else ("" if kl2 else "no year group")
    return zw(spiele_klasse_label(kl), en)


def ist_adventskalender(rel, info):
    return (info.get("oberthema", "").strip().lower() == "adventskalender"
            or os.path.basename(rel).lower().startswith("adventskalender"))


def spiele_art(rel, info):
    if ist_adventskalender(rel, info):
        return "🎄 Adventskalender"
    t = (rel + " " + info.get("thema", "") + " " + info.get("title", "")).lower()
    if "escape" in t:
        return "🗝️ Escape Room"
    return "📜 Story"


SPIELE_ART_EN = {"🎄 Adventskalender": "🎄 Advent calendar", "🗝️ Escape Room": "🗝️ Escape room"}


def voraus_html(voraus):
    if voraus:
        # zugeklappt; Kernkompetenzen werden hier bewusst nicht gezeigt (zu viel Platz)
        return (f'  <details class="sp-box voraus"><summary>{zw("🧩 Das wird gebraucht", "🧩 What you need")} '
                f'<span class="sp-anzahl">({len(voraus)})</span></summary><ul>'
                + "".join(f"<li>{esc(v)}</li>" for v in voraus) + '</ul></details>')
    return ('  <p class="sp-leer">' + zw("Noch keine Angaben, was gebraucht wird.",
                                         "No information yet on what you need.") + '</p>')


def karten_kopf(rel, info, titel, tags_html):
    en = info.get("titel_en", "")
    nd = "" if en else ' class="nur-de"'
    teile = [
        '  <div class="sp-kopf">'
        f'<h3><a href="{esc(rel)}"{nd} target="_blank" rel="noopener">{zw(titel, en)}</a></h3>'
        f'<button type="button" class="sp-qr" data-url="{esc(SEITEN_BASIS + rel)}" data-titel="{esc(titel)}" '
        f'aria-label="QR {esc(titel)}">QR</button></div>',
        '  <div class="sp-tags">' + "".join(f'<span>{t}</span>' for t in tags_html) + '</div>',
    ]
    if info.get("description"):
        teile.append(f'  <p class="sp-desc">{zw(info["description"], info.get("description_en", ""))}</p>')
    return teile


def advent_jahr(full, info):
    """<meta name="jahr">, sonst das Jahr aus STORY.zeitraum.von, sonst ''."""
    j = (info.get("jahr") or "").strip()
    if re.fullmatch(r"\d{4}", j):
        return j
    try:
        with open(full, encoding="utf-8", errors="ignore") as f:
            mm = re.search(r"zeitraum\s*:\s*\{\s*von\s*:\s*['\"](\d{4})-", f.read())
        if mm:
            return mm.group(1)
    except OSError:
        pass
    return ""


def voraus_liste(info):
    roh = (info.get("voraussetzungen") or "").strip()
    if not roh or "ANPASSEN" in roh:
        return []
    return [x.strip() for x in roh.split(";") if x.strip()]


def lade_qr_encoder(root):
    """Holt function dinoQr(…) aus baustein_navigation.html (eine Quelle, kein Nachbau)."""
    pfad = os.path.join(root, "_wartung", "allgemein", "baustein_navigation.html")
    try:
        with open(pfad, encoding="utf-8") as fh:
            t = fh.read()
    except OSError:
        return ""
    a = t.find("function dinoQr(")
    if a < 0:
        return ""
    tiefe, i = 0, t.find("{", a)
    while i < len(t):
        if t[i] == "{":
            tiefe += 1
        elif t[i] == "}":
            tiefe -= 1
            if tiefe == 0:
                return t[a:i + 1]
        i += 1
    return ""


SEITEN_BASIS = "https://szymczak75.github.io/Schule/"


def spiele_karte(rel, info, mit_jahr=""):
    titel = info.get("anzeigename") or info.get("title") or prettify(os.path.basename(rel))
    art = spiele_art(rel, info)
    tags = [zw(art, SPIELE_ART_EN.get(art)), spiele_fach_html(info.get("fach", "")),
            spiele_klasse_html(info.get("klasse", ""))]
    if mit_jahr:
        tags.append(esc("📅 " + mit_jahr))
    teile = ['<article class="sp-karte">'] + karten_kopf(rel, info, titel, tags)
    teile.append(voraus_html(voraus_liste(info)))
    teile.append('</article>')
    return "\n".join(teile)


def spiele_seite(titel, untertitel, abschnitte, heute, anzahl, qr_js="", datei=""):
    """abschnitte: [(Überschrift, [(Unterüberschrift | '', [karten_html])])];
    titel und untertitel sind Paare (deutsch, englisch), Überschriften schon fertiges HTML."""
    body = []
    for h2, gruppen in abschnitte:
        body.append(f'<section class="sp-abschnitt"><h2>{h2}</h2>')
        for h3, karten in gruppen:
            if h3:
                body.append(f'<div class="sp-gruppe"><div class="sp-gruppe-titel">{h3}</div>')
            body.append('<div class="sp-grid">\n' + "\n".join(karten) + '\n</div>')
            if h3:
                body.append('</div>')
        body.append('</section>')
    if not abschnitte:
        body.append('<p class="sp-leer">' + zw("Noch keine Seiten vorhanden.", "No pages yet.") + '</p>')
    return mit_sprache(TPL_SPIELE
            .replace("__SEITENURL__", esc(SEITEN_BASIS + datei))
            .replace("<h1>__TITEL__</h1>", "<h1>" + zw(*titel) + "</h1>")
            .replace("__TITEL__", esc(titel[0]))
            .replace("__TITELEN__", esc(titel[1]))
            .replace("__UNTERTITEL__", zw(*untertitel))
            .replace("__STAND__", zw(f"aktualisiert {heute} · {anzahl} Seiten", f"updated {heute} · {anzahl} pages"))
            .replace("<!--SPRACHKNOPF-->", sprach_knopf())
            .replace("__INHALT__", "\n".join(body))
            .replace("/*__QR__*/", qr_js or "function dinoQr(){ return null; }"))


def build_spiele_uebersichten(root, files, metas, heute):
    qr_js = lade_qr_encoder(root)
    storys = [(rel, full) for rel, fn, full in files
              if metas[rel].get("typ") == "Story" and not rel.lower().startswith("intern/")
              # <meta name="uebersicht" content="nein">: nicht auf storys.html/adventskalender.html
              and metas[rel].get("uebersicht", "").strip().lower() not in ("nein", "aus")]

    full_von = dict(storys)
    # storys.html: Klasse → Fach
    nach_klasse = defaultdict(lambda: defaultdict(list))
    for rel, full in storys:
        info = metas[rel]
        nach_klasse[info.get("klasse", "")][info.get("fach", "")].append(rel)
    abschnitte = []
    for kl in sorted(nach_klasse, key=spiele_klasse_sortkey):
        gruppen = []
        for fach in sorted(nach_klasse[kl], key=spiele_fach_sortkey):
            # Adventskalender zuerst, neuestes Jahr oben, mit Jahr auf der Kachel (seit 08.12.2026)
            aj = {r: (advent_jahr(full_von[r], metas[r]) if ist_adventskalender(r, metas[r]) else "")
                  for r in nach_klasse[kl][fach]}
            rels = sorted(nach_klasse[kl][fach],
                          key=lambda r: (not ist_adventskalender(r, metas[r]),
                                         -int(aj[r]) if aj[r] else 0, link_title(metas[r], r).lower()))
            gruppen.append((spiele_fach_html(fach), [spiele_karte(r, metas[r], aj[r]) for r in rels]))
        abschnitte.append((spiele_klasse_html(kl), gruppen))
    with open(os.path.join(root, "storys.html"), "w", encoding="utf-8") as f:
        f.write(spiele_seite(("🗝️ Escape Rooms & Storys", "🗝️ Escape rooms & stories"),
                             ("Alle Escape Rooms, Adventskalender und Mitmach-Geschichten – nach Jahrgang und Fach",
                              "All escape rooms, advent calendars and interactive stories – by year group and subject"),
                             abschnitte, heute, len(storys), qr_js, "storys.html"))

    # adventskalender.html: Jahr (neuestes oben) → Klasse 5 → 10
    advent = [(rel, full) for rel, full in storys if ist_adventskalender(rel, metas[rel])]
    nach_jahr = defaultdict(list)
    jahr_von = {}
    for rel, full in advent:
        j = advent_jahr(full, metas[rel])
        jahr_von[rel] = j
        nach_jahr[j].append(rel)
    abschnitte = []
    for j in sorted(nach_jahr, key=lambda x: int(x) if x else -1, reverse=True):
        rels = sorted(nach_jahr[j], key=lambda r: (spiele_klasse_sortkey(metas[r].get("klasse", "")),
                                                     spiele_fach_sortkey(metas[r].get("fach", ""))))
        abschnitte.append((esc(f"🎄 Advent {j}") if j else zw("🎄 ohne Jahresangabe", "🎄 without a year"),
                           [("", [spiele_karte(r, metas[r], j) for r in rels])]))
    with open(os.path.join(root, "adventskalender.html"), "w", encoding="utf-8") as f:
        f.write(spiele_seite(("🎄 Adventskalender", "🎄 Advent calendars"),
                             ("Alle Adventskalender – das neueste Jahr oben, darin nach Jahrgang",
                              "All advent calendars – newest year at the top, then by year group"),
                             abschnitte, heute, len(advent), qr_js, "adventskalender.html"))
    return len(storys), len(advent)

# ──────────────────────────────────────────────────────────────────────────────
#  Übersicht Lernwelten (lernwelten.html, seit 11.12.2026, TEIL 2.14)
# ──────────────────────────────────────────────────────────────────────────────

def _klammer_block(t, start):
    """Text von der ersten Klammer ab start bis zur passenden schließenden ({…} oder […])."""
    a = min([i for i in (t.find("{", start), t.find("[", start)) if i >= 0], default=-1)
    if a < 0:
        return ""
    auf, zu = t[a], "}" if t[a] == "{" else "]"
    tiefe, i, q = 0, a, None
    while i < len(t):
        c = t[i]
        if q:
            if c == "\\":
                i += 1
            elif c == q:
                q = None
        elif c in "'\"":
            q = c
        elif c == auf:
            tiefe += 1
        elif c == zu:
            tiefe -= 1
            if tiefe == 0:
                return t[a:i + 1]
        i += 1
    return ""


def _js_feld(block, name):
    mm = re.search(r"\b" + name + r"\s*:\s*'((?:[^'\\]|\\.)*)'", block)
    return mm.group(1).replace("\\'", "'") if mm else ""


def _js_liste(block, name):
    mm = re.search(r"\b" + name + r"\s*:\s*\[([^\]]*)\]", block)
    return re.findall(r"'([^']+)'", mm.group(1)) if mm else []


def _js_objekte(welt, name):
    """Einträge der Liste WELT.<name> als Textblöcke {…}."""
    mm = re.search(r"\b" + name + r"\s*:\s*\[", welt)
    if not mm:
        return []
    liste = _klammer_block(welt, mm.end() - 1)
    return re.findall(r"\{[^{}]*\}", liste)


# Lernwelt-Engine v2.3.1 (seit 18.12.2026, TEIL 2.14): WELT.szenario = 'burg' oder { vorlage:'burg', woerter:{ bereiche:… }, … }
# Gleich wie SZENARIEN in _wartung/story_lernwelt/baustein_lernwelt.html der Werkstatt; ohne Angabe: expedition.
LW_GEGENDEN = {                       # wie die Bereiche im Szenario heißen (woerter.bereiche)
    "expedition": ("Gegenden", "areas"),
    "inselstamm": ("Inseln", "islands"),
    "burg": ("Räume", "rooms"),
    "sonnensystem": ("Planeten", "planets"),
    "urwaldvoegel": ("Reviere", "territories"),
}
LW_ORTE = {                           # die vier Orte der Vorlage (icon, Name) – für Orte in WELT.orte ohne icon/name
    "expedition": {"training": ("🏋️", "Trainingslager"), "atelier": ("🎨", "Atelier"), "experten": ("💎", "Expertenhöhle"), "gipfel": ("🏔️", "Gipfel")},
    "inselstamm": {"training": ("🏖️", "Übungsstrand"), "atelier": ("🪵", "Schnitzhütte"), "experten": ("🪸", "Korallenriff"), "gipfel": ("🌋", "Vulkan")},
    "burg": {"training": ("🎯", "Übungshof"), "atelier": ("🎨", "Malerstube"), "experten": ("💎", "Schatzkammer"), "gipfel": ("🚩", "Turmspitze")},
    "sonnensystem": {"training": ("🕹️", "Flugsimulator"), "atelier": ("✨", "Sternenwerkstatt"), "experten": ("🌑", "Asteroidengürtel"), "gipfel": ("🌟", "Leitstern")},
    "urwaldvoegel": {"training": ("🪽", "Flugschule"), "atelier": ("🪺", "Nestbau-Werkstatt"), "experten": ("🦉", "Eulenhöhle"), "gipfel": ("☀️", "Wipfel des Urwaldriesen")},
}


def lw_szenario(welt):
    """(Vorlage, (Bereiche de, en), {ort: (icon, name)}) aus WELT.szenario – Text oder Objekt mit Abweichungen."""
    m = re.search(r"\bszenario\s*:\s*(['{])", welt)
    vorlage, ab = "expedition", ""
    if m and m.group(1) == "'":
        vorlage = _js_feld(welt, "szenario")
    elif m:
        ab = _klammer_block(welt, m.start(1))
        vorlage = _js_feld(ab, "vorlage") or "expedition"
    if vorlage not in LW_GEGENDEN:
        vorlage = "expedition"
    de, en = LW_GEGENDEN[vorlage]
    orte = {k: list(v) for k, v in LW_ORTE[vorlage].items()}
    if ab:
        wm = re.search(r"\bwoerter\s*:\s*\{", ab)
        w = _klammer_block(ab, wm.end() - 1) if wm else ""
        bm = re.search(r"\bbereiche\s*:\s*(?:\[\s*'((?:[^'\\]|\\.)*)'\s*,\s*'((?:[^'\\]|\\.)*)'\s*\]|'((?:[^'\\]|\\.)*)')", w)
        if bm:
            de, en = (bm.group(1), bm.group(2)) if bm.group(1) is not None else (bm.group(3), bm.group(3))
        om = re.search(r"\borte\s*:\s*\{", ab)
        ob = _klammer_block(ab, om.end() - 1) if om else ""
        for k in orte:
            km = re.search(r"\b" + k + r"\s*:\s*\{", ob)
            if km:
                kb = _klammer_block(ob, km.end() - 1)
                ic = _js_feld(kb, "icon")
                nm = re.search(r"\bname\s*:\s*(?:\[\s*)?'((?:[^'\\]|\\.)*)'", kb)
                orte[k] = [ic or orte[k][0], nm.group(1) if nm else orte[k][1]]
    return vorlage, (de, en), orte


def lies_lernwelt(full):
    """Liest aus dem Basislager den Datenblock WELT und aus den Gegend-Seiten die Stufen-Titel.
    Ergebnis: {"gegenden": [(icon, name, [(stufe, inhalt, art)])], "orte": [(icon, name, text)],
               "szenario": Vorlage, "bereiche": (de, en)} – Orte: (icon, name, text, id);
    art: "" = Pflicht, "wahl" = aus der Gruppe in WELT.wahlpflicht zählt eine, "frei" = freiwillig"""
    try:
        with open(full, encoding="utf-8", errors="ignore") as f:
            t = f.read()
    except OSError:
        return None
    a = t.find("var WELT")
    welt = _klammer_block(t, a) if a >= 0 else ""
    if not welt:
        return None
    nb = re.search(r"\bnamen\s*:\s*\{", welt)
    namen = dict(re.findall(r"'([A-Z0-9-]+)'\s*:\s*'([^']*)'", _klammer_block(welt, nb.end() - 1))) if nb else {}
    pflicht = set(_js_liste(welt, "pflicht"))
    wm = re.search(r"\bwahlpflicht\s*:\s*\[", welt)             # Lernwelt-Engine v2.10: [['AN-FA', 'AN-FB'], …]
    wahl = set(re.findall(r"'([^']+)'", _klammer_block(welt, wm.end() - 1))) if wm else set()
    def ist_pflicht(sid):
        if pflicht:
            return sid in pflicht
        return re.search(r"-(G|F|FA|FB)$", sid) is not None
    ordner = os.path.dirname(full)
    titel_cache = {}
    def stufen_titel(seite):
        """{Stufe: Titel} aus var GEGEND der Gegend-Seite (id, tab, titel am Anfang jeder Stufe)."""
        if seite in titel_cache:
            return titel_cache[seite]
        d = {}
        try:
            with open(os.path.join(ordner, seite), encoding="utf-8", errors="ignore") as f:
                g = f.read()
            for sid, tit in re.findall(r"\{\s*id\s*:\s*'([A-Z0-9]+-[A-Z0-9]+)'\s*,\s*tab\s*:\s*'[^']*'\s*,\s*titel\s*:\s*'([^']*)'", g):
                d.setdefault(sid, tit)
        except OSError:
            pass
        titel_cache[seite] = d
        return d
    def stufe(sid, seite):
        tit = stufen_titel(seite).get(sid, "") if seite else ""
        tit = re.sub(r"^[^\wÄÖÜäöü(]+", "", tit).strip()          # Emoji vorne weg
        if ": " in tit:
            stufe_txt, inhalt = tit.split(": ", 1)
        else:
            stufe_txt, inhalt = "", tit
        if not inhalt:                                            # Ersatz: WELT.namen „Gegend · Stufe“
            inhalt = namen.get(sid, sid).split(" · ", 1)[-1]
        art = "wahl" if sid in wahl else "" if ist_pflicht(sid) or "freiwillig" in stufe_txt.lower() else "frei"
        return (stufe_txt, inhalt, art)
    gegenden = []
    for g in _js_objekte(welt, "gegenden"):
        seite = _js_feld(g, "seite")
        gegenden.append((_js_feld(g, "icon"), _js_feld(g, "name"),
                         [stufe(s, seite) for s in _js_liste(g, "stufen")]))
    vorlage, bereiche, vorlage_orte = lw_szenario(welt)
    orte = []
    for o in _js_objekte(welt, "orte"):
        oid = _js_feld(o, "id")
        ic, nm = vorlage_orte.get(oid, ("", ""))
        orte.append((_js_feld(o, "icon") or ic, _js_feld(o, "name") or nm, _js_feld(o, "text"), oid))
    # Stufen der Expertenhöhle (z. B. EX-PARKETT) mit Titeln von der Expertenseite
    ex = [o for o in _js_objekte(welt, "orte") if _js_feld(o, "id") == "experten"]
    ex_stufen = []
    if ex:
        seite = _js_feld(ex[0], "seite")
        ex_stufen = [stufe(s, seite)[1] for s in namen if s.startswith("EX-")]
    return {"gegenden": gegenden, "orte": orte, "experten": ex_stufen, "szenario": vorlage, "bereiche": bereiche}


def lernwelt_karte(rel, full, info):
    titel = info.get("anzeigename") or info.get("title") or prettify(os.path.basename(rel))
    tags = [zw("⛺ Lernwelt", "⛺ Learning world"), spiele_fach_html(info.get("fach", "")),
            spiele_klasse_html(info.get("klasse", ""))]
    if info.get("umfang"):
        tags.append(esc("⏱️ " + info["umfang"]))
    teile = ['<article class="sp-karte lw">'] + karten_kopf(rel, info, titel, tags)
    kern = kern_liste(info)
    if kern:
        teile.append('  <p class="sp-kern">' + zw('🎯 Kernkompetenzen:', '🎯 Core skills:') + ' '
                     + esc(" · ".join((k + " " + n).strip() for k, n in kern)) + '</p>')
    welt = lies_lernwelt(full)
    if welt and welt["gegenden"]:
        n_st = sum(len(s) for _, _, s in welt["gegenden"])
        n_g = len(welt["gegenden"])
        wort_de, wort_en = welt["bereiche"]
        h = ['  <details class="sp-box inhalt"><summary>' + zw("🗺️ Das wird erarbeitet", "🗺️ What you will learn") + ' '
             '<span class="sp-anzahl">(' + zw(f"{n_g} {wort_de}, {n_st} Stufen", f"{n_g} {wort_en}, {n_st} levels") + ')</span></summary>']
        for icon, name, stufen in welt["gegenden"]:
            h.append(f'<div class="lw-gegend">{esc((icon + " " + name).strip())}</div><ul>')
            for st, inhalt, art in stufen:
                h.append('<li>' + (f'<span class="lw-stufe">{esc(st)}:</span> ' if st else '') + esc(inhalt)
                         + ('<span class="lw-frei">' + (zw('eine davon ist Pflicht', 'one of these is required') if art == "wahl"
                                                        else zw('freiwillig', 'optional')) + '</span>' if art else '') + '</li>')
            h.append('</ul>')
        if welt["orte"]:
            h.append('<div class="lw-gegend">' + zw('🧭 Weitere Orte', '🧭 More places') + '</div><ul>')
            for icon, name, text, oid in welt["orte"]:
                zusatz = text
                if oid == "experten" and welt["experten"]:
                    zusatz = ", ".join(welt["experten"]) + " (freiwillig)"
                h.append(f'<li><span class="lw-stufe">{esc((icon + " " + name).strip())}:</span> {esc(zusatz)}</li>')
            h.append('</ul>')
        h.append('</details>')
        teile.append("".join(h))
    else:
        teile.append('  <p class="sp-leer">' + zw('Inhalte der Lernwelt nicht lesbar (Datenblock WELT fehlt).',
                                                  'Contents of this learning world cannot be read.') + '</p>')
    teile.append(voraus_html(voraus_liste(info)))
    teile.append('</article>')
    return "\n".join(teile)


def build_lernwelten_uebersicht(root, files, metas, heute):
    qr_js = lade_qr_encoder(root)
    welten = [(rel, full) for rel, fn, full in files
              if metas[rel].get("typ") == "Lernwelt" and not rel.lower().startswith("intern/")
              and metas[rel].get("uebersicht", "").strip().lower() not in ("nein", "aus")]
    full_von = dict(welten)
    nach_klasse = defaultdict(lambda: defaultdict(list))
    for rel, full in welten:
        info = metas[rel]
        nach_klasse[info.get("klasse", "")][info.get("fach", "")].append(rel)
    abschnitte = []
    for kl in sorted(nach_klasse, key=spiele_klasse_sortkey):
        gruppen = []
        for fach in sorted(nach_klasse[kl], key=spiele_fach_sortkey):
            rels = sorted(nach_klasse[kl][fach], key=lambda r: link_title(metas[r], r).lower())
            gruppen.append((spiele_fach_html(fach), [lernwelt_karte(r, full_von[r], metas[r]) for r in rels]))
        abschnitte.append((spiele_klasse_html(kl), gruppen))
    with open(os.path.join(root, "lernwelten.html"), "w", encoding="utf-8") as f:
        f.write(spiele_seite(("⛺ Lernwelten", "⛺ Learning worlds"),
                             ("Alle Lernwelten – ein Thema als Abenteuer über mehrere Doppelstunden, nach Jahrgang und Fach",
                              "All learning worlds – one topic as an adventure over several double lessons, by year group and subject"),
                             abschnitte, heute, len(welten), qr_js, "lernwelten.html"))
    return len(welten)


TPL_SPIELE = r"""<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="UTF-8">
<meta name="hubignore" content="Übersicht, erzeugt von build_hub.py – nicht von Hand ändern">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>__TITEL__ – Dinos Lernwerkstatt</title>
<meta name="titel-en" content="__TITELEN__ – Dinos Lernwerkstatt">
<style>
  :root{--bg:#f0f2f8;--surface:#fff;--border:#d4daf0;--bl:#e8ecf8;--text:#0f172a;--muted:#64748b;
    --story:#9d174d;--storyl:#fce7f3;--kern:#1d4ed8;--kernl:#eff6ff;--voraus:#0f766e;--vorausl:#f0fdfa}
  *,*::before,*::after{box-sizing:border-box;margin:0;padding:0}
  body{background:var(--bg);color:var(--text);font-family:system-ui,-apple-system,'Segoe UI',Roboto,'Helvetica Neue',Arial,sans-serif;
    font-size:1.05rem;line-height:1.5;padding-bottom:5rem}
  .topbar{background:#0f1f0f;border-bottom:3px solid #22c55e;padding:1rem 1.25rem;position:sticky;top:0;z-index:10}
  .topbar-inner{max-width:1000px;margin:0 auto;display:flex;flex-wrap:wrap;align-items:center;gap:.6rem 1rem}
  .topbar h1{font-family:Georgia,'Times New Roman',serif;font-size:1.35rem;color:#e2e8f0;flex:1;min-width:220px}
  .topbar a{display:inline-flex;align-items:center;min-height:44px;padding:.35rem .9rem;border-radius:22px;
    background:#1f3a1f;color:#e2e8f0;border:1.5px solid #22c55e;text-decoration:none;font-size:1rem;font-weight:700}
  main{max-width:1000px;margin:0 auto;padding:1.2rem 1.25rem}
  .unter{color:var(--muted);font-size:1rem}
  .stand{color:var(--muted);font-size:.9rem;margin-bottom:1rem}
  .filter{width:100%;min-height:48px;padding:.6rem .9rem;font-size:1.05rem;border:1.5px solid var(--border);
    border-radius:12px;background:#fff;margin-bottom:1.2rem}
  .sp-abschnitt{margin-bottom:1.8rem}
  .sp-abschnitt h2{font-size:1.35rem;margin:0 0 .7rem;padding-bottom:.3rem;border-bottom:3px solid #22c55e}
  .sp-gruppe{margin-bottom:1rem}
  .sp-gruppe-titel{font-weight:700;color:var(--muted);font-size:1rem;margin:.3rem 0 .5rem}
  .sp-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:.9rem}
  .sp-karte{background:var(--surface);border:1px solid var(--border);border-top:4px solid var(--story);border-radius:14px;
    padding:1rem 1.1rem;box-shadow:0 2px 8px rgba(15,23,42,.06)}
  .sp-kopf{display:flex;align-items:flex-start;gap:.6rem;margin-bottom:.4rem}
  .sp-kopf h3{flex:1}
  .sp-karte h3{font-size:1.12rem;line-height:1.3}
  .sp-qr{flex:none;width:44px;height:44px;border-radius:50%;border:2px solid #22303f;background:#fff;color:#22303f;
    font-size:1rem;font-weight:800;cursor:pointer;-webkit-tap-highlight-color:transparent}
  .sp-qr:active{transform:scale(.93)}
  .sp-qr-seite{border-color:#22c55e;background:#1f3a1f;color:#e2e8f0}
  .qrfenster{position:fixed;inset:0;margin:auto;height:fit-content;width:min(40rem,calc(100vw - 1.5rem));
    max-height:calc(100vh - 1.5rem);overflow:auto;border:3px solid #22303f;border-radius:1rem;padding:1rem;
    background:#fff;color:#22303f;text-align:center;cursor:pointer}
  .qrfenster::backdrop{background:rgba(34,48,63,.6)}
  .qrfenster h2{font-size:1.3rem;line-height:1.3;margin-bottom:.3rem}
  .qrfenster p{font-size:1rem;margin:.3rem 0}
  .qr-adresse{word-break:break-all;color:#64748b}
  .qr-bild{margin:.5rem auto;width:min(70%,calc(70vh - 9rem));width:min(70%,calc(70dvh - 9rem))}
  .qr-bild>svg{display:block;width:100%;height:auto}
  .sp-karte h3 a{color:var(--text);text-decoration:none;display:inline-block;min-height:44px;padding:.2rem 0}
  .sp-karte h3 a:hover{color:var(--story);text-decoration:underline}
  .sp-tags{display:flex;flex-wrap:wrap;gap:.3rem;margin-bottom:.6rem}
  .sp-tags span{background:var(--storyl);color:var(--story);border-radius:20px;padding:.1rem .6rem;font-size:.9rem;font-weight:600}
  .sp-desc{color:#334155;font-size:1rem;margin-bottom:.6rem}
  .sp-box{border-radius:10px;padding:.55rem .75rem;margin-top:.5rem}
  .sp-box summary{font-weight:700;cursor:pointer;min-height:44px;display:flex;align-items:center;list-style:none}
  .sp-box summary::-webkit-details-marker{display:none}
  .sp-box summary::before{content:'▸';display:inline-block;margin-right:.45rem;transition:transform .2s}
  .sp-box[open] summary::before{transform:rotate(90deg)}
  .sp-anzahl{font-weight:400;color:var(--muted);margin-left:.3rem}
  .sp-box ul{margin-top:.2rem}
  .sp-box ul{padding-left:1.2rem}
  .sp-box li{font-size:1rem;margin:.1rem 0}
  .sp-box.voraus{background:var(--vorausl);border:1px solid #99f6e4}
  .sp-box.voraus summary{color:var(--voraus)}
  .sp-leer{color:var(--muted);font-style:italic}
  .sp-karte.lw{border-top-color:#b45309}
  .sp-grid:has(> .sp-karte.lw){grid-template-columns:repeat(auto-fill,minmax(min(100%,440px),1fr))}
  .sp-karte.lw .sp-tags span{background:#fef3c7;color:#92400e}
  .sp-karte.lw h3 a:hover{color:#92400e}
  .sp-kern{font-size:.95rem;color:var(--kern);background:var(--kernl);border-radius:8px;padding:.3rem .6rem;margin-bottom:.4rem}
  .sp-box.inhalt{background:#fffbeb;border:1px solid #fcd34d}
  .sp-box.inhalt summary{color:#92400e}
  .lw-gegend{margin:.5rem 0 .2rem;font-weight:700}
  .lw-stufe{font-weight:600;color:#92400e}
  .lw-frei{display:inline-block;margin-left:.3rem;padding:0 .45rem;border-radius:10px;background:#f1f5f9;color:#475569;font-size:.85rem}
  footer{text-align:center;padding:1rem}
  footer a{color:var(--muted);font-size:1rem;display:inline-flex;align-items:center;min-height:44px}
</style>
</head>
<body>
<div class="topbar"><div class="topbar-inner">
  <h1>__TITEL__</h1>
  <button type="button" class="sp-qr sp-qr-seite" data-url="__SEITENURL__" data-titel="__TITEL__"
    aria-label="QR">QR</button>
  <a href="https://szymczak75.github.io/Schule/dino_hub.html"><span data-sp="de">🏠 Startseite</span><span data-sp="en">🏠 Home</span></a>
  <!--SPRACHKNOPF-->
</div></div>
<main>
  <p class="unter">__UNTERTITEL__</p>
  <p class="stand">__STAND__</p>
  <input class="filter" id="filter" type="search" placeholder="🔍 filtern, z. B. Brüche, Klasse 7, Dreisatz …" oninput="spFilter(this.value)">
  <script>document.getElementById('filter').placeholder = SP('🔍 filtern, z. B. Brüche, Klasse 7, Dreisatz …', '🔍 filter, e.g. fractions, grade 7 …');</script>
__INHALT__
</main>
<footer><a href="https://szymczak75.github.io/Schule/impressum.html"><span data-sp="de">Impressum &amp; Datenschutz</span><span data-sp="en">Legal notice &amp; privacy (in German)</span></a></footer>
<dialog class="qrfenster" id="qrfenster" aria-labelledby="qr-titel">
  <h2 id="qr-titel"></h2>
  <div class="qr-bild" id="qr-bild"></div>
  <p class="qr-adresse" id="qr-adresse"></p>
  <p><span data-sp="de">Zum Schließen antippen.</span><span data-sp="en">Tap to close.</span></p>
</dialog>
<script>
/* QR-Encoder: wörtlich aus _wartung/allgemein/baustein_navigation.html (build_hub.py setzt ihn ein) */
/*__QR__*/
(function(){
  var f = document.getElementById('qrfenster');
  document.querySelectorAll('.sp-qr').forEach(function(k){
    k.addEventListener('click', function(){
      var url = k.getAttribute('data-url'), svg = null;
      try { svg = dinoQr(url); } catch (e) {}
      if (svg) document.getElementById('qr-bild').innerHTML = svg;
      else document.getElementById('qr-bild').textContent = SP('Kein QR-Code möglich.', 'No QR code possible.');
      document.getElementById('qr-titel').textContent = k.getAttribute('data-titel');
      document.getElementById('qr-adresse').textContent = url;
      if (typeof f.showModal === 'function') f.showModal(); else f.setAttribute('open', '');
    });
  });
  f.addEventListener('click', function(){
    if (typeof f.close === 'function') f.close(); else f.removeAttribute('open');
  });
})();
function spFilter(q){
  q=(q||'').toLowerCase().trim();
  document.querySelectorAll('.sp-karte').forEach(function(k){
    k.style.display=(!q||k.textContent.toLowerCase().indexOf(q)>=0)?'':'none';
  });
  document.querySelectorAll('.sp-gruppe').forEach(function(g){
    var vis=[].some.call(g.querySelectorAll('.sp-karte'),function(k){return k.style.display!=='none';});
    g.style.display=vis?'':'none';
  });
  document.querySelectorAll('.sp-abschnitt').forEach(function(a){
    var vis=[].some.call(a.querySelectorAll('.sp-karte'),function(k){return k.style.display!=='none';});
    a.style.display=vis?'':'none';
  });
}
</script>
</body>
</html>
"""


def build_404(root, search_index):
    seiten = OrderedDict()
    for rel, v in search_index.items():
        if v["typ"] == "Lehrer":
            continue
        seiten[rel] = {"t": v["title"], "d": v["desc"], "k": v["kw"],
                       "y": v["typ"], "kl": v["kl"], "f": v["fach"]}
    daten = json.dumps(seiten, ensure_ascii=False, separators=(",", ":"))
    daten = daten.replace("</", "<\\/")
    out = os.path.join(root, "404.html")
    with open(out, "w", encoding="utf-8") as f:
        f.write(mit_sprache(TPL_404.replace("__SEITEN__", daten)))
    return out


TPL_404 = r"""<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="UTF-8">
<meta name="hubignore" content="404-Seite, erzeugt von build_hub.py">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="robots" content="noindex">
<title>🦖 Seite nicht gefunden</title>
<meta name="titel-en" content="🦖 Page not found">
<style>
  :root{--bg:#f0f2f8;--surface:#fff;--border:#d4daf0;--text:#0f172a;--muted:#64748b;
    --akzent:#7c3aed;--shadow:0 4px 12px rgba(15,23,42,.10),0 12px 40px rgba(15,23,42,.08)}
  *,*::before,*::after{box-sizing:border-box;margin:0;padding:0}
  body{background:var(--bg);color:var(--text);font-family:system-ui,-apple-system,'Segoe UI',Roboto,'Helvetica Neue',Arial,sans-serif;
    font-size:1.05rem;line-height:1.5;min-height:100vh;display:flex;flex-direction:column}
  main{flex:1;max-width:720px;width:100%;margin:0 auto;padding:2rem 1.25rem 3rem}
  .kopf{display:flex;flex-direction:column;align-items:center;text-align:center;gap:.6rem}
  .dino-bild{width:220px;height:220px;object-fit:contain}
  .dino-ersatz{font-size:7rem;line-height:1}
  h1{font-size:1.7rem;font-weight:800}
  .adresse{color:var(--muted);font-size:.95rem;word-break:break-all}
  .adresse code{background:#e8ecf8;padding:.1rem .4rem;border-radius:6px;color:var(--text)}
  .box{background:var(--surface);border:1px solid var(--border);border-radius:16px;box-shadow:var(--shadow);
    margin-top:1.6rem;padding:1.1rem 1.2rem}
  .box h2{font-size:1.1rem;margin-bottom:.7rem}
  .vorschlag{display:flex;align-items:center;gap:.8rem;min-height:56px;padding:.7rem .8rem;border-radius:12px;
    text-decoration:none;color:var(--text);border:1px solid transparent}
  .vorschlag:hover,.vorschlag:focus{background:#f5f3ff;border-color:#ddd6fe}
  .vorschlag + .vorschlag{margin-top:.3rem}
  .v-icon{font-size:1.5rem;flex:0 0 auto}
  .v-titel{font-weight:700}
  .v-info{font-size:.88rem;color:var(--muted)}
  .leer{color:var(--muted)}
  .knoepfe{display:flex;flex-wrap:wrap;gap:.7rem;margin-top:1.4rem;justify-content:center}
  .knopf{display:inline-flex;align-items:center;justify-content:center;min-height:48px;padding:.6rem 1.2rem;
    border-radius:12px;font-weight:700;text-decoration:none;font-size:1rem}
  .knopf.haupt{background:var(--akzent);color:#fff}
  .knopf.neben{background:var(--surface);color:var(--akzent);border:2px solid var(--akzent)}
  footer{text-align:center;padding:1rem;font-size:.85rem}
  footer a{color:var(--muted)}
</style>
</head>
<body>
<main>
  <div class="kopf">
    <img class="dino-bild" id="dinoBild" src="" alt="Dino mit schwerem Rucksack schaut fragend">
    <div class="dino-ersatz" id="dinoErsatz" hidden>🦖</div>
    <h1><span data-sp="de">Seite nicht gefunden</span><span data-sp="en">Page not found</span></h1>
    <p class="adresse"><span data-sp="de">Diese Adresse gibt es leider nicht:</span><span data-sp="en">Sorry, this address does not exist:</span> <code id="falsch"></code></p>
  </div>

  <section class="box">
    <h2><span data-sp="de">🔍 Vielleicht ist eine dieser Seiten gemeint:</span><span data-sp="en">🔍 Perhaps you mean one of these pages:</span></h2>
    <div id="vorschlaege"></div>
  </section>

  <div class="knoepfe">
    <a class="knopf haupt" id="suchKnopf" href="#"><span data-sp="de">🔍 Auf der Startseite weitersuchen</span><span data-sp="en">🔍 Search on the home page</span></a>
    <a class="knopf neben" id="startKnopf" href="#"><span data-sp="de">🏠 Zur Startseite</span><span data-sp="en">🏠 To the home page</span></a>
  </div>
</main>
<footer><a id="impressum" href="#"><span data-sp="de">Impressum &amp; Datenschutz</span><span data-sp="en">Legal notice &amp; privacy (in German)</span></a></footer>

<script>
const SEITEN = __SEITEN__;

// Basis der Website: auf GitHub Pages /Schule/, lokal beim Testen der Ordner.
const BASIS = (function(){
  const p = location.pathname;
  const i = p.toLowerCase().indexOf('/schule/');
  return location.origin + (i >= 0 ? p.slice(0, i + 8) : '/');
})();
const url = rel => BASIS + rel.split('/').map(encodeURIComponent).join('/');

// Dino-Bild: dino_404.png im Hauptordner; fehlt es, steht ein großer 🦖 da.
const bild = document.getElementById('dinoBild');
bild.onerror = () => { bild.hidden = true; document.getElementById('dinoErsatz').hidden = false; };
bild.src = BASIS + 'dino_404.png';

document.getElementById('startKnopf').href = BASIS + 'dino_hub.html';
document.getElementById('impressum').href = BASIS + 'impressum.html';

// ── Falsche Adresse zerlegen ────────────────────────────────────────────────
let pfad = location.pathname;
try { pfad = decodeURIComponent(pfad); } catch (e) {}
const ab = pfad.toLowerCase().indexOf('/schule/');
if (ab >= 0) pfad = pfad.slice(ab + 8);
pfad = pfad.replace(/^\/+/, '');
document.getElementById('falsch').textContent = '/' + pfad;

const norm = s => (s || '').toLowerCase()
  .replace(/ä/g, 'ae').replace(/ö/g, 'oe').replace(/ü/g, 'ue').replace(/ß/g, 'ss')
  .normalize('NFD').replace(/[̀-ͯ]/g, '');
const FUELL = new Set(['html','htm','index','schule','www','http','https','seite','seiten',
  'ls','ue','sfs','sw','rbka','kavb','lehrer','und','der','die','das','mit','von','fuer','zum','zur','im','in']);
const FAECHER = {mathe:'mathe', mathematik:'mathe', bio:'bio', biologie:'bio', kompass:'kompass'};

// Klasse erkennen: „klasse7", „7_klasse", „kl7", „ef", „q1" …
let klasse = '';
const roh = norm(pfad);
let m = roh.match(/(?:klasse|kl|jg|jahrgang)[\s_\-]*(\d{1,2})\b/) || roh.match(/\b(\d{1,2})[\s_\-]*(?:klasse|kl)\b/);
if (m) klasse = m[1];
else if ((m = roh.match(/\b(ef|q1|q2)\b/))) klasse = m[1].toUpperCase();

let fach = '';
const woerter = [];
norm(pfad).split(/[^a-z0-9]+/).forEach(w => {
  if (!w) return;
  if (FAECHER[w]) { fach = FAECHER[w]; return; }
  if (/^\d+$/.test(w) || /^(klasse|kl|jg|jahrgang|ef|q1|q2)\d*$/.test(w)) return;
  if (w.length < 3 || FUELL.has(w)) return;
  if (!woerter.includes(w)) woerter.push(w);
});

// ── Tippfehlertoleranter Vergleich ──────────────────────────────────────────
function abstand(a, b) {
  if (Math.abs(a.length - b.length) > 3) return 99;
  let vor = Array.from({length: b.length + 1}, (_, j) => j);
  for (let i = 1; i <= a.length; i++) {
    const neu = [i];
    for (let j = 1; j <= b.length; j++)
      neu[j] = Math.min(vor[j] + 1, neu[j - 1] + 1, vor[j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1));
    vor = neu;
  }
  return vor[b.length];
}
// Wie gut passt Suchwort w zu Seitenwort t? 0 … 1
function aehnlich(w, t) {
  if (w === t) return 1;
  if (t.length >= 4 && w.length >= 4 && (t.startsWith(w) || w.startsWith(t)))
    return .6 + .35 * Math.min(w.length, t.length) / Math.max(w.length, t.length);
  if (w.length >= 5 && t.includes(w)) return .85;
  if (t.length >= 6 && w.includes(t)) return .8;
  if (w.length < 4 || t.length < 4) return 0;
  const r = 1 - abstand(w, t) / Math.max(w.length, t.length);
  return r >= .75 ? r * .95 : 0;
}

const eintraege = Object.entries(SEITEN).map(([rel, s]) => {
  const teile = norm(rel + ' ' + s.t + ' ' + s.k + ' ' + s.d).split(/[^a-z0-9]+/).filter(w => w.length >= 3);
  return {rel, s, woerter: [...new Set(teile)], titel: new Set(norm(s.t + ' ' + s.k).split(/[^a-z0-9]+/))};
});

// Jedes Suchwort auf das passendste vorhandene Wort korrigieren (für die Startseiten-Suche).
// Nur Wörter aus Titel, Schlagwörtern und Beschreibung – genau die durchsucht die Startseite.
// Schlüssel: normalisiert (ae statt ä), Wert: Originalschreibweise für die Suche.
const wortschatz = new Map();
Object.values(SEITEN).forEach(s => (s.t + ' ' + s.k + ' ' + s.d).toLowerCase()
  .split(/[^a-z0-9äöüß]+/).forEach(o => { if (o.length >= 3) wortschatz.set(norm(o), o); }));
function korrigiere(w) {
  if (wortschatz.has(w)) return w;
  let best = '', bw = 0;
  wortschatz.forEach((_, t) => { const a = aehnlich(w, t); if (a > bw) { bw = a; best = t; } });
  return bw >= .7 ? best : '';
}
const original = w => wortschatz.get(w) || w;

const treffer = eintraege.map(e => {
  let punkte = 0, passend = 0;
  woerter.forEach(w => {
    let best = 0;
    e.woerter.forEach(t => { const a = aehnlich(w, t); if (a > best) best = a; });
    if (best > 0) { passend++; punkte += best * (e.titel.has(korrigiere(w)) ? 1.3 : 1); }
  });
  if (!passend) return {e, punkte: 0};
  if (fach && e.s.f === fach) punkte += .4;
  if (klasse && String(e.s.kl).toUpperCase() === klasse) punkte += .6;
  // Gleicher Dateiname in einem anderen Ordner (Seite umgezogen)?
  const dn = norm(pfad.split('/').pop()), en = norm(e.rel.split('/').pop());
  if (dn && dn === en) punkte += 3;
  return {e, punkte};
}).filter(t => t.punkte >= .7).sort((a, b) => b.punkte - a.punkte).slice(0, 5);

// ── Anzeigen ────────────────────────────────────────────────────────────────
const ICON = {mathe:'📐', bio:'🧬', kompass:'🧭'};
const box = document.getElementById('vorschlaege');
if (treffer.length) {
  treffer.forEach(({e}) => {
    const a = document.createElement('a');
    a.className = 'vorschlag';
    a.href = url(e.rel);
    const info = [e.s.y, e.s.kl ? SP('Klasse ', 'Grade ') + e.s.kl : ''].filter(Boolean).join(' · ');
    a.innerHTML = '<span class="v-icon"></span><span><span class="v-titel"></span><br><span class="v-info"></span></span>';
    a.querySelector('.v-icon').textContent = ICON[e.s.f] || '📄';
    a.querySelector('.v-titel').textContent = e.s.t;
    a.querySelector('.v-info').textContent = info;
    box.appendChild(a);
  });
} else {
  box.innerHTML = '<p class="leer">' + SP('Leider kein passender Vorschlag. Die Suche auf der Startseite hilft weiter.', 'Sorry, no matching suggestion. The search on the home page can help.') + '</p>';
}

const suchbegriffe = [...new Set(woerter.map(korrigiere).filter(Boolean))].slice(0, 3).map(original);
const params = new URLSearchParams();
if (suchbegriffe.length) params.set('suche', suchbegriffe.join(' '));
document.getElementById('suchKnopf').href = BASIS + 'dino_hub.html' + (suchbegriffe.length ? '?' + params : '?suche=');
</script>
</body>
</html>
"""


HEAD_FALLBACK = "<!DOCTYPE html><html><head><meta charset='utf-8'></head><body>"

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default="Schule")
    ap.add_argument("--out", default=None)
    args = ap.parse_args()
    out = args.out or os.path.join(args.root, "dino_hub.html")
    n, path, uebersichten, einheiten = build(args.root, out)
    print(f"OK – {n} Dateien verarbeitet → {path}")
    if einheiten:
        print(f"Einheiten auf Klassenebene ({len(einheiten)}) – bitte prüfen, ob gewollt:")
        for e in einheiten:
            print(f"  • {e}")
    if uebersichten:
        print(f"Ordner-Übersichten ({len(uebersichten)}):")
        for ordner, name, cnt in uebersichten:
            print(f"  {ordner}/{name}  ({cnt} Seiten)")
