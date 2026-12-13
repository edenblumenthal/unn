#!/usr/bin/env python3
"""Täglicher Zahlen-Check für Instagram, Threads und Pinterest (Marke Chris Alcatrez).

Die geplante Aufgabe „Zahlen-Check Instagram, Threads, Pinterest“ holt die Rohdaten
aus Metricool und legt sie als JSON-Dateien in einen Ordner (z. B. /tmp/roh):

  instagram*.json, threads*.json, pinterest*.json   Antworten der Metricool-Tools (roh,
                                                    beliebig verschachtelt, auch mehrere
                                                    Dateien je Netz)
  konten.json   {"instagram": {"follower": 1234}, "threads": {...}, "pinterest": {...}}
  status.json   {"instagram": {"verbunden": true, "konto": "_chrisalcatrez_"}, ...}

Dann:   python3 tools/kennzahlen.py einlesen --roh /tmp/roh
Prüfen: python3 tools/kennzahlen.py selbsttest      (Beispieldaten, schreibt nur in /tmp)

Ergebnis im Ordner kennzahlen/ des Repos:
  tage/JJJJ-MM-TT.json   alle Beiträge des Tages mit Kennzahlen und Index
  follower.csv           Follower je Tag und Netz
  verlauf.csv            Summen der letzten 7 Tage je Tag und Netz
  auswertung.json        Regeln für die Content-Aufgaben (verstärken, aussetzen, Top-Hooks)
  auswertung.md          dieselben Regeln zum Lesen
"""
import argparse
import csv
import glob
import json
import os
import re
import shutil
import statistics
import sys
import tempfile
from datetime import date, datetime, timedelta, timezone
from zoneinfo import ZoneInfo

BERLIN = ZoneInfo('Europe/Berlin')
NETZE = ('instagram', 'threads', 'pinterest')
NETZ_NAME = {'instagram': 'Instagram', 'threads': 'Threads', 'pinterest': 'Pinterest'}
FENSTER_TAGE = {'instagram': 30, 'threads': 30, 'pinterest': 60}
MIN_ALTER_STD = 20          # jüngere Beiträge haben unvollständige Zahlen
MIN_DATENBASIS = 6          # ab so vielen bewerteten Beiträgen gibt es Regeln
MIN_REICHWEITE = 300        # und ab so viel Reichweite bzw. Impressionen zusammen
MIN_WERT = 15               # und ab so viel gewichteten Reaktionen zusammen
GLAETTUNG = 50              # Zuschlag auf die Reichweite bei der Quote je 1.000
INDEX_MAX = 5.0             # Obergrenze des Index
PAUSE_TAGE = 14
PROBE_TAGE = 7
THEMEN_DATEI = {'instagram': 'themen.md', 'threads': 'themen-threads.md',
                'pinterest': 'themen-pinterest.md'}
HIER = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HIER)

# Gewichte: Speichern, Teilen, Klicks zählen am meisten (Vorgabe Chris, 14.12.2026)
GEWICHT = {'speichern': 3.0, 'teilen': 3.0, 'klicks': 2.0, 'reposts': 2.0, 'zitate': 2.0,
           'kommentare': 1.0, 'pin_klicks': 0.5, 'likes': 0.25}

SYNONYME = {
    'impressionen': ['impressions', 'impression', 'views', 'view', 'totalimpressions',
                     'impressionstotal', 'plays', 'totalviews'],
    'reichweite': ['reach', 'reached', 'accountsreached', 'uniqueimpressions', 'totalreach'],
    'reichweite_extern': ['reachnonfollowers', 'nonfollowerreach', 'nonfollowersreach',
                          'reachfromnonfollowers', 'nonfollowers', 'reachnonfollower',
                          'nonfollowerimpressions'],
    'speichern': ['saved', 'saves', 'save', 'pinsaves', 'savedcount', 'bookmarks', 'saveds'],
    'teilen': ['shares', 'share', 'sharecount', 'sends', 'shared'],
    'klicks': ['outboundclicks', 'outboundclick', 'linkclicks', 'linkclick', 'urlclicks',
               'websiteclicks', 'clicks', 'click', 'clickthroughs', 'linkclickcount'],
    'pin_klicks': ['pinclicks', 'pinclick', 'closeups', 'closeup'],
    'likes': ['likes', 'like', 'reactions', 'likecount', 'likescount', 'hearts'],
    'kommentare': ['comments', 'comment', 'replies', 'reply', 'commentscount',
                   'commentcount', 'repliescount'],
    'reposts': ['reposts', 'repost', 'retweets', 'retweet', 'repostcount'],
    'zitate': ['quotes', 'quote', 'quotecount'],
    'interaktionen': ['interactions', 'totalinteractions', 'engagements', 'totalengagement',
                      'totalengagements'],
    'profilbesuche': ['profilevisits', 'profileactivity', 'profileviews'],
    'neue_follower': ['follows', 'newfollowers', 'followsfrompost'],
}
KENNZAHLEN = list(SYNONYME)
_SYN = {s: feld for feld, liste in SYNONYME.items() for s in liste}

ID_KEYS = ['id', 'postid', 'mediaid', 'pinid', 'internalid', 'providerid', 'threadid',
           'externalid', 'idpost']
DATUM_KEYS = ['publishedat', 'published', 'publicationdate', 'publishdate', 'createdat',
              'created', 'createdtime', 'date', 'datetime', 'timestamp', 'postdate', 'time']
TEXT_KEYS = ['text', 'caption', 'content', 'message', 'description', 'note', 'body']
TITEL_KEYS = ['pintitle', 'title', 'name']
LINK_KEYS = ['permalink', 'url', 'link', 'pinlink', 'destinationurl', 'linkurl', 'posturl']
TYP_KEYS = ['mediatype', 'type', 'posttype', 'contenttype', 'mediaproducttype']

# Metricool Analytics liefert {"rows": [[...], ...]} ohne Spaltennamen, in der Reihenfolge der
# angefragten Feld-IDs. Die Aufgabe speichert darum {"metrics": [IDs], "antwort": <Antwort>}.
FELD_IDS = {
    # Instagram Feed Posts
    'IGPO01': 'published', 'IGPO02': 'published', 'IGPO03': 'text', 'IGPO04': 'id',
    'IGPO06': 'url', 'IGPO07': 'type', 'IGPO08': 'comments', 'IGPO12': 'interactions',
    'IGPO13': 'likes', 'IGPO14': 'reach', 'IGPO15': 'saved', 'IGPO27': 'shares',
    'IGPO28': 'views', 'IGPO29': 'follows',
    # Threads Posts
    'THPO01': 'published', 'THPO02': 'published', 'THPO03': 'text', 'THPO04': 'id',
    'THPO06': 'url', 'THPO07': 'type', 'THPO08': 'views', 'THPO09': 'likes',
    'THPO10': 'replies', 'THPO11': 'reposts', 'THPO12': 'quotes', 'THPO13': 'shares',
    # Pinterest Pins
    'PIPO01': 'published', 'PIPO02': 'published', 'PIPO03': 'title', 'PIPO04': 'text',
    'PIPO05': 'id', 'PIPO07': 'url', 'PIPO08': 'impressions', 'PIPO09': 'saves',
    'PIPO10': 'pinClicks', 'PIPO11': 'outboundClicks',
}

