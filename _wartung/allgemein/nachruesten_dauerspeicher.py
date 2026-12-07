# -*- coding: utf-8 -*-
"""
Nachrüst-Skript: Dauer-Speicher  (TEIL 6.2, 07.12.2026)
=======================================================
Setzt den Baustein `baustein_dauerspeicher.html` in jede Seite ein, die
sessionStorage benutzt: UNMITTELBAR NACH dem ersten <meta charset> im <head>
(fehlt es, direkt nach <head>). Eine ältere Fassung des Bausteins wird ersetzt.

Übersprungen werden:
  - EXAM-Seiten (Engine-Marke „BAUSTEIN: EXAM-Seite“) und alles unter intern/EXAM/,
  - Seiten ohne sessionStorage (nichts zu sichern),
  - Seiten mit kaputtem UTF-8.

Aufruf:
    python3 nachruesten_dauerspeicher.py --repo <pfad> [--apply]
    python3 nachruesten_dauerspeicher.py --repo <pfad> --apply datei1.html datei2.html …
      (nur diese Dateien, z. B. die Vorlagen in _wartung/allgemein/)

Ohne --apply: Trockenlauf. Idempotent: ein zweiter Lauf ändert nichts.
"""
import argparse, io, os, re, sys, pathlib

DS_VERSION = 'Dauer-Speicher  (v1'
DS_BLOCK = re.compile(r'<!-- =+\s*BAUSTEIN: Dauer-Speicher.*?ENDE BAUSTEIN Dauer-Speicher =+ -->\n?', re.S)
EXAM_MARKE = 'BAUSTEIN: EXAM-Seite'
KOMMENTAR = re.compile(r'<!--.*?-->', re.S)
SKRIPT = re.compile(r'<script\b[^>]*>(.*?)</script>', re.S | re.I)


def lade_block(repo):
    p = os.path.join(repo, '_wartung', 'allgemein', 'baustein_dauerspeicher.html')
    if not os.path.exists(p):
        raise SystemExit('baustein_dauerspeicher.html fehlt in _wartung/allgemein/')
    b = io.open(p, encoding='utf-8').read().rstrip('\n') + '\n'
    if DS_VERSION not in b:
        raise SystemExit('baustein_dauerspeicher.html ist nicht v1 – abgebrochen.')
    return b


def ohne_kommentare(h):
    """Kommentare durch Leerzeichen gleicher Länge ersetzen (Positionen bleiben gleich)."""
    return KOMMENTAR.sub(lambda m: ' ' * len(m.group(0)), h)


def anker(h):
    """Position direkt hinter <meta charset…> bzw. <head…> (außerhalb von Kommentaren)."""
    o = ohne_kommentare(h)
    m = re.search(r'<meta\s+charset[^>]*>\s*?\n?', o, re.I) or re.search(r'<head\b[^>]*>\s*?\n?', o, re.I)
    return m.end() if m else -1


def einsetzen(h, block):
    """Gibt (neuer_text, art) zurück; art in eingefügt/ersetzt/aktuell/kein_anker."""
    alt = DS_BLOCK.search(h)
    if alt:
        if alt.group(0).rstrip('\n') == block.rstrip('\n'):
            return h, 'aktuell'
        return h[:alt.start()] + block + h[alt.end():], 'ersetzt'
    pos = anker(h)
    if pos < 0:
        return h, 'kein_anker'
    return h[:pos] + block + h[pos:], 'eingefügt'


def braucht(h, rel):
    if EXAM_MARKE in h or rel.replace('\\', '/').startswith('intern/EXAM/'):
        return 'exam'
    skripte = ' '.join(SKRIPT.findall(DS_BLOCK.sub(' ', ohne_kommentare(h))))
    if 'sessionStorage' not in skripte:          # nur im Skript zählt, nicht im Fließtext
        return 'ohne_ss'
    return ''


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--repo', required=True)
    ap.add_argument('--apply', action='store_true')
    ap.add_argument('dateien', nargs='*')
    args = ap.parse_args()
    repo = os.path.abspath(args.repo)
    block = lade_block(repo)
    root = pathlib.Path(repo)
    if args.dateien:
        seiten = [pathlib.Path(d).resolve() for d in args.dateien]
    else:
        seiten = sorted(p for p in root.rglob('*.html')
                        if '.git' not in p.parts and '_wartung' not in p.parts)

    ber = {k: [] for k in ('eingefügt', 'ersetzt', 'aktuell', 'exam', 'ohne_ss', 'utf8', 'kein_anker')}
    for p in seiten:
        rel = os.path.relpath(str(p), repo)
        try:
            h = p.read_bytes().decode('utf-8')
        except UnicodeDecodeError:
            ber['utf8'].append(rel); continue
        grund = braucht(h, rel)
        if grund:
            ber[grund].append(rel); continue
        neu, art = einsetzen(h, block)
        ber[art].append(rel)
        if args.apply and neu != h:
            io.open(str(p), 'w', encoding='utf-8', newline='').write(neu)

    print('\n' + '=' * 70)
    print('DAUER-SPEICHER v1  (%s)' % ('ANGEWENDET' if args.apply else 'TROCKENLAUF'))
    print('=' * 70)
    print('%-32s %4d' % ('Seiten gesamt', len(seiten)))
    for k, t in (('eingefügt', 'Block eingefügt'), ('ersetzt', 'ältere Fassung ersetzt'),
                 ('aktuell', 'schon aktuell'), ('exam', 'EXAM (übersprungen)'),
                 ('ohne_ss', 'ohne sessionStorage'), ('utf8', 'UTF-8 defekt (übersprungen)'),
                 ('kein_anker', 'kein <head> (übersprungen)')):
        print('%-32s %4d' % (t, len(ber[k])))
        if k in ('utf8', 'kein_anker', 'exam'):
            for f in ber[k][:30]:
                print('      ', f)
    print('=' * 70)
    if not args.apply:
        print('Trockenlauf – nichts geschrieben. Mit --apply anwenden.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
