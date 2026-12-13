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
  auswertung.json        Stellschraube des Tages, Grundrichtung, Vorbilder, Fenster 28 und 7 Tage
  auswertung.md          dasselbe zum Lesen
"""
import argparse
import csv
import glob
import json
import math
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
FENSTER_TAGE = {'instagram': 90, 'threads': 90, 'pinterest': 90}   # Abruf, Vorbild-Fenster
HAUPT_TAGE = 28             # Hauptfenster: Themen, Formate, Grundrichtung (Vorgabe Chris)
SCHNELL_TAGE = 7            # schnelles Fenster: Hooks und Einstiege (Vorgabe Chris)
MIN_ALTER_STD = 20          # jüngere Beiträge haben unvollständige Zahlen
SIGNAL = {                  # Mindest-Signal je Fenster, sonst ruhen die Regeln dieses Fensters
    'haupt': {'n': 6, 'reichweite': 300, 'wert': 15},
    'schnell': {'n': 3, 'reichweite': 100, 'wert': 5},
}
MIN_DATENBASIS = SIGNAL['haupt']['n']
MIN_REICHWEITE = SIGNAL['haupt']['reichweite']
MIN_WERT = SIGNAL['haupt']['wert']
GLAETTUNG = 50              # Zuschlag auf die Reichweite bei der Quote je 1.000
INDEX_MAX = 5.0             # Obergrenze des Index
GRUNDRICHTUNG_TAGE = 7      # eine Grundrichtungs-Änderung gilt 7 Tage, höchstens eine je Plattform
SPERRE_TAGE = 14            # Stellschraube mit schwächerem Ergebnis ruht so lange
VORBILD_ANZAHL = 3
VORBILD_MIN_BASIS = 20      # Vorbilder brauchen mindestens so viel Reichweite ...
VORBILD_MIN_WERT = 3        # ... oder so viel gewichtete Reaktionen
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
             'feld': '', 'variante': '', 'farbe': '', 'pinnwand': '',
             'zahlen': next((x[len('Zahlen:'):].strip() for x in sp
                             if x.startswith('Zahlen:')), '')}
        sp = [x for x in sp if not x.startswith('Zahlen:')]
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
        'text_anfang': str(text)[:800],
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
    """Index je Beitrag: 1,0 = Median der Plattform über alle bewerteten Beiträge (bis 90 Tage)."""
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
        b['im_haupt'] = bool(b['bewertet'] and alter <= HAUPT_TAGE * 24)
        b['im_schnell'] = bool(b['bewertet'] and alter <= SCHNELL_TAGE * 24)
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


def _median(xs):
    xs = [x for x in xs if x is not None]
    return statistics.median(xs) if xs else None


def signal(bs, art):
    """Reicht das Signal in einem Fenster für Entscheidungen?"""
    s = SIGNAL[art]
    basis = sum(b['basis'] or 0 for b in bs)
    wert = sum(b['wert'] or 0 for b in bs)
    return {'beitraege': len(bs), 'reichweite_summe': round(basis), 'wert_summe': round(wert, 1),
            'mindestens': dict(s),
            'genug': len(bs) >= s['n'] and basis >= s['reichweite'] and wert >= s['wert']}


def gruppen(feld, dimension):
    """Gruppenwerte eines Fensters; faktor = Median-Index der Gruppe / Median-Index des Fensters."""
    ref = _median(b.get('index') for b in feld)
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
        idx = round(statistics.median(b['index'] for b in bs), 2)
        aus.append({
            'dimension': dimension, 'wert': w, 'n': len(bs), 'index': idx,
            'faktor': round(idx / ref, 2) if ref else None,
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
HOOK_DIM = ['hook_typ', 'hook_laenge']          # schnelles Fenster (7 Tage)
GRUND_DIM = {'instagram': ['format', 'themenfeld'],                 # Hauptfenster (28 Tage)
             'threads': ['format', 'themenfeld', 'variante'],
             'pinterest': ['format', 'farbe', 'themenfeld']}
DIM_NAME = {'format': 'Format', 'hook_typ': 'Hook-Mechanik', 'themenfeld': 'Themenfeld',
            'variante': 'Variante', 'farbe': 'Farbe', 'art': 'Art', 'pinnwand': 'Pinnwand',
            'hook_laenge': 'Hook-Länge', 'merkmal': 'Merkmal'}

# ------------------------------------------------------------------ Vorbilder
NUTZWERT = re.compile(r'checkliste|warnsignal|warnzeichen|regel|schritt|so erkennst|'
                      r'daran erkennst|merk dir|achte auf|merkzettel|prüfpunkt', re.I)
LISTENZEILE = re.compile(r'^\s*(\d{1,2}[.)]|[-•→✓✗]|[①-⑨])\s*\S')


def merkmale(b):
    """Aufbau-, Hook- und Nutzwert-Merkmale eines Beitrags aus erster Zeile und Textanfang."""
    hook = b.get('hook') or ''
    text = b.get('text_anfang') or hook
    rest = text[len(hook):] if text.startswith(hook) else text
    m = []
    woerter = len(hook.split())
    if re.search(r'\d', hook):
        m.append('Zahl in der ersten Zeile')
        if re.search(r'[$€]|\bEuro\b|\bDollar\b|\bUSD\b', hook, re.I):
            m.append('Geldbetrag in der ersten Zeile')
    if 0 < woerter <= 7:
        m.append('erste Zeile bis 7 Wörter')
    if re.match(r'^(Ich|Mein|Meine|Mir|Mich)\b', hook):
        m.append('Ich-Form im Einstieg')
    if hook.endswith('?'):
        m.append('Frage als Einstieg')
    if sum(1 for z in text.splitlines() if LISTENZEILE.match(z)) >= 2:
        m.append('Liste im Text')
    if '?' in rest:
        m.append('Frage im Text')
    ohne_nummern = re.sub(r'(?m)^\s*(\d{1,2}[.)]|[-•→✓✗])\s*', '', text)
    saetze = [s for s in re.split(r'(?<!\d)[.!?]+(?!\d)|\n+', ohne_nummern) if s.strip()]
    wps = round(statistics.mean(len(s.split()) for s in saetze), 1) if saetze else None
    if wps is not None and wps <= 10 and len(saetze) >= 2:
        m.append('kurze Sätze')
    if NUTZWERT.search(text):
        m.append('Nutzwert zum Aufheben')
    return m, wps


TREIBER = [('basis', 'Reichweite', 'erste Zeile und Thema haben Reichweite gebracht'),
           ('speichern', 'Speichern', 'Mehrwert zum Aufheben'),
           ('teilen', 'Teilen', 'Weiterleitungswert'),
           ('klicks', 'Klicks', 'Neugier auf mehr'),
           ('pin_klicks', 'Pin-Klicks', 'Neugier auf mehr'),
           ('kommentare', 'Kommentare bzw. Antworten', 'Gesprächsanlass'),
           ('reposts_zitate', 'Reposts und Zitate', 'Haltung, die man zitieren will')]


def _je_1000(b, key):
    k = b['kennzahlen']
    if key == 'reposts_zitate':
        if 'reposts' not in k and 'zitate' not in k:
            return None
        v = k.get('reposts', 0) + k.get('zitate', 0)
    elif key in k:
        v = k[key]
    else:
        return None
    return v * 1000 / ((b['basis'] or 0) + GLAETTUNG)


def treiber(b, feld):
    """Welche Kennzahl hat den Beitrag getragen (mindestens 1,3-fach des Plattform-Schnitts)?"""
    erg = []
    for key, name, bedeutung in TREIBER:
        if key == 'basis':
            ref = _median(x['basis'] for x in feld)
            if b['basis'] is None or ref is None:
                continue
            faktor = (b['basis'] + 20) / (ref + 20)
        else:
            v = _je_1000(b, key)
            refs = [r for r in (_je_1000(x, key) for x in feld) if r is not None]
            if v is None or not refs:
                continue
            faktor = (v + 0.5) / (statistics.mean(refs) + 0.5)
        if faktor >= 1.3:
            erg.append({'kennzahl': name, 'faktor': round(faktor, 1), 'bedeutung': bedeutung})
    return sorted(erg, key=lambda x: -x['faktor'])[:3]


def vorbilder(feld):
    """Die zahlenmäßig stärksten bisherigen Beiträge mit dem, was dort funktioniert hat."""
    kand = [b for b in feld if (b['basis'] or 0) >= VORBILD_MIN_BASIS
            or (b['wert'] or 0) >= VORBILD_MIN_WERT]
    kand.sort(key=lambda b: (-b['index'], -(b['wert'] or 0), -(b['basis'] or 0)))
    aus = []
    for b in kand[:VORBILD_ANZAHL]:
        mk, wps = merkmale(b)
        k = b['kennzahlen']
        aus.append({
            'hook': b['hook'], 'veroeffentlicht': b['veroeffentlicht'], 'link': b['link'],
            'format': b.get('format') or '', 'thema': b.get('thema') or '',
            'themenfeld': b['themenfeld'], 'hook_typ': b['hook_typ'],
            'hook_woerter': len((b['hook'] or '').split()), 'merkmale': mk,
            'woerter_je_satz': wps, 'treiber': treiber(b, feld), 'index': b['index'],
            'reichweite': b['basis'], 'speichern': k.get('speichern'), 'teilen': k.get('teilen'),
            'klicks': k.get('klicks'), 'pin_klicks': k.get('pin_klicks'),
            'kommentare': k.get('kommentare'), 'reposts': k.get('reposts'),
            'zitate': k.get('zitate'),
        })
    return aus


def muster(vbs, feld):
    """Merkmale, die mindestens zwei Vorbilder teilen und die übrigen Beiträge seltener haben."""
    if len(vbs) < 2 or not feld:
        return []
    alle = [merkmale(b)[0] for b in feld]
    erg = []
    zaehl = {}
    for v in vbs:
        for x in set(v['merkmale']):
            zaehl[x] = zaehl.get(x, 0) + 1
    for x, n in zaehl.items():
        anteil = sum(1 for m in alle if x in m) / len(alle)
        if n >= 2 and n / len(vbs) >= anteil + 0.2:
            erg.append({'merkmal': x, 'vorbilder': n, 'anteil_alle': round(anteil, 2),
                        'abstand': round(n / len(vbs) - anteil, 2)})
    for dim in ('format', 'themenfeld', 'hook_typ'):
        werte = [v[dim] for v in vbs if v.get(dim)]
        for w in sorted(set(werte)):
            if werte.count(w) >= 2:
                anteil = sum(1 for b in feld if b.get(dim) == w) / len(feld)
                erg.append({'merkmal': f'{DIM_NAME[dim]} „{w}“', 'vorbilder': werte.count(w),
                            'anteil_alle': round(anteil, 2),
                            'abstand': round(werte.count(w) / len(vbs) - anteil, 2)})
    return sorted(erg, key=lambda e: (-e['abstand'], -e['vorbilder']))


# ------------------------------------------------------------------ 1-%-Stellschraube
MERKMAL_ANWEISUNG = {
    'Zahl in der ersten Zeile': 'Erste Zeile mit einer konkreten Zahl aus Chris’ Fakten '
                                'oder einem freigegebenen Fall.',
    'Geldbetrag in der ersten Zeile': 'Erste Zeile mit einem konkreten Geldbetrag '
                                      '(Verlust oder Schaden).',
    'erste Zeile bis 7 Wörter': 'Erste Zeile auf höchstens 7 Wörter kürzen.',
    'Ich-Form im Einstieg': 'Einstieg in Ich-Form mit Chris’ eigener Erfahrung.',
    'Frage als Einstieg': 'Erste Zeile als Frage an die Leser.',
    'Liste im Text': 'Kern des Beitrags als kurze nummerierte Liste.',
    'Frage im Text': 'Eine Frage an die Leser in den Text nehmen.',
    'kurze Sätze': 'Sätze auf höchstens 10 Wörter kürzen.',
    'Nutzwert zum Aufheben': 'Ein Element zum Aufheben einbauen: Warnsignal, Regel oder '
                             'Prüfpunkt.',
}
REIHENFOLGE = ['Grundrichtung', 'Hook-Mechanik', 'Einstieg', 'Vorbild-Element']
UMFANG = ('genau ein neuer Beitrag dieses Laufs (der früheste); alles andere folgt '
          'unverändert Rotation, Bauplan, Stimme und Design')
UMFANG_GRUND = ('genau ein Rotationsplatz in den nächsten 7 Tagen (zusätzlich bzw. '
                'übersprungen); alles andere folgt unverändert Rotation, Bauplan, Stimme und Design')
MARKER = re.compile(r'(Stellschraube|Grundrichtung)\s+([^·|]+?)\s*(?:·|$)')


def _kand_grundrichtung(netz, haupt, sig, gesperrt):
    """Höchstens eine Stufe öfter oder seltener, nur aus dem 28-Tage-Fenster."""
    if not sig['genug']:
        return None
    beste = None
    for dim in GRUND_DIM[netz]:
        for g in gruppen(haupt, dim):
            f = g['faktor']
            if not f:
                continue
            if g['n'] >= 2 and f >= 1.2:
                richtung = '+1'
            elif g['n'] >= 3 and f <= 0.7:
                richtung = '-1'
            else:
                continue
            schl = f'{dim}={g["wert"]} {richtung}'
            if schl in gesperrt:
                continue
            abw = abs(math.log(f))
            if beste is None or abw > beste[0]:
                beste = (abw, dim, g, richtung, schl)
    if not beste:
        return None
    _, dim, g, richtung, schl = beste
    wort = 'öfter' if richtung == '+1' else 'seltener'
    if dim == 'themenfeld':
        mitte = ('in den nächsten 7 Tagen genau ein Beitrag mehr zu diesem Themenfeld'
                 if richtung == '+1' else
                 'in den nächsten 7 Tagen genau ein Beitrag weniger dazu; danach wie gewohnt, '
                 'ganz raus fällt es nie')
        schluss = 'Wiederholungsfristen, Format und Stil bleiben.'
    else:
        mitte = ('in den nächsten 7 Tagen genau ein zusätzlicher Einsatz statt eines '
                 'Rotationsplatzes' if richtung == '+1' else
                 'beim nächsten Rotationsplatz dieses Formats einmal überspringen, der Platz '
                 'geht an das nächste Rotationsformat; danach läuft es normal weiter, ganz raus '
                 'fällt es nie')
        schluss = 'Alles andere folgt der Rotation.'
    return {'art': 'Grundrichtung', 'dimension': dim, 'wert': g['wert'], 'richtung': richtung,
            'schluessel': schl,
            'anweisung': f'{DIM_NAME[dim]} „{g["wert"]}“ eine Stufe {wort}: {mitte}. {schluss}',
            'beleg': f'28 Tage: Index {de(g["index"], 2)}, das {de(g["faktor"], 2)}-Fache des '
                     f'Medians, aus {g["n"]} Beiträgen',
            'fenster': '28 Tage'}


def _kand_hook(dim, schnell, sig, gesperrt):
    """Hook-Mechanik oder Einstiegslänge, nur aus dem 7-Tage-Fenster."""
    if not sig['genug']:
        return None
    for g in gruppen(schnell, dim):
        if g['n'] < 2 or not g['faktor'] or g['faktor'] < 1.15:
            continue
        schl = f'{dim}={g["wert"]}'
        if schl in gesperrt:
            continue
        if dim == 'hook_typ':
            art = 'Hook-Mechanik'
            anw = (f'Erste Zeile mit der Mechanik „{g["wert"]}“, neuer Fall, eigener Wortlaut; '
                   'Format, Thema, Aufbau und Länge des Beitrags bleiben.')
        else:
            art = 'Einstieg'
            anw = (f'Erste Zeile im Bereich „{g["wert"]}“ halten und dafür schärfer formulieren; '
                   'alles danach bleibt.')
        return {'art': art, 'dimension': dim, 'wert': g['wert'], 'schluessel': schl,
                'anweisung': anw,
                'beleg': f'7 Tage: Index {de(g["index"], 2)}, das {de(g["faktor"], 2)}-Fache des '
                         f'Medians, aus {g["n"]} Beiträgen',
                'fenster': '7 Tage'}
    return None


def _kand_vorbild(vbs, mus, feld, gesperrt):
    """Ein einzelnes Element der Vorbilder übernehmen."""
    if not vbs or not feld:
        return None
    kandidaten = [e['merkmal'] for e in mus if e['merkmal'] in MERKMAL_ANWEISUNG]
    if not kandidaten:
        alle = [merkmale(b)[0] for b in feld]
        for x in vbs[0]['merkmale']:
            anteil = sum(1 for m in alle if x in m) / len(alle)
            if x in MERKMAL_ANWEISUNG and anteil <= 0.5:
                kandidaten.append(x)
    for x in kandidaten:
        schl = f'merkmal={x}'
        if schl in gesperrt:
            continue
        return {'art': 'Vorbild-Element', 'dimension': 'merkmal', 'wert': x, 'schluessel': schl,
                'anweisung': MERKMAL_ANWEISUNG[x] + ' Alles andere bleibt wie in Rotation und '
                                                    'Bauplan.',
                'beleg': f'Vorbild 1 „{vbs[0]["hook"][:70]}“ (Index {de(vbs[0]["index"], 2)})',
                'fenster': 'Vorbilder'}
    return None


def stellschraube_waehlen(kand, verlauf, heute):
    """Genau eine Stellschraube je Tag; am selben Tag bleibt sie gleich."""
    heute_s = heute.isoformat()
    eigene = [v for v in verlauf if v.get('datum') == heute_s]
    if eigene:
        return eigene[-1], False
    frueher = [v for v in verlauf if v.get('datum', '') < heute_s]
    gestern = frueher[-1]['art'] if frueher else None
    reihe = [a for a in REIHENFOLGE if a != gestern] + ([gestern] if gestern in REIHENFOLGE else [])
    for art in reihe:
        if kand.get(art):
            return dict(kand[art], datum=heute_s,
                        umfang=UMFANG_GRUND if art == 'Grundrichtung' else UMFANG), True
    return {'art': 'keine', 'datum': heute_s, 'dimension': '', 'wert': '', 'schluessel': '',
            'anweisung': 'Heute keine Stellschraube: zu wenig belastbare Zahlen. Rotation, Bauplan '
                         'und Stil bleiben unverändert.',
            'beleg': '', 'fenster': '', 'umfang': ''}, True


def stellschrauben_ergebnisse(haupt, feld):
    """Wie haben Beiträge mit Stellschraube oder Grundrichtung abgeschnitten?"""
    ref = _median(b['index'] for b in haupt) or _median(b['index'] for b in feld)
    gr = {}
    for b in feld:
        m = MARKER.search(b.get('zahlen_marker') or '')
        if m and b.get('index') is not None and not m[2].endswith(' -1'):
            gr.setdefault(m[2], []).append(b)   # übersprungene Plätze lassen sich nie messen
    erg = []
    for schl, bs in sorted(gr.items()):
        f = round(statistics.median(b['index'] for b in bs) / ref, 2) if ref else None
        if len(bs) < 2 or f is None:
            status = 'offen'
        elif f >= 1.1:
            status = 'trägt'
        elif f <= 0.8:
            status = 'schwächer'
        else:
            status = 'neutral'
        erg.append({'schluessel': schl, 'beitraege': len(bs), 'faktor': f, 'status': status})
    return erg


def _kurz(b):
    k = b['kennzahlen']
    return {'hook': b['hook'], 'hook_typ': b['hook_typ'], 'format': b.get('format') or '',
            'themenfeld': b['themenfeld'], 'index': b['index'],
            'veroeffentlicht': b['veroeffentlicht'], 'link': b['link'],
            'speichern': k.get('speichern'), 'teilen': k.get('teilen'),
            'klicks': k.get('klicks'), 'reichweite': b['basis']}


def regeln(netz, liste, heute, zustand):
    """Vorbilder, Fenster 28/7 Tage und genau eine Stellschraube für eine Plattform."""
    feld = [b for b in liste if b.get('bewertet') and b.get('index') is not None]
    haupt = [b for b in feld if b.get('im_haupt')]
    schnell = [b for b in feld if b.get('im_schnell')]
    sig_h, sig_s = signal(haupt, 'haupt'), signal(schnell, 'schnell')
    heute_s = heute.isoformat()

    gesperrt_alle = {k: v for k, v in (zustand.get('gesperrt') or {}).items() if v >= heute_s}
    ergebnisse = stellschrauben_ergebnisse(haupt, feld)
    for e in ergebnisse:
        schl = f'{netz}|{e["schluessel"]}'
        if e['status'] == 'schwächer' and schl not in gesperrt_alle:
            gesperrt_alle[schl] = (heute + timedelta(days=SPERRE_TAGE)).isoformat()
    gesperrt = {k.split('|', 1)[1] for k in gesperrt_alle if k.startswith(netz + '|')}

    vbs = vorbilder(feld)
    mus = muster(vbs, feld)

    grund = (zustand.get('grundrichtung') or {}).get(netz)
    if grund and grund.get('bis', '') < heute_s:
        grund = None
    verlauf = list((zustand.get('verlauf') or {}).get(netz) or [])
    kand = {'Grundrichtung': (None if grund else
                              _kand_grundrichtung(netz, haupt, sig_h, gesperrt)),
            'Hook-Mechanik': _kand_hook('hook_typ', schnell, sig_s, gesperrt),
            'Einstieg': _kand_hook('hook_laenge', schnell, sig_s, gesperrt),
            'Vorbild-Element': _kand_vorbild(vbs, mus, feld, gesperrt)}
    schraube, neu = stellschraube_waehlen(kand, verlauf, heute)
    if neu:
        verlauf.append(schraube)
        if schraube['art'] == 'Grundrichtung':
            grund = {k: schraube[k] for k in ('dimension', 'wert', 'richtung', 'schluessel',
                                              'anweisung', 'beleg')}
            grund.update(seit=heute_s,
                         bis=(heute + timedelta(days=GRUNDRICHTUNG_TAGE - 1)).isoformat())

    top7 = sorted(schnell, key=lambda b: -b['index'])
    quelle_hooks = '7 Tage'
    if len(top7) < 3:
        top7, quelle_hooks = sorted(haupt, key=lambda b: -b['index']), '28 Tage'
    erg = {
        'datenbasis': len(feld), 'genug_daten': sig_h['genug'],
        'reichweite_summe': sig_h['reichweite_summe'], 'wert_summe': sig_h['wert_summe'],
        'stellschraube': schraube,
        'grundrichtung_aktiv': grund,
        'vorbilder': vbs, 'muster': mus,
        'fenster_28': {'signal': sig_h,
                       'gruppen': {d: gruppen(haupt, d) for d in DIMENSIONEN[netz]
                                   if d not in HOOK_DIM}},
        'fenster_7': {'signal': sig_s,
                      'gruppen': {d: gruppen(schnell, d) for d in HOOK_DIM
                                  if d in DIMENSIONEN[netz] or d == 'hook_typ'},
                      'quelle_hooks': quelle_hooks,
                      'top_hooks': [_kurz(b) for b in top7[:5]],
                      'schwache_hooks': ([_kurz(b) for b in top7[-3:][::-1]]
                                         if len(top7) >= 4 else [])},
        'stellschrauben_ergebnisse': ergebnisse,
        'bewaehrt': [e['schluessel'] for e in ergebnisse if e['status'] == 'trägt'],
        'gesperrt': sorted([{'schluessel': k.split('|', 1)[1], 'bis': v}
                            for k, v in gesperrt_alle.items() if k.startswith(netz + '|')],
                           key=lambda x: x['schluessel']),
    }
    neu_zustand = {'verlauf': verlauf[-60:], 'grundrichtung': grund,
                   'gesperrt': {k: v for k, v in gesperrt_alle.items()
                                if k.startswith(netz + '|')}}
    return erg, neu_zustand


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
GRUNDREGELN = [
    '1 % pro Tag: je Plattform und Tag genau eine kleine Stellschraube, umgesetzt in genau '
    'einem neuen Beitrag. Kein Format- oder Stilwechsel auf einen Schlag; Qualität vor '
    'Optimierung.',
    'Hauptfenster 28 Tage: allein hier fallen Entscheidungen zu Themen, Formaten und '
    'Grundrichtung, höchstens eine Stufe (ein Einsatz mehr oder weniger in 7 Tagen), höchstens '
    'eine solche Änderung je Plattform und Woche; ein Format fällt nie ganz raus.',
    'Schnelles Fenster 7 Tage: allein für Hooks und Einstiege (Hook-Mechanik, Länge der ersten '
    'Zeile).',
    'Vorbilder: die zahlenmäßig stärksten bisherigen Beiträge (bis 90 Tage) zeigen, was '
    'funktioniert hat; neue Beiträge halten mindestens deren Standard in Verständlichkeit und '
    'Nutzwert, ohne ihren Wortlaut zu kopieren.',
    'Jede Stellschraube wird nachgemessen: trägt sie, bleibt sie als bewährte Option; schneidet '
    'sie schwächer ab, ruht sie 14 Tage.',
]


def _datum_kurz(iso):
    return f'{iso[8:10]}.{iso[5:7]}.' if iso else ''


def _hook_zeile(i, h):
    teile = [f'Index {de(h["index"], 2)}']
    for k, name in (('speichern', 'Speichern'), ('teilen', 'Teilen'), ('klicks', 'Klicks')):
        if h.get(k) is not None:
            teile.append(f'{de(h[k])} {name}')
    if h.get('reichweite'):
        teile.append(f'Reichweite {de(h["reichweite"])}')
    fmt = f' · {h["format"]}' if h.get('format') else ''
    return (f'{i}. „{h["hook"]}“ · {h["hook_typ"]}{fmt} · {_datum_kurz(h.get("veroeffentlicht"))}'
            f' · ' + ', '.join(teile))


def _signal_zeile(name, s):
    mi = s['mindestens']
    zustand = 'reicht' if s['genug'] else 'reicht für Entscheidungen bislang nur teilweise'
    return (f'Signal {name}: {s["beitraege"]} Beiträge, Reichweite {de(s["reichweite_summe"])}, '
            f'gewichtete Reaktionen {de(s["wert_summe"], 1)} (nötig: {mi["n"]} Beiträge, '
            f'{de(mi["reichweite"])} Reichweite, {de(mi["wert"])} Reaktionen) – {zustand}.')


def _gruppen_zeilen(gs):
    return [f'- {g["wert"]}: Index {de(g["index"], 2)}'
            + (f', {de(g["faktor"], 2)}-fach des Medians' if g.get('faktor') else '')
            + f' ({g["n"]})' for g in gs]


def markdown(aus):
    s = aus['stand']
    stand = f'{s[8:10]}.{s[5:7]}.{s[0:4]} {s[11:16]}'
    m = ['# Auswertung der Zahlen (automatisch, täglich)', '',
         f'Stand: {stand} Uhr deutscher Zeit · gültig bis {aus["gueltig_bis_de"]}', '',
         '## Grundregeln (Vorgabe von Chris)', '']
    m += [f'- {r}' for r in aus['grundregeln']]
    m += ['', 'Bewertung je Beitrag: Speichern und Teilen (Gewicht 3), Klicks, Reposts und Zitate '
          '(2), Kommentare (1), Likes (0,25), gemessen je 1.000 Reichweite; dazu die Reichweite '
          'selbst und der Anteil außerhalb der Follower. Index 1,0 = Median der Plattform. '
          'Bewertet werden Beiträge ab 20 Stunden Alter.', '',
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
        m.append(f'Bewertete Beiträge (bis 90 Tage): {n["datenbasis"]}')
        if netz == 'threads':
            m.append('Hinweis: Metricool zählt bei Threads die eigenen Folgebeiträge einer '
                     'Antwortkette als Antworten mit. Diese werden abgezogen (Angabe „eigene '
                     'Antworten N“ in der Themenliste; ohne Angabe gelten bei Format Thread oder '
                     'ab 4 Antworten alle als eigene).')

        st = n['stellschraube']
        m += ['', '### Stellschraube heute (genau eine, in genau einem neuen Beitrag)']
        if st['art'] == 'keine':
            m.append(f'- {st["anweisung"]}')
        else:
            m.append(f'- Art: {st["art"]} (Fenster {st["fenster"]})')
            m.append(f'- Anweisung: {st["anweisung"]}')
            m.append(f'- Beleg: {st["beleg"]}')
            m.append(f'- Umfang: {st["umfang"]}')
            wort = 'Grundrichtung' if st['art'] == 'Grundrichtung' else 'Stellschraube'
            m.append(f'- Vermerk in der Themenliste: „Zahlen: {wort} {st["schluessel"]}“')
        g = n['grundrichtung_aktiv']
        m += ['', '### Grundrichtung (aus 28 Tagen, gilt 7 Tage)']
        if g:
            m.append(f'- {g["anweisung"]} Gilt vom {_datum_kurz(g["seit"])} bis '
                     f'{_datum_kurz(g["bis"])} – Vermerk: „Zahlen: Grundrichtung '
                     f'{g["schluessel"]}“')
        else:
            m.append('- keine aktive Änderung: Rotation wie gewohnt')

        m += ['', '### Vorbilder (stärkste bisherige Beiträge, bis 90 Tage)']
        if not n['vorbilder']:
            m.append(f'- bislang kein Beitrag mit mindestens {VORBILD_MIN_BASIS} Reichweite oder '
                     f'{VORBILD_MIN_WERT} gewichteten Reaktionen')
        for i, vb in enumerate(n['vorbilder'], 1):
            kz = [f'Index {de(vb["index"], 2)}', f'Reichweite {de(vb["reichweite"])}']
            for k, name in (('speichern', 'Speichern'), ('teilen', 'Teilen'),
                            ('klicks', 'Klicks'), ('pin_klicks', 'Pin-Klicks'),
                            ('kommentare', 'Kommentare'), ('reposts', 'Reposts'),
                            ('zitate', 'Zitate')):
                if vb.get(k):
                    kz.append(f'{name} {de(vb[k])}')
            m.append(f'{i}. „{vb["hook"]}“ ({_datum_kurz(vb["veroeffentlicht"])}) · '
                     + ', '.join(kz))
            thema = vb['thema'] or 'ohne Zuordnung'
            m.append(f'   - Thema: {vb["themenfeld"]} · {thema}'
                     + (f' · Format: {vb["format"]}' if vb['format'] else ''))
            m.append(f'   - Hook: {vb["hook_typ"]}, {vb["hook_woerter"]} Wörter')
            aufbau = ', '.join(vb['merkmale']) or 'ohne besondere Merkmale'
            m.append(f'   - Aufbau und Nutzwert: {aufbau}')
            if vb.get('woerter_je_satz'):
                m.append(f'   - Verständlichkeit: im Schnitt {de(vb["woerter_je_satz"], 1)} '
                         'Wörter je Satz')
            if vb['treiber']:
                m.append('   - Getragen hat: ' + '; '.join(
                    f'{t["kennzahl"]} {de(t["faktor"], 1)}-fach des Schnitts '
                    f'({t["bedeutung"]})' for t in vb['treiber']))
            else:
                m.append('   - Getragen hat: Mischung ohne einzelne herausragende Kennzahl')
        if n['muster']:
            m.append('- Gemeinsame Muster: ' + '; '.join(
                f'{e["merkmal"]} ({e["vorbilder"]} Vorbilder, sonst '
                f'{de(e["anteil_alle"] * 100)} %)' for e in n['muster']))

        f28 = n['fenster_28']
        m += ['', '### Hauptfenster 28 Tage (Themen, Formate, Grundrichtung)',
              _signal_zeile('28 Tage', f28['signal'])]
        for dim, gs in f28['gruppen'].items():
            if gs:
                m += [f'#### {DIM_NAME[dim]}'] + _gruppen_zeilen(gs)

        f7 = n['fenster_7']
        m += ['', '### Schnelles Fenster 7 Tage (Hooks und Einstiege)',
              _signal_zeile('7 Tage', f7['signal'])]
        titel = 'Top-Hooks' + (' (aus 28 Tagen, da in 7 Tagen zu wenige)'
                               if f7['quelle_hooks'] == '28 Tage' else '')
        m += [f'#### {titel}: Mechanik übernehmen, Wortlaut und Fall neu']
        m += [_hook_zeile(i, h) for i, h in enumerate(f7['top_hooks'], 1)] or ['- keine Einträge']
        if f7['schwache_hooks']:
            m += ['#### Schwächste Hooks: Mechanik als erste Zeile meiden, solange eine stärkere '
                  'Wahl möglich ist']
            m += [_hook_zeile(i, h) for i, h in enumerate(f7['schwache_hooks'], 1)]
        for dim, gs in f7['gruppen'].items():
            if gs:
                m += [f'#### {DIM_NAME[dim]}'] + _gruppen_zeilen(gs)

        m += ['', '### Ergebnisse bisheriger Stellschrauben']
        if n['stellschrauben_ergebnisse']:
            for e in n['stellschrauben_ergebnisse']:
                fk = f', {de(e["faktor"], 2)}-fach des Medians' if e['faktor'] else ''
                m.append(f'- {e["schluessel"]}: {e["status"]} ({e["beitraege"]} Beiträge{fk})')
        else:
            m.append('- bislang keine markierten Beiträge mit Zahlen')
        if n['gesperrt']:
            m.append('- ruhen: ' + '; '.join(f'{x["schluessel"]} bis {_datum_kurz(x["bis"])}'
                                             for x in n['gesperrt']))
    return '\n'.join(m) + '\n'


EIGENE_ANTWORTEN = re.compile(r'eigene Antworten\s*(\d+)', re.I)


def eigene_antworten_abziehen(b):
    """Threads: Metricool zählt die eigenen Folgebeiträge einer Antwortkette als Antworten mit.

    Steht in der Themenliste „eigene Antworten N“, wird N abgezogen. Sonst gelten bei einem
    Beitrag im Format Thread oder mit 4 und mehr Antworten alle Antworten als eigene Kette
    (der Bauplan hat 3 bis 5 Antworten plus Link und Frage); darunter zählen sie voll.
    """
    k = b['kennzahlen']
    if 'kommentare' not in k:
        return
    roh = k['kommentare']
    m = EIGENE_ANTWORTEN.search(b.get('zahlen_marker') or '')
    if m:
        eff = max(0.0, roh - int(m[1]))
    elif 'thread' in (b.get('format') or '').lower() or roh >= 4:
        eff = 0.0
    else:
        eff = roh
    if eff != roh:
        k['kommentare_roh'] = roh
        k['kommentare'] = eff
        if 'interaktionen' in k:
            k['interaktionen'] = max(0.0, k['interaktionen'] - (roh - eff))


def einlesen(rohdir, ziel, jetzt=None, repo=REPO):
    jetzt = (jetzt or datetime.now(BERLIN)).astimezone(BERLIN)
    heute = jetzt.date()
    os.makedirs(os.path.join(ziel, 'tage'), exist_ok=True)
    roh = rohdaten_lesen(rohdir)
    konten = _json_oder_leer(os.path.join(rohdir, 'konten.json'))
    status = _json_oder_leer(os.path.join(rohdir, 'status.json'))
    alt = _json_oder_leer(os.path.join(ziel, 'auswertung.json'))
    alt_zustand = alt.get('zustand') or {}
    entwicklung = follower_fortschreiben(ziel, heute, konten)
    aus = {'stand': jetzt.isoformat(timespec='minutes'),
           'gueltig_bis': (heute + timedelta(days=3)).isoformat(),
           'gueltig_bis_de': (heute + timedelta(days=3)).strftime('%d.%m.%Y'),
           'grundregeln': GRUNDREGELN, 'feste_vorgaben': FESTE_VORGABEN, 'netze': {},
           'zustand': {'verlauf': {}, 'grundrichtung': {}, 'gesperrt': {}}}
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
            b['zahlen_marker'] = (z['zahlen'] if z else '') or ''
            thema = z['thema'] if z else ''
            b['thema'] = thema
            b['hook_typ'] = hook_typ(b['hook'])
            b['hook_laenge'] = _laenge(b['hook']) if b['hook'] else ''
            b['themenfeld'] = (z['feld'] if z and z['feld'] else
                               themenfeld(thema, b['hook'], b['text_anfang']))
        if netz == 'threads':
            for b in liste:
                eigene_antworten_abziehen(b)
        bewerten(liste, jetzt, netz)
        erg, zst = regeln(netz, liste, heute, alt_zustand)
        aus['zustand']['verlauf'][netz] = zst['verlauf']
        if zst['grundrichtung']:
            aus['zustand']['grundrichtung'][netz] = zst['grundrichtung']
        aus['zustand']['gesperrt'].update(zst['gesperrt'])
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
        st = n['stellschraube']
        zusammenfassung.append(
            f'{NETZ_NAME[netz]}: {len(roh[netz])} Beiträge gelesen, {n["datenbasis"]} bewertet, '
            f'28 Tage {n["fenster_28"]["signal"]["beitraege"]}, 7 Tage '
            f'{n["fenster_7"]["signal"]["beitraege"]}, {len(n["vorbilder"])} Vorbilder, '
            f'Stellschraube {st["art"]}{(": " + st["schluessel"]) if st["schluessel"] else ""}, '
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
        stark = fmt == 'Aufzählung'
        schwach = fmt == 'Frage an die Zielgruppe'
        marker = (' | Zahlen: Grundrichtung format=Aufzählung +1' if stark else
                  (' | Zahlen: Stellschraube merkmal=Frage als Einstieg' if schwach else
                   ' | Zahlen: Rotation'))
        themen.append(f'- {i + 1} | {t:%d.%m.%Y} | {fmt} | Beispielthema {i + 1}{marker}')
        reach = random.randint(800, 1500) * (2 if stark else 1)
        text = hooks[(i * 2) % 5]
        if stark:
            text += '\n1. Warnsignal eins.\n2. Warnsignal zwei.\n3. Regel drei.'
        ig.append({'id': f'ig{i}', 'publishedAt': t.isoformat(), 'caption': text,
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
    t0 = jetzt - timedelta(days=1, hours=1)
    open(os.path.join(repo, 'themen-threads.md'), 'w', encoding='utf-8').write(
        f'- 1 | {t0:%d.%m.%Y %H:%M} | Thread | Beispiel | | Betrug | Fall | '
        'Zahlen: Stellschraube hook_typ=Zahl und Schaden · eigene Antworten 5\n')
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
    assert ig['fenster_28']['signal']['genug'], ig['fenster_28']['signal']
    # Vorbilder: das starke Aufzählungs-Format vorn, getragen von Speichern bzw. Teilen
    vb = ig['vorbilder']
    assert vb and vb[0]['format'] == 'Aufzählung', vb[:1]
    assert any(t['kennzahl'] in ('Speichern', 'Teilen') for t in vb[0]['treiber']), vb[0]
    assert 'Liste im Text' in vb[0]['merkmale'], vb[0]['merkmale']
    # 1 %: genau eine Stellschraube; am ersten Tag die Grundrichtung aus 28 Tagen
    st = ig['stellschraube']
    assert st['art'] == 'Grundrichtung' and st['fenster'] == '28 Tage', st
    assert st['richtung'] in ('+1', '-1') and 'eine Stufe' in st['anweisung'], st
    assert ig['grundrichtung_aktiv'] and ig['grundrichtung_aktiv']['schluessel'] == st['schluessel']
    # Nachmessung: markierte starke Beiträge tragen, markierte schwache ruhen 14 Tage
    erg = {e['schluessel']: e['status'] for e in ig['stellschrauben_ergebnisse']}
    assert erg.get('format=Aufzählung +1') == 'trägt', erg
    assert erg.get('merkmal=Frage als Einstieg') == 'schwächer', erg
    assert any(g['schluessel'] == 'merkmal=Frage als Einstieg' for g in ig['gesperrt'])
    assert aus['netze']['threads']['datenbasis'] == 10
    th0 = [b for b in json.load(open(os.path.join(ziel, 'tage', f'{jetzt.date()}.json'),
                                     encoding='utf-8'))['beitraege']['threads']
           if b['id'] == 'th0'][0]
    assert th0['kennzahlen'].get('kommentare_roh') == 1 and th0['kennzahlen']['kommentare'] == 0
    assert th0['zahlen_marker'].startswith('Stellschraube hook_typ=Zahl und Schaden')
    assert aus['netze']['pinterest']['datenbasis'] == 8
    assert aus['netze']['pinterest']['verbindung']['verbunden'] is False
    assert aus['netze']['instagram']['follower']['follower'] == 1200
    # gleicher Tag, zweiter Lauf: dieselbe Stellschraube
    aus_b = einlesen(rohdir, ziel, jetzt + timedelta(minutes=30), repo=repo)
    assert aus_b['netze']['instagram']['stellschraube']['schluessel'] == st['schluessel']
    # Folgetag: Grundrichtung läuft weiter, die neue Stellschraube ist eine andere Art
    json.dump({'instagram': {'follower': 1215}}, open(os.path.join(rohdir, 'konten.json'), 'w'))
    aus2 = einlesen(rohdir, ziel, jetzt + timedelta(days=1), repo=repo)
    ig2 = aus2['netze']['instagram']
    assert ig2['follower']['zum_vortag'] == 15
    assert ig2['grundrichtung_aktiv']['schluessel'] == st['schluessel'], ig2['grundrichtung_aktiv']
    assert ig2['stellschraube']['art'] != 'Grundrichtung', ig2['stellschraube']
    assert len(aus2['zustand']['verlauf']['instagram']) == 2
    # nach Ablauf der 7 Tage darf eine neue Grundrichtung entstehen
    aus3 = einlesen(rohdir, ziel, jetzt + timedelta(days=8), repo=repo)
    assert aus3['netze']['instagram']['grundrichtung_aktiv'] is None or \
        aus3['netze']['instagram']['grundrichtung_aktiv']['seit'] != st['datum']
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