THEMENFELDER = {
    'Betrug': ['betrug', 'betrüger', 'fake', 'gebühr', 'support', 'phishing', 'masche',
               'scam', 'gefälscht', 'rückhol', 'köder', 'rug pull', 'influencer',
               'cloud-mining', 'rendite', 'abzocke', 'warnsignal', 'aml', 'falle'],
    'Sicherheit': ['seed', 'wallet', '12 wörter', 'hardware', 'börse', 'sicher',
                   'schlüssel', 'passwort', 'aufbewahr'],
    'Einstieg': ['anfänger', 'einstieg', 'sparplan', 'erster kauf', 'zu spät',
                 'wie viel geld', 'altcoin', 'starten', 'anfangen', '100 €', 'einsteig'],
    'Psychologie': ['panik', 'gier', 'angst', 'bestätigung', 'schwankung', 'geduld',
                    'fomo', 'nerven'],
    'Geldentwertung': ['inflation', 'venezuela', 'geldentwertung', 'erspartes',
                       'kaufkraft', 'teuer'],
}


# ------------------------------------------------------------------ Hilfen
def _norm(k):
    return re.sub(r'[^a-z0-9]', '', str(k).lower())


def _zahl(v):
    """Zahl aus int, float, '1.234', '1,5', '12 %' oder {'value': n}; sonst None."""
    if isinstance(v, bool):
        return None
    if isinstance(v, (int, float)):
        return float(v)
    if isinstance(v, dict):
        for k in ('value', 'total', 'count', 'sum'):
            if k in v:
                return _zahl(v[k])
        return None
    if isinstance(v, str):
        s = v.strip().replace(' ', '').replace(' ', '').rstrip('%')
        if re.fullmatch(r'-?\d{1,3}(\.\d{3})+', s):
            s = s.replace('.', '')
        elif re.fullmatch(r'-?\d{1,3}(,\d{3})+', s):
            s = s.replace(',', '')
        s = s.replace(',', '.')
        try:
            return float(s)
        except ValueError:
            return None
    return None


def _flach(obj, tiefe=0):
    """Schlüssel/Wert-Paare eines Beitrags inkl. verschachtelter Kennzahlen."""
    paare = []
    if not isinstance(obj, dict) or tiefe > 3:
        return paare
    for k, v in obj.items():
        nk = _norm(k)
        if isinstance(v, dict) and not ({'datetime', 'value'} & {_norm(x) for x in v}):
            paare += _flach(v, tiefe + 1)
        elif isinstance(v, list) and v and all(isinstance(x, dict) for x in v) and \
                all(({'name', 'metric', 'key', 'id'} & {_norm(y) for y in x}) and
                    ({'value', 'values', 'total'} & {_norm(y) for y in x}) for x in v):
            for x in v:
                nx = {_norm(y): z for y, z in x.items()}
                name = nx.get('name') or nx.get('metric') or nx.get('key') or nx.get('id')
                wert = nx.get('value', nx.get('total', nx.get('values')))
                if isinstance(wert, list) and wert:
                    wert = wert[-1]
                paare.append((_norm(name), wert))
        else:
            paare.append((nk, v))
    return paare


def _datum(v, tz=BERLIN):
    if v is None:
        return None
    if isinstance(v, dict):
        nv = {_norm(k): x for k, x in v.items()}
        if 'datetime' in nv:
            zone = nv.get('timezone') or 'Europe/Berlin'
            try:
                tz = ZoneInfo(zone)
            except Exception:
                tz = BERLIN
            return _datum(nv['datetime'], tz)
        return None
    if isinstance(v, (int, float)) and not isinstance(v, bool):
        sek = v / 1000 if v > 1e12 else v
        if sek < 1e9:
            return None
        return datetime.fromtimestamp(sek, timezone.utc).astimezone(BERLIN)
    if isinstance(v, str):
        s = v.strip()
        if re.fullmatch(r'\d{14}', s):   # Metricool Analytics: JJJJMMTTHHMMSS in UTC
            return datetime.strptime(s, '%Y%m%d%H%M%S').replace(
                tzinfo=timezone.utc).astimezone(BERLIN)
        if re.fullmatch(r'\d{8}', s):
            return datetime.strptime(s, '%Y%m%d').replace(tzinfo=tz)
        if re.fullmatch(r'\d{10,13}', s):
            return _datum(int(s), tz)
        s = s.replace('Z', '+00:00')
        for fmt in (None, '%Y-%m-%d %H:%M:%S', '%Y-%m-%d %H:%M', '%d.%m.%Y %H:%M',
                    '%Y-%m-%d', '%d.%m.%Y'):
            try:
                d = datetime.fromisoformat(s) if fmt is None else datetime.strptime(s, fmt)
            except ValueError:
                continue
            if d.tzinfo is None:
                d = d.replace(tzinfo=tz)
            return d.astimezone(BERLIN)
    return None


def _ist_beitrag(d):
    if not isinstance(d, dict):
        return False
    paare = _flach(d)
    keys = {k for k, _ in paare}
    hat_id = bool(keys & set(ID_KEYS + LINK_KEYS))
    hat_inhalt = bool(keys & set(DATUM_KEYS + TEXT_KEYS + TITEL_KEYS))
    hat_zahl = any(k in _SYN and _zahl(v) is not None for k, v in paare)
    return hat_id and hat_inhalt and hat_zahl


def _kandidaten(obj):
    if isinstance(obj, dict):
        if _ist_beitrag(obj):
            yield obj
            return
        for v in obj.values():
            yield from _kandidaten(v)
    elif isinstance(obj, list):
        for v in obj:
            yield from _kandidaten(v)


def _erstes(roh, keys):
    """Erster passender Wert (Reihenfolge der keys) in der Rohstruktur."""
    flach = {}
    for k, v in _flach(roh):
        flach.setdefault(k, v)
    for k in keys:
        if k in roh if isinstance(roh, dict) else False:
            return roh[k]
    nroh = {_norm(k): v for k, v in roh.items()} if isinstance(roh, dict) else {}
    for k in keys:
        if k in nroh and nroh[k] not in (None, '', [], {}):
            return nroh[k]
    for k in keys:
        if k in flach and flach[k] not in (None, '', [], {}):
            return flach[k]
    return None


def _erste_zeile(text):
    for zeile in str(text or '').splitlines():
        z = re.sub(r'#\w+', '', zeile).strip()
        if z:
            return z[:140]
    return ''


def hook_typ(hook):
    h = hook.strip()
    if not h:
        return 'ohne Text'
    if re.match(r'^\d{1,2}[.)]?\s+[^\d\s€$]', h) or re.match(r'^(Die|Diese|Meine)\s+\d+\b', h):
        return 'Liste mit Zahl'
    zahl = re.search(r'\d', h)
    geld = re.search(r'[$€]|\bEuro\b|\bDollar\b|\bUSD\b', h, re.I)
    if zahl and geld:
        return 'Zahl und Schaden'
    if h.endswith('?'):
        return 'Frage'
    if re.match(r'^(Ich|Mein|Meine|Mir|Mich)\b', h):
        return 'Geständnis'
    if re.search(r'warn|betrug|betrüger|fake|gebühr|masche|gefälscht|abzocke|achtung|falle',
                 h, re.I):
        return 'Warnung'
    if zahl:
        return 'Zahl'
    return 'Aussage'


def themenfeld(*texte):
    t = ' '.join(x for x in texte if x).lower()
    punkte = {feld: sum(t.count(w) for w in woerter) for feld, woerter in THEMENFELDER.items()}
    feld, wert = max(punkte.items(), key=lambda x: x[1])
    return feld if wert else 'sonstiges'


def _laenge(hook):
    n = len(hook.split())
    return 'bis 7 Wörter' if n <= 7 else ('8 bis 12 Wörter' if n <= 12 else 'über 12 Wörter')


def de(x, stellen=0):
    """Deutsche Zahl: 1.234 bzw. 1,6."""
    if x is None:
        return 'k. A.'
    s = f'{x:,.{stellen}f}'
    return s.replace(',', 'X').replace('.', ',').replace('X', '.')


# ------------------------------------------------------------------ Themenlisten
def themen_lesen(repo, netz):
    pfad = os.path.join(repo, THEMEN_DATEI[netz])
    zeilen = []
    if not os.path.exists(pfad):
        return zeilen
    for roh in open(pfad, encoding='utf-8'):
        if not roh.startswith('- ') or '|' not in roh:
            continue
        sp = [x.strip() for x in roh[2:].split('|')]
        if not sp[0].isdigit() or len(sp) < 3:
            continue
        m = re.match(r'(\d{2})\.(\d{2})\.(\d{4})(?:\s+(\d{1,2}):(\d{2}))?', sp[1])
        if not m:
            continue
        tag = date(int(m[3]), int(m[2]), int(m[1]))
        zeit = datetime(tag.year, tag.month, tag.day, int(m[4]), int(m[5]),
                        tzinfo=BERLIN) if m[4] else None
        z = {'nr': int(sp[0]), 'tag': tag, 'zeit': zeit, 'format': '', 'thema': '',
             'feld': '', 'variante': '', 'farbe': '', 'pinnwand': ''}
        if netz == 'pinterest':
            z['pinnwand'] = sp[2] if len(sp) > 2 else ''
            fm = re.match(r'(.*?)\s*\(([^)]*)\)\s*$', sp[3] if len(sp) > 3 else '')
            z['format'] = (fm[1] if fm else (sp[3] if len(sp) > 3 else '')).strip()
            z['farbe'] = (fm[2].split(',')[0].strip() if fm else '')
            z['thema'] = sp[4] if len(sp) > 4 else ''
        else:
            z['format'] = sp[2]
            z['thema'] = sp[3] if len(sp) > 3 else ''
            if netz == 'threads':
                z['feld'] = sp[5] if len(sp) > 5 else ''
                z['variante'] = sp[6] if len(sp) > 6 else ''
        zeilen.append(z)
    return zeilen


def _zuordnen(b, zeilen, benutzt):
    """Passende Zeile der Themenliste zu einem Beitrag."""
    if b['netz'] == 'pinterest':
        m = re.search(r'utm_content=p-(\d+)', b.get('link') or '')
        if m:
            for z in zeilen:
                if z['nr'] == int(m[1]):
                    return z
    if not b.get('veroeffentlicht'):
        return None
    t = datetime.fromisoformat(b['veroeffentlicht'])
    beste = None
    for z in zeilen:
        if z['tag'] != t.date() or id(z) in benutzt:
            continue
        if z['zeit'] is not None:
            diff = abs((z['zeit'] - t).total_seconds())
            if diff <= 45 * 60 and (beste is None or diff < beste[0]):
                beste = (diff, z)
        elif beste is None:
            beste = (10 ** 9, z)
    return beste[1] if beste else None


# ------------------------------------------------------------------ Einlesen
def beitrag_normalisieren(roh, netz):
    paare = _flach(roh)
    werte = {}
    for k, v in paare:
        feld = _SYN.get(k)
        if not feld or feld in werte:
            continue
        z = _zahl(v)
        if z is not None:
            werte[feld] = z
    if 'interaktionen' not in werte:
        teile = [werte.get(k) for k in ('likes', 'kommentare', 'speichern', 'teilen',
                                         'reposts', 'zitate')]
        if any(x is not None for x in teile):
            werte['interaktionen'] = sum(x or 0 for x in teile)
    pid = _erstes(roh, ID_KEYS)
    link = _erstes(roh, LINK_KEYS)
    text = _erstes(roh, TEXT_KEYS) or ''
    titel = _erstes(roh, TITEL_KEYS) or ''
    typ = str(_erstes(roh, TYP_KEYS) or '')
    medien = None
    for k in ('media', 'children', 'carouselmedia', 'images', 'mediaurls'):
        for rk, rv in (roh.items() if isinstance(roh, dict) else []):
            if _norm(rk) == k and isinstance(rv, list):
                medien = len(rv)
    dt = None
    for k in DATUM_KEYS:
        for rk, rv in (roh.items() if isinstance(roh, dict) else []):
            if _norm(rk) == k:
                dt = _datum(rv)
                if dt:
                    break
        if dt:
            break
    if not dt:
        for k, v in paare:
            if k in DATUM_KEYS:
                dt = _datum(v)
                if dt:
                    break
    hook = _erste_zeile(titel if (netz == 'pinterest' and titel) else (text or titel))
    t_up = typ.upper()
    if 'STORY' in t_up:
        art = 'Story'
    elif 'REEL' in t_up or 'VIDEO' in t_up:
        art = 'Video'
    elif 'CAROUSEL' in t_up or 'ALBUM' in t_up or (medien or 0) > 1:
        art = 'Karussell'
    else:
        art = {'pinterest': 'Pin', 'threads': 'Thread-Beitrag'}.get(netz, 'Einzelbild')
    return {
        'netz': netz,
        'id': str(pid if pid is not None else (link or hook)),
        'veroeffentlicht': dt.isoformat(timespec='minutes') if dt else None,
        'link': str(link) if link else '',
        'art': art,
        'hook': hook,
        'text_anfang': str(text)[:300],
        'kennzahlen': {k: werte[k] for k in KENNZAHLEN if k in werte},
    }


def _zeilen_zu_beitraegen(daten):
    """{"metrics": [IDs], "antwort": {"rows": [...]}} -> Liste von Beitrags-Objekten."""
    if not isinstance(daten, dict) or 'metrics' not in daten:
        return None
    ids = daten.get('metrics') or []
    antwort = daten.get('antwort', daten)
    if isinstance(antwort, str):
        try:
            antwort = json.loads(antwort)
        except ValueError:
            return None
    zeilen = antwort.get('rows') if isinstance(antwort, dict) else antwort
    if not isinstance(zeilen, list):
        return None
    beitraege = []
    for zeile in zeilen:
        if not isinstance(zeile, list):
            continue
        b = {}
        for fid, wert in zip(ids, zeile):
            name = FELD_IDS.get(fid)
            if name and wert is not None and name not in b:
                b[name] = wert
        if b:
            beitraege.append(b)
    return beitraege


def rohdaten_lesen(rohdir):
    beitraege = {n: {} for n in NETZE}
    for pfad in sorted(glob.glob(os.path.join(rohdir, '*.json'))):
        name = os.path.basename(pfad).lower()
        netz = next((n for n in NETZE if name.startswith(n)), None)
        if not netz:
            continue
        try:
            daten = json.load(open(pfad, encoding='utf-8'))
        except Exception as exc:
            print(f'WARNUNG {name}: kein gültiges JSON ({exc})')
            continue
        zeilen = _zeilen_zu_beitraegen(daten)
        if zeilen is None and isinstance(daten, dict) and 'rows' in daten:
            print(f'WARNUNG {name}: Zeilen ohne Feld-IDs, Datei bitte als '
                  '{"metrics": [...], "antwort": ...} speichern')
        for roh in (zeilen if zeilen is not None else _kandidaten(daten)):
            b = beitrag_normalisieren(roh, netz)
            alt = beitraege[netz].get(b['id'])
            if alt:   # dieselbe ID aus zwei Quellen: Kennzahlen zusammenführen
                for k, v in b['kennzahlen'].items():
                    alt['kennzahlen'].setdefault(k, v)
                for k in ('veroeffentlicht', 'link', 'hook', 'text_anfang'):
                    alt[k] = alt[k] or b[k]
            else:
                beitraege[netz][b['id']] = b
    return {n: list(v.values()) for n, v in beitraege.items()}


def _json_oder_leer(pfad):
    try:
        return json.load(open(pfad, encoding='utf-8'))
    except Exception:
        return {}


# ------------------------------------------------------------------ Bewertung
def bewerten(liste, jetzt, netz):
    """Index je Beitrag: 1,0 = Median der Plattform im Bewertungsfenster."""
    fenster = FENSTER_TAGE[netz]
    for b in liste:
        k = b['kennzahlen']
        basis = k.get('reichweite') or k.get('impressionen')
        wert = sum(GEWICHT[x] * k.get(x, 0) for x in GEWICHT)
        b['wert'] = round(wert, 2)
        b['basis'] = basis
        b['wert_je_1000'] = round(wert / basis * 1000, 2) if basis else None
        b['anteil_extern'] = (round(k['reichweite_extern'] / k['reichweite'], 3)
                              if k.get('reichweite_extern') is not None and k.get('reichweite')
                              else None)
        alter = None
        if b.get('veroeffentlicht'):
            alter = (jetzt - datetime.fromisoformat(b['veroeffentlicht'])).total_seconds() / 3600
        b['alter_std'] = round(alter, 1) if alter is not None else None
        b['bewertet'] = bool(alter is not None and MIN_ALTER_STD <= alter <= fenster * 24
                             and b['art'] != 'Story' and k)
        b['index'] = None
    feld = [b for b in liste if b['bewertet']]
    if not feld:
        return

    def med(xs):
        xs = [x for x in xs if x is not None]
        return statistics.median(xs) if xs else None

    # Geglättete Quote: wenige Aufrufe ergeben sonst Zufallswerte (6 Antworten bei 2 Aufrufen)
    for b in feld:
        b['quote_geglaettet'] = round(b['wert'] * 1000 / ((b['basis'] or 0) + GLAETTUNG), 2)
    quoten = [b['quote_geglaettet'] for b in feld]
    mittel = statistics.mean(quoten)
    m_rate = max(med(quoten), 0.5 * mittel)   # Bezug, auch wenn der Median 0 ist
    c_rate = max(1.0, 0.1 * mittel)
    m_basis = med(b['basis'] for b in feld)
    m_ext = med(b['anteil_extern'] for b in feld)
    for b in feld:
        teile = [(0.6, (b['quote_geglaettet'] + c_rate) / (m_rate + c_rate))]
        if b['basis'] is not None and m_basis is not None:
            teile.append((0.25, (b['basis'] + 20) / (m_basis + 20)))
        if b['anteil_extern'] is not None and m_ext is not None:
            teile.append((0.15, (b['anteil_extern'] + 0.05) / (m_ext + 0.05)))
        summe = sum(g for g, _ in teile)
        b['index'] = round(min(INDEX_MAX, sum(g * x for g, x in teile) / summe), 2)


def gruppen(feld, dimension):
    erg = {}
    for b in feld:
        w = b.get(dimension) or ''
        if not w or b.get('index') is None:
            continue
        erg.setdefault(w, []).append(b)
    aus = []
    for w, bs in erg.items():
        basis = sum(b['basis'] or 0 for b in bs)

        def je_1000(x):
            werte = [b['kennzahlen'][x] for b in bs if x in b['kennzahlen']]
            return round(sum(werte) / basis * 1000, 1) if werte and basis else None
        aus.append({
            'dimension': dimension, 'wert': w, 'n': len(bs),
            'index': round(statistics.median(b['index'] for b in bs), 2),
            'speichern_je_1000': je_1000('speichern'),
            'teilen_je_1000': je_1000('teilen'),
            'klicks_je_1000': je_1000('klicks'),
            'neuester': max((b['veroeffentlicht'] or '') for b in bs),
        })
    return sorted(aus, key=lambda g: (-g['index'], -g['n']))


DIMENSIONEN = {
    'instagram': ['format', 'hook_typ', 'themenfeld', 'art', 'hook_laenge'],
    'threads': ['format', 'hook_typ', 'themenfeld', 'variante', 'hook_laenge'],
    'pinterest': ['format', 'farbe', 'pinnwand', 'hook_typ', 'themenfeld'],
}
REGEL_DIMENSIONEN = {'format', 'hook_typ', 'themenfeld', 'variante', 'farbe'}
DIM_NAME = {'format': 'Format', 'hook_typ': 'Hook-Mechanik', 'themenfeld': 'Themenfeld',
            'variante': 'Variante', 'farbe': 'Farbe', 'art': 'Art', 'pinnwand': 'Pinnwand',
            'hook_laenge': 'Hook-Länge'}


def regeln(netz, liste, heute, alt_pausen):
    feld = [b for b in liste if b.get('bewertet') and b.get('index') is not None]
    summe_basis = sum(b['basis'] or 0 for b in feld)
    summe_wert = sum(b['wert'] or 0 for b in feld)
    erg = {'datenbasis': len(feld), 'reichweite_summe': round(summe_basis),
           'wert_summe': round(summe_wert, 1),
           'genug_daten': (len(feld) >= MIN_DATENBASIS and summe_basis >= MIN_REICHWEITE
                           and summe_wert >= MIN_WERT),
           'verstaerken': [], 'aussetzen': [], 'probe': [], 'top_hooks': [],
           'schwache_hooks': [], 'gruppen': {}}
    pausen = {}
    for dim in DIMENSIONEN[netz]:
        erg['gruppen'][dim] = gruppen(feld, dim)
    # laufende Pausen weiterführen, abgelaufene in die Probe schicken
    for schluessel, p in alt_pausen.items():
        if not schluessel.startswith(netz + '|'):
            continue
        bis = date.fromisoformat(p['bis'])
        probe_bis = date.fromisoformat(p['probe_bis'])
        _, dim, wert = schluessel.split('|', 2)
        eintrag = {'dimension': dim, 'wert': wert, 'bis': p['bis'], 'seit': p['seit'],
                   'index': p.get('index'), 'n': p.get('n')}
        if heute <= bis:
            erg['aussetzen'].append(eintrag)
            pausen[schluessel] = p
        elif heute <= probe_bis:
            erg['probe'].append(dict(eintrag, probe_bis=p['probe_bis']))
            pausen[schluessel] = p
    if erg['genug_daten']:
        for dim in DIMENSIONEN[netz]:
            if dim not in REGEL_DIMENSIONEN:
                continue
            for g in erg['gruppen'][dim]:
                schluessel = f"{netz}|{dim}|{g['wert']}"
                if g['n'] >= 2 and g['index'] >= 1.2:
                    erg['verstaerken'].append(g)
                if schluessel in pausen:
                    continue
                bs = [b for b in feld if b.get(dim) == g['wert']]
                alt = alt_pausen.get(schluessel)
                if alt:   # nach einer Pause zählen nur Beiträge danach
                    bs = [b for b in bs if (b['veroeffentlicht'] or '')[:10] > alt['bis']]
                if len(bs) >= 3 and statistics.median(b['index'] for b in bs) <= 0.7:
                    p = {'seit': heute.isoformat(),
                         'bis': (heute + timedelta(days=PAUSE_TAGE)).isoformat(),
                         'probe_bis': (heute + timedelta(days=PAUSE_TAGE + PROBE_TAGE)).isoformat(),
                         'index': round(statistics.median(b['index'] for b in bs), 2),
                         'n': len(bs)}
                    pausen[schluessel] = p
                    erg['aussetzen'].append({'dimension': dim, 'wert': g['wert'],
                                             'bis': p['bis'], 'seit': p['seit'],
                                             'index': p['index'], 'n': p['n']})
        erg['verstaerken'].sort(key=lambda g: -g['index'])
    sortiert = sorted(feld, key=lambda b: -b['index'])

    def kurz(b):
        k = b['kennzahlen']
        return {'hook': b['hook'], 'hook_typ': b['hook_typ'], 'format': b.get('format') or '',
                'themenfeld': b['themenfeld'], 'index': b['index'],
                'veroeffentlicht': b['veroeffentlicht'], 'link': b['link'],
                'speichern': k.get('speichern'), 'teilen': k.get('teilen'),
                'klicks': k.get('klicks'), 'reichweite': b['basis']}
    erg['top_hooks'] = [kurz(b) for b in sortiert[:5]]
    if len(sortiert) >= 4:
        erg['schwache_hooks'] = [kurz(b) for b in sortiert[-3:][::-1]]
    return erg, pausen


def summen_7_tage(liste, jetzt):
    grenze = jetzt - timedelta(days=7)
    bs = [b for b in liste if b.get('veroeffentlicht') and b['art'] != 'Story'
          and datetime.fromisoformat(b['veroeffentlicht']) >= grenze]
    s = {'beitraege': len(bs)}
    for k in ('reichweite', 'impressionen', 'reichweite_extern', 'speichern', 'teilen',
              'klicks', 'pin_klicks', 'kommentare', 'reposts', 'zitate', 'likes',
              'interaktionen'):
        werte = [b['kennzahlen'][k] for b in bs if k in b['kennzahlen']]
        s[k] = round(sum(werte)) if werte else None
    if s['reichweite_extern'] is not None and s['reichweite']:
        s['anteil_extern'] = round(s['reichweite_extern'] / s['reichweite'], 3)
    else:
        s['anteil_extern'] = None
    return s


# ------------------------------------------------------------------ Dateien
def follower_fortschreiben(ziel, heute, konten):
    pfad = os.path.join(ziel, 'follower.csv')
    zeilen = []
    if os.path.exists(pfad):
        zeilen = [z for z in csv.DictReader(open(pfad, encoding='utf-8'))
                  if z['datum'] != heute.isoformat()]
    for netz in NETZE:
        f = _zahl((konten.get(netz) or {}).get('follower'))
        if f is not None:
            zeilen.append({'datum': heute.isoformat(), 'netz': netz, 'follower': int(f)})
    zeilen.sort(key=lambda z: (z['datum'], z['netz']))
    with open(pfad, 'w', encoding='utf-8', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=['datum', 'netz', 'follower'])
        w.writeheader()
        w.writerows(zeilen)
    entwicklung = {}
    for netz in NETZE:
        reihe = [(date.fromisoformat(z['datum']), int(z['follower'])) for z in zeilen
                 if z['netz'] == netz]
        if not reihe or reihe[-1][0] != heute:
            entwicklung[netz] = {'follower': None, 'zum_vortag': None, 'in_7_tagen': None}
            continue
        jetzt_f = reihe[-1][1]
        vor = [f for d, f in reihe if d < heute]
        vor7 = [f for d, f in reihe if d <= heute - timedelta(days=7)]
        entwicklung[netz] = {'follower': jetzt_f,
                             'zum_vortag': jetzt_f - vor[-1] if vor else None,
                             'in_7_tagen': jetzt_f - vor7[-1] if vor7 else None}
    return entwicklung


def verlauf_fortschreiben(ziel, heute, summen, entwicklung):
    pfad = os.path.join(ziel, 'verlauf.csv')
    felder = ['datum', 'netz', 'beitraege_7t', 'reichweite_7t', 'impressionen_7t',
              'anteil_extern_7t', 'speichern_7t', 'teilen_7t', 'klicks_7t',
              'interaktionen_7t', 'follower']
    zeilen = []
    if os.path.exists(pfad):
        zeilen = [z for z in csv.DictReader(open(pfad, encoding='utf-8'))
                  if z['datum'] != heute.isoformat()]
    for netz in NETZE:
        s = summen[netz]
        zeilen.append({'datum': heute.isoformat(), 'netz': netz,
                       'beitraege_7t': s['beitraege'], 'reichweite_7t': s['reichweite'],
                       'impressionen_7t': s['impressionen'],
                       'anteil_extern_7t': s['anteil_extern'],
                       'speichern_7t': s['speichern'], 'teilen_7t': s['teilen'],
                       'klicks_7t': s['klicks'], 'interaktionen_7t': s['interaktionen'],
                       'follower': entwicklung[netz]['follower']})
    zeilen.sort(key=lambda z: (z['datum'], z['netz']))
    with open(pfad, 'w', encoding='utf-8', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=felder)
        w.writeheader()
        for z in zeilen:
            w.writerow({k: ('' if z.get(k) is None else z.get(k)) for k in felder})


FESTE_VORGABEN = [
    'Keine Reels, keine Videos, keine Kamera-Auftritte: nur kamerafreie Formate '
    '(Karussell, Infografik, Text- und Grafikbeitrag, Pin, Thread).',
    'Kein Geld ausgeben: keine bezahlten Anzeigen, kein Boost, keine bezahlten Tools.',
    'Keine Test-, Probe- oder Platzhalterbeiträge auf echten Konten; Prüfungen nur lokal.',
    'Planung und Veröffentlichung immer in deutscher Zeit (Europe/Berlin).',
]


def _hook_zeile(i, h):
    teile = [f'Index {de(h["index"], 2)}']
    for k, name in (('speichern', 'Speichern'), ('teilen', 'Teilen'), ('klicks', 'Klicks')):
        if h.get(k) is not None:
            teile.append(f'{de(h[k])} {name}')
    if h.get('reichweite'):
        teile.append(f'Reichweite {de(h["reichweite"])}')
    tag = h['veroeffentlicht'][:10] if h.get('veroeffentlicht') else ''
    if tag:
        tag = f'{tag[8:10]}.{tag[5:7]}.'
    fmt = f' · {h["format"]}' if h.get('format') else ''
    return f'{i}. „{h["hook"]}“ · {h["hook_typ"]}{fmt} · {tag} · ' + ', '.join(teile)


def markdown(aus):
    s = aus['stand']
    stand = f'{s[8:10]}.{s[5:7]}.{s[0:4]} {s[11:16]}'
    m = ['# Auswertung der Zahlen (automatisch, täglich)', '',
         f'Stand: {stand} Uhr deutscher Zeit · gültig bis {aus["gueltig_bis_de"]}',
         'Bewertung je Beitrag: Speichern und Teilen (Gewicht 3), Klicks, Reposts und Zitate '
         '(2), Kommentare (1), Likes (0,25), gemessen je 1.000 Reichweite; dazu die Reichweite '
         'selbst und der Anteil der Reichweite außerhalb der Follower. Index 1,0 = Median der '
         'Plattform. Bewertet werden Beiträge ab 20 Stunden Alter, Instagram und Threads bis '
         '30 Tage, Pinterest bis 60 Tage.', '',
         '## Feste Vorgaben von Chris', '']
    m += [f'- {v}' for v in aus['feste_vorgaben']]
    for netz in NETZE:
        n = aus['netze'][netz]
        v = n['verbindung']
        konto = f' ({v["konto"]})' if v.get('konto') else ''
        m += ['', f'## {NETZ_NAME[netz]}{konto}', '']
        if v.get('verbunden') is False:
            m.append('Verbindung in Metricool: FEHLT. Ohne Verbindung keine Zahlen und keine '
                     'Veröffentlichung auf diesem Kanal.')
        elif v.get('verbunden'):
            m.append('Verbindung in Metricool: steht.')
        else:
            m.append('Verbindung in Metricool: ohne Angabe in diesem Lauf.')
        f = n['follower']
        if f['follower'] is not None:
            zeile = f'Follower: {de(f["follower"])}'
            if f['zum_vortag'] is not None:
                zeile += f' ({f["zum_vortag"]:+d} zum Vortag'
                zeile += f', {f["in_7_tagen"]:+d} in 7 Tagen)' if f['in_7_tagen'] is not None else ')'
            m.append(zeile)
        s7 = n['kennzahlen_7_tage']
        teile = [f'{s7["beitraege"]} Beiträge']
        for k, name in (('reichweite', 'Reichweite'), ('impressionen', 'Impressionen'),
                        ('speichern', 'Speichern'), ('teilen', 'Teilen'), ('klicks', 'Klicks'),
                        ('reposts', 'Reposts'), ('zitate', 'Zitate'),
                        ('kommentare', 'Kommentare'), ('interaktionen', 'Interaktionen')):
            if s7.get(k) is not None:
                teile.append(f'{name} {de(s7[k])}')
        if s7.get('anteil_extern') is not None:
            teile.append(f'außerhalb der Follower {de(s7["anteil_extern"] * 100)} %')
        m.append('Letzte 7 Tage: ' + ' · '.join(teile))
        m.append(f'Bewertete Beiträge: {n["datenbasis"]}')
        if netz == 'threads':
            m.append('Hinweis: Bei Threads mit Antwortkette zählt Metricool die eigenen '
                     'Folgebeiträge als Antworten mit.')
        if not n['genug_daten']:
            m.append(f'Zu wenig Signal für Regeln (nötig: mindestens {MIN_DATENBASIS} bewertete '
                     f'Beiträge, zusammen {MIN_REICHWEITE} Reichweite und {MIN_WERT} gewichtete '
                     f'Reaktionen; aktuell {n["datenbasis"]} Beiträge, Reichweite '
                     f'{de(n["reichweite_summe"])}, Reaktionen {de(n["wert_summe"], 1)}). '
                     'Verstärken und Aussetzen ruhen, die Rotation läuft wie gewohnt, die '
                     'Top-Hooks dienen als Vorlage für neue Varianten.')
        m += ['', '### Verstärken (öfter einsetzen, Mechanik variieren)']
        if n['verstaerken']:
            for g in n['verstaerken']:
                extra = []
                for k, name in (('speichern_je_1000', 'Speichern'), ('teilen_je_1000', 'Teilen'),
                                ('klicks_je_1000', 'Klicks')):
                    if g.get(k) is not None:
                        extra.append(f'{name} {de(g[k], 1)}')
                je = f' · je 1.000 Reichweite: {", ".join(extra)}' if extra else ''
                m.append(f'- {DIM_NAME[g["dimension"]]} „{g["wert"]}“: Index {de(g["index"], 2)}'
                         f' aus {g["n"]} Beiträgen{je}')
        else:
            m.append('- keine Einträge')
        m += ['', '### Aussetzen (bis zum Datum auslassen)']
        if n['aussetzen']:
            for g in n['aussetzen']:
                b = g['bis']
                m.append(f'- {DIM_NAME.get(g["dimension"], g["dimension"])} „{g["wert"]}“ bis '
                         f'{b[8:10]}.{b[5:7]}.{b[0:4]} (Index {de(g.get("index"), 2)} aus '
                         f'{g.get("n")} Beiträgen)')
        else:
            m.append('- keine Einträge')
        if n['probe']:
            m += ['', '### Probe nach Pause (einmal einsetzen, dann zählt das neue Ergebnis)']
            for g in n['probe']:
                b = g['probe_bis']
                m.append(f'- {DIM_NAME.get(g["dimension"], g["dimension"])} „{g["wert"]}“ '
                         f'bis {b[8:10]}.{b[5:7]}.')
        m += ['', '### Top-Hooks (Mechanik übernehmen, Wortlaut und Fall neu)']
        m += [_hook_zeile(i, h) for i, h in enumerate(n['top_hooks'], 1)] or ['- keine Einträge']
        m += ['', '### Schwächste Hooks (Mechanik als erste Zeile meiden)']
        m += [_hook_zeile(i, h) for i, h in enumerate(n['schwache_hooks'], 1)] or \
            ['- keine Einträge']
        for dim in DIMENSIONEN[netz]:
            gs = n['gruppen'].get(dim) or []
            if gs:
                m += ['', f'#### Alle Werte: {DIM_NAME[dim]}']
                m += [f'- {g["wert"]}: Index {de(g["index"], 2)} ({g["n"]})' for g in gs]
    return '\n'.join(m) + '\n'


def einlesen(rohdir, ziel, jetzt=None, repo=REPO):
    jetzt = (jetzt or datetime.now(BERLIN)).astimezone(BERLIN)
    heute = jetzt.date()
    os.makedirs(os.path.join(ziel, 'tage'), exist_ok=True)
    roh = rohdaten_lesen(rohdir)
    konten = _json_oder_leer(os.path.join(rohdir, 'konten.json'))
    status = _json_oder_leer(os.path.join(rohdir, 'status.json'))
    alt = _json_oder_leer(os.path.join(ziel, 'auswertung.json'))
    alt_pausen = alt.get('pausen') or {}
    entwicklung = follower_fortschreiben(ziel, heute, konten)
    aus = {'stand': jetzt.isoformat(timespec='minutes'),
           'gueltig_bis': (heute + timedelta(days=3)).isoformat(),
           'gueltig_bis_de': (heute + timedelta(days=3)).strftime('%d.%m.%Y'),
           'feste_vorgaben': FESTE_VORGABEN, 'netze': {}, 'pausen': {}}
    tagesdatei = {'stand': aus['stand'], 'status': status, 'konten': konten, 'beitraege': {}}
    summen = {}
    for netz in NETZE:
        liste = roh[netz]
        zeilen = themen_lesen(repo, netz)
        benutzt = set()
        for b in liste:
            z = _zuordnen(b, zeilen, benutzt)
            if z:
                benutzt.add(id(z))
            b['themen_nr'] = z['nr'] if z else None
            b['format'] = (z['format'] if z else '') or ''
            b['farbe'] = (z['farbe'] if z else '') or ''
            b['pinnwand'] = (z['pinnwand'] if z else '') or ''
            b['variante'] = (z['variante'] if z else '') or ''
            thema = z['thema'] if z else ''
            b['thema'] = thema
            b['hook_typ'] = hook_typ(b['hook'])
            b['hook_laenge'] = _laenge(b['hook']) if b['hook'] else ''
            b['themenfeld'] = (z['feld'] if z and z['feld'] else
                               themenfeld(thema, b['hook'], b['text_anfang']))
        bewerten(liste, jetzt, netz)
        erg, pausen = regeln(netz, liste, heute, alt_pausen)
        aus['pausen'].update(pausen)
        summen[netz] = summen_7_tage(liste, jetzt)
        verb = status.get(netz) or {}
        erg['verbindung'] = {'verbunden': verb.get('verbunden'), 'konto': verb.get('konto') or ''}
        erg['follower'] = entwicklung[netz]
        erg['kennzahlen_7_tage'] = summen[netz]
        erg['videos_im_fenster'] = sum(1 for b in liste if b['art'] == 'Video')
        aus['netze'][netz] = erg
        tagesdatei['beitraege'][netz] = sorted(liste, key=lambda b: b.get('veroeffentlicht') or '')
    verlauf_fortschreiben(ziel, heute, summen, entwicklung)
    with open(os.path.join(ziel, 'tage', f'{heute.isoformat()}.json'), 'w',
              encoding='utf-8') as fh:
        json.dump(tagesdatei, fh, ensure_ascii=False, separators=(',', ':'))
    with open(os.path.join(ziel, 'auswertung.json'), 'w', encoding='utf-8') as fh:
        json.dump(aus, fh, ensure_ascii=False, indent=1)
    md = markdown(aus)
    with open(os.path.join(ziel, 'auswertung.md'), 'w', encoding='utf-8') as fh:
        fh.write(md)
    zusammenfassung = []
    for netz in NETZE:
        n = aus['netze'][netz]
        zusammenfassung.append(
            f'{NETZ_NAME[netz]}: {len(roh[netz])} Beiträge gelesen, {n["datenbasis"]} bewertet, '
            f'{len(n["verstaerken"])} verstärken, {len(n["aussetzen"])} aussetzen, '
            f'Verbindung {n["verbindung"]["verbunden"]}, Follower {n["follower"]["follower"]}')
    print('\n'.join(zusammenfassung))
    return aus


# ------------------------------------------------------------------ Selbsttest
def _beispiel_rohdaten(rohdir, jetzt):
    """Erfundene Beispieldaten nur für den Selbsttest (landen nie im Repo)."""
    import random
    random.seed(7)
    formate_ig = ['Statement-Karussell', 'Gegenüberstellung', 'Nischenmythos entlarven',
                  'Aufzählung', 'Frage an die Zielgruppe']
    hooks = ['Ich habe 70.000 $ verloren. Diese 4 Fehlgriffe nie wieder.',
             'Bist du sicher, dass deine Wallet echt ist?',
             '5 Warnsignale, an denen du einen Krypto-Betrug erkennst',
             'Krypto ist reines Zocken. Sagt wer?',
             '12 Wörter entscheiden über deine Bitcoin']
    ig, th, pi = [], [], []
    themen = ['# Themenliste Instagram (Selbsttest)', '']
    for i in range(15):
        t = jetzt - timedelta(days=i + 1, hours=random.randint(0, 3))
        fmt = formate_ig[i % 5]
        themen.append(f'- {i + 1} | {t:%d.%m.%Y} | {fmt} | Beispielthema {i + 1}')
        stark = fmt == 'Aufzählung'
        schwach = fmt == 'Frage an die Zielgruppe'
        reach = random.randint(800, 1500) * (2 if stark else 1)
        ig.append({'id': f'ig{i}', 'publishedAt': t.isoformat(), 'caption': hooks[(i * 2) % 5],
                   'mediaType': 'CAROUSEL_ALBUM', 'metrics': {
                       'reach': reach, 'saved': 40 if stark else (1 if schwach else 10),
                       'shares': 15 if stark else (0 if schwach else 4),
                       'comments': 3, 'likes': 30}})
    for i in range(10):
        t = jetzt - timedelta(days=i + 1, hours=1)
        th.append({'postId': f'th{i}', 'publicationDate': {'dateTime': t.strftime(
            '%Y-%m-%dT%H:%M:%S'), 'timezone': 'Europe/Berlin'}, 'text': hooks[i % 5],
            'views': 1000 + i * 50, 'likes': 5, 'replies': 8 if i % 2 else 1,
            'reposts': 2, 'quotes': 1, 'shares': 1})
    pi_ids = ['PIPO02', 'PIPO03', 'PIPO05', 'PIPO07', 'PIPO08', 'PIPO09', 'PIPO10', 'PIPO11']
    for i in range(8):   # Pinterest im Zeilenformat von Metricool Analytics (UTC-Zeitstempel)
        t = (jetzt - timedelta(days=i + 2)).astimezone(timezone.utc)
        pi.append([t.strftime('%Y%m%d%H%M%S'), hooks[i % 5], f'pi{i}',
                   f'https://www.pinterest.com/pin/pi{i}', str(400 + 30 * i), str(i), '9.0', '2'])
    pi = {'metrics': pi_ids, 'antwort': {'rows': pi}}
    repo = os.path.join(os.path.dirname(rohdir), 'repo')
    os.makedirs(repo, exist_ok=True)
    open(os.path.join(repo, 'themen.md'), 'w', encoding='utf-8').write('\n'.join(themen) + '\n')
    json.dump({'data': ig}, open(os.path.join(rohdir, 'instagram_posts.json'), 'w'))
    json.dump({'posts': th}, open(os.path.join(rohdir, 'threads_posts.json'), 'w'))
    json.dump(pi, open(os.path.join(rohdir, 'pinterest_pins.json'), 'w'))
    json.dump({'instagram': {'follower': 1200}, 'threads': {'follower': 300},
               'pinterest': {'follower': 90}}, open(os.path.join(rohdir, 'konten.json'), 'w'))
    json.dump({'instagram': {'verbunden': True, 'konto': '_chrisalcatrez_'},
               'threads': {'verbunden': True}, 'pinterest': {'verbunden': False}},
              open(os.path.join(rohdir, 'status.json'), 'w'))


def selbsttest():
    tmp = tempfile.mkdtemp(prefix='kennzahlen-test-')
    rohdir, ziel = os.path.join(tmp, 'roh'), os.path.join(tmp, 'kennzahlen')
    os.makedirs(rohdir)
    jetzt = datetime.now(BERLIN).replace(second=0, microsecond=0)
    _beispiel_rohdaten(rohdir, jetzt)
    repo = os.path.join(tmp, 'repo')
    aus = einlesen(rohdir, ziel, jetzt, repo=repo)
    ig = aus['netze']['instagram']
    assert ig['datenbasis'] == 15, ig['datenbasis']
    assert any(g['wert'] == 'Aufzählung' for g in ig['verstaerken']), ig['verstaerken']
    assert any(g['wert'] == 'Frage an die Zielgruppe' for g in ig['aussetzen']), ig['aussetzen']
    assert aus['netze']['threads']['datenbasis'] == 10
    assert aus['netze']['pinterest']['datenbasis'] == 8
    assert aus['netze']['pinterest']['verbindung']['verbunden'] is False
    assert aus['netze']['instagram']['follower']['follower'] == 1200
    # zweiter Lauf am Folgetag: Pausen bleiben, Follower-Entwicklung entsteht
    json.dump({'instagram': {'follower': 1215}}, open(os.path.join(rohdir, 'konten.json'), 'w'))
    aus2 = einlesen(rohdir, ziel, jetzt + timedelta(days=1), repo=repo)
    assert aus2['netze']['instagram']['follower']['zum_vortag'] == 15
    for p in aus['pausen']:
        assert p in aus2['pausen'], p
    md = open(os.path.join(ziel, 'auswertung.md'), encoding='utf-8').read()
    sys.path.insert(0, HIER)
    try:
        from gen import check_text
        treffer = check_text('auswertung.md', md)
        assert not treffer, treffer
    except ImportError:
        pass
    print('SELBSTTEST OK', tmp)
    return tmp


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    sub = ap.add_subparsers(dest='befehl', required=True)
    e = sub.add_parser('einlesen')
    e.add_argument('--roh', required=True, help='Ordner mit den Metricool-Antworten')
    e.add_argument('--ziel', default=os.path.join(REPO, 'kennzahlen'))
    e.add_argument('--jetzt', help='ISO-Zeit, nur für Tests')
    sub.add_parser('selbsttest')
    a = ap.parse_args()
    if a.befehl == 'selbsttest':
        selbsttest()
    else:
        jetzt = datetime.fromisoformat(a.jetzt) if a.jetzt else None
        einlesen(a.roh, a.ziel, jetzt)


if __name__ == '__main__':
    main()
