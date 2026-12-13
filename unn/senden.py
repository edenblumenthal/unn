#!/usr/bin/env python3
"""UNN Telegram-Versand fuer GitHub Actions: liest neue unn-*.json aus dem oeffentlichen UNN-Drive-Ordner und sendet sie an @unabhaengig_neutral."""
import html
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
import uuid
from datetime import datetime, timezone
from pathlib import Path

FOLDER_ID = os.environ.get("UNN_DRIVE_FOLDER_ID", "1L_JVRuklII5GqEo4XGpJCcsAzbk6X6sL")
CHAT_ID = os.environ.get("TELEGRAM_CHAT_ID", "@unabhaengig_neutral")
MAX_MIN = int(os.environ.get("UNN_MAX_MIN", "120"))
SCAN_WINDOW_MIN = max(MAX_MIN + 60, 180)
# Hoechstens so viele Beitraege pro Durchlauf (nie mehrere auf einmal).
MAX_SEND = int(os.environ.get("UNN_MAX_SEND", "1"))

BASE_DIR = Path(__file__).resolve().parent
SENT_FILE = BASE_DIR / "gesendet.json"
LAST_FILE = BASE_DIR / "letzter_versand.txt"

# Kanal-Einstellungen. Ohne --kanal gilt UNN wie bisher. Weitere Kanaele stehen in
# unn/kanaele.json; ihr Stand liegt getrennt unter unn/kanaele/<name>/.
KANAELE_FILE = BASE_DIR / "kanaele.json"
KANAL = "unn"
PREFIX = "unn"
SIGNATUR = "@unabhaengig_neutral"
TOKEN_ENV = "TELEGRAM_TOKEN"
# Gruppen (z. B. Kryptofuehrerschein): chat_id "auto" = Gruppen-ID aus unn/kanaele/<name>/gruppe.json,
# die der Bot selbst ueber getUpdates findet, sobald er in der Gruppe ist (Titel passt zu "titel_muster").
GRUPPE = False
TITEL_MUSTER = ""
STATE_DIR = BASE_DIR
# Gruppe automatisch per getUpdates suchen, solange die ID fehlt. Fuer Bots, die noch fuer anderes
# laufen, auf false setzen: dann sucht nur --pruefen bzw. --gruppe-suchen (einmalig von Hand).
AUTO_SUCHEN = True
# Bild und Text immer in EINEM Telegram-Beitrag (Bildunterschrift hoechstens 1024 Zeichen), nie aufteilen.
EIN_BEITRAG = False


def waehle_kanal(name: str):
    global KANAL, PREFIX, SIGNATUR, TOKEN_ENV, FOLDER_ID, CHAT_ID, MAX_MIN, SCAN_WINDOW_MIN, SENT_FILE, LAST_FILE
    global GRUPPE, TITEL_MUSTER, STATE_DIR, AUTO_SUCHEN, EIN_BEITRAG
    if name == "unn":
        return
    cfg = json.loads(KANAELE_FILE.read_text(encoding="utf-8"))[name]
    KANAL = name
    PREFIX = cfg["prefix"]
    SIGNATUR = cfg.get("signatur") or ""
    TOKEN_ENV = cfg["token_env"]
    FOLDER_ID = cfg["folder_id"]
    CHAT_ID = cfg["chat_id"]
    MAX_MIN = int(cfg.get("max_min", 120))
    SCAN_WINDOW_MIN = max(MAX_MIN + 60, 180)
    GRUPPE = bool(cfg.get("gruppe"))
    TITEL_MUSTER = cfg.get("titel_muster") or ""
    AUTO_SUCHEN = bool(cfg.get("auto_suchen", True))
    EIN_BEITRAG = bool(cfg.get("ein_beitrag", False))
    state = BASE_DIR / "kanaele" / name
    state.mkdir(parents=True, exist_ok=True)
    STATE_DIR = state
    SENT_FILE = state / "gesendet.json"
    LAST_FILE = state / "letzter_versand.txt"
    # Optional: Chat-ID aus einem GitHub-Secret (cfg "chat_id_env"), dann steht sie nirgends im Repo.
    env_id = os.environ.get(cfg.get("chat_id_env") or "", "").strip()
    if env_id:
        CHAT_ID = env_id
    elif CHAT_ID == "auto":
        CHAT_ID = lade_gruppe() or ""


# ---------------------------------------------------------------- Gruppe finden
def lade_gruppe() -> str:
    f = STATE_DIR / "gruppe.json"
    if not f.exists():
        return ""
    try:
        return str(json.loads(f.read_text(encoding="utf-8")).get("chat_id") or "")
    except Exception:
        return ""


def speichere_gruppe(chat_id, titel: str, grund: str):
    global CHAT_ID
    CHAT_ID = str(chat_id)
    (STATE_DIR / "gruppe.json").write_text(json.dumps({
        "chat_id": CHAT_ID, "titel": titel, "grund": grund,
        "gespeichert": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    }, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"[{KANAL}] Gruppe gespeichert: {titel} ({CHAT_ID}) – {grund}")


def gruppe_finden(token: str) -> str:
    """Sucht in getUpdates die Gruppe, in die der Bot aufgenommen wurde. Sendet nichts.
    getUpdates liefert nur Ereignisse der letzten 24 Stunden und klappt nur ohne aktiven Webhook."""
    try:
        hook = tg_api(token, "getWebhookInfo", {}).get("result") or {}
        if hook.get("url"):
            print(f"[{KANAL}] Webhook aktiv: getUpdates gesperrt, Gruppen-ID bitte von Hand eintragen.")
            return ""
    except Exception as e:
        print(f"[{KANAL}] getWebhookInfo gescheitert: {e}")
    try:
        res = tg_api(token, "getUpdates", {"timeout": 0, "limit": 100})
    except Exception as e:
        print(f"[{KANAL}] getUpdates gescheitert: {e}")
        return ""
    gruppen = {}
    for upd in res.get("result") or []:
        for key in ("my_chat_member", "message", "edited_message", "chat_member"):
            obj = upd.get(key)
            if not isinstance(obj, dict):
                continue
            chat = obj.get("chat") or {}
            if chat.get("type") not in ("group", "supergroup"):
                continue
            eintrag = gruppen.setdefault(chat["id"], {"titel": chat.get("title") or "", "status": "", "typ": chat.get("type")})
            eintrag["titel"] = chat.get("title") or eintrag["titel"]
            if key == "my_chat_member":
                eintrag["status"] = (obj.get("new_chat_member") or {}).get("status") or ""
            if obj.get("migrate_to_chat_id"):
                gruppen.setdefault(obj["migrate_to_chat_id"], {"titel": eintrag["titel"], "status": "member", "typ": "supergroup"})
                eintrag["status"] = "migriert"
    kandidaten = []
    for cid, g in gruppen.items():
        if g["status"] in ("left", "kicked", "migriert"):
            continue
        if TITEL_MUSTER and not re.search(TITEL_MUSTER, g["titel"], re.I):
            continue
        kandidaten.append((cid, g))
    # Das Repo ist oeffentlich: nur die Anzahl gesehener Gruppen und die passenden Treffer festhalten.
    (STATE_DIR / "gruppen_gesehen.json").write_text(json.dumps({
        "geprueft": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "updates": len(res.get("result") or []),
        "gruppen_gesehen": len(gruppen),
        "passend": [{"chat_id": cid, "titel": g["titel"], "status": g["status"]} for cid, g in kandidaten],
    }, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    aktiv = [(cid, g) for cid, g in gruppen.items() if g["status"] not in ("left", "kicked", "migriert")]
    if not kandidaten and len(aktiv) == 1:
        kandidaten = aktiv  # der Bot ist in genau einer Gruppe: das ist sie
    if len(kandidaten) == 1:
        cid, g = kandidaten[0]
        speichere_gruppe(cid, g["titel"], "getUpdates")
        return str(cid)
    if kandidaten:
        print(f"[{KANAL}] Mehrere passende Gruppen, keine gewaehlt: {[g['titel'] for _, g in kandidaten]}")
    else:
        print(f"[{KANAL}] Keine passende Gruppe in getUpdates (Ereignisse: {len(res.get('result') or [])}, "
              f"Gruppen gesehen: {len(gruppen)}).")
    return ""


def migration_pruefen(fehler: str) -> bool:
    """Telegram meldet bei aufgewerteten Gruppen die neue ID; dann speichern und erneut senden."""
    m = re.search(r'"migrate_to_chat_id"\s*:\s*(-?\d+)', fehler)
    if m and GRUPPE:
        speichere_gruppe(m.group(1), "", "migrate_to_chat_id")
        return True
    return False


# ---------------------------------------------------------------- Krypto-Kurzcheck
def kurse_datei() -> Path:
    return STATE_DIR / "kurse.json"


def makro_kurse_datei() -> Path:
    return STATE_DIR / "makro_kurse.json"


def _datum_der_datei(f: Path) -> str:
    try:
        return json.loads(f.read_text(encoding="utf-8")).get("datum") or ""
    except Exception:
        return ""


def kurse_aktualisieren(erzwingen: bool = False) -> int:
    """Kurs-Schnappschuesse (einmal pro Tag bzw. Woche, deutsche Zeit):
    kurse.json ab 07:30 Uhr fuer den Kurzcheck, makro_kurse.json montags 05:00-06:59 Uhr fuer die Makroanalyse."""
    from zoneinfo import ZoneInfo
    sys.path.insert(0, str(BASE_DIR / "kurzcheck"))
    import kurse  # noqa: E402
    jetzt = datetime.now(ZoneInfo("Europe/Berlin"))
    heute = jetzt.date().isoformat()
    ziele = []
    if erzwingen or ((jetzt.hour, jetzt.minute) >= (7, 30) and jetzt.hour < 11 and _datum_der_datei(kurse_datei()) != heute):
        ziele.append(kurse_datei())
    if jetzt.weekday() == 0 and 5 <= jetzt.hour < 7 and _datum_der_datei(makro_kurse_datei()) != heute:
        ziele.append(makro_kurse_datei())
    if not ziele:
        return 0
    try:
        daten = kurse.schnappschuss()
    except Exception as e:
        print(f"[{KANAL}] Kurs-Schnappschuss gescheitert: {e}")
        return 1
    for f in ziele:
        f.write_text(json.dumps(daten, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"[{KANAL}] Kurs-Schnappschuss {f.name} {daten['datum']} {daten['stand_de']} ({daten['quelle']}) gespeichert.")
    return 0


def kurzcheck_daten(item: dict) -> dict:
    """Zahlen fuer die Kachel: aus dem Beitrag, sonst heutiger Schnappschuss, sonst live."""
    d = item.get("kurzcheck")
    if isinstance(d, dict) and d.get("coins"):
        return d
    if kurse_datei().exists():
        try:
            snap = json.loads(kurse_datei().read_text(encoding="utf-8"))
            if snap.get("coins") and snap.get("datum") == datetime.now(timezone.utc).date().isoformat():
                return snap
        except Exception:
            pass
    sys.path.insert(0, str(BASE_DIR / "kurzcheck"))
    import kurse  # noqa: E402
    return kurse.schnappschuss()


def kurzcheck_bild(item: dict) -> bytes:
    sys.path.insert(0, str(BASE_DIR / "kurzcheck"))
    import karte  # noqa: E402
    ziel = STATE_DIR / "kurzcheck_letzte.png"
    karte.render(kurzcheck_daten(item), str(ziel))
    return ziel.read_bytes()


# ---------------------------------------------------------------- Lange Texte und Bild + Text
TG_CAPTION = 1024   # Telegram: Bildunterschrift hoechstens 1024 Zeichen
TG_TEXT = 4096      # Telegram: Nachricht hoechstens 4096 Zeichen
TEIL_LIMIT = 4000   # etwas Luft fuer Formatierung


def _tags_ausgleichen(teil: str) -> str:
    """Faellt eine Teilung mitten in <b>…</b>, die Formatierung in diesem Teil entfernen."""
    if teil.count("<b>") != teil.count("</b>"):
        return re.sub(r"</?b>", "", teil)
    return teil


def teile_text(text: str, limit: int = TEIL_LIMIT, trenner=("\n\n", "\n", ". ", " ")) -> list:
    """Teilt einen langen Text an Absatzgrenzen (sonst Zeilen, Saetze, Woerter) in Stuecke <= limit."""
    text = text.strip()
    if len(text) <= limit:
        return [text] if text else []
    if not trenner:
        return [text[i:i + limit] for i in range(0, len(text), limit)]
    sep, rest = trenner[0], trenner[1:]
    stuecke = text.split(sep)
    verbinder = " " if sep == ". " else sep
    out, cur = [], ""
    for i, st in enumerate(stuecke):
        if sep == ". " and i < len(stuecke) - 1:
            st += "."
        kandidat = st if not cur else cur + verbinder + st
        if len(kandidat) <= limit:
            cur = kandidat
            continue
        if cur:
            out.append(cur)
            cur = ""
        if len(st) <= limit:
            cur = st
        else:
            unter = teile_text(st, limit, rest)
            out.extend(unter[:-1])
            cur = unter[-1] if unter else ""
    if cur:
        out.append(cur)
    return [_tags_ausgleichen(t.strip()) for t in out if t.strip()]


def tg_laenge(text: str) -> int:
    """Laenge so, wie Telegram sie zaehlt: ohne HTML-Tags, Entities aufgeloest, in UTF-16-Einheiten."""
    sichtbar = html.unescape(re.sub(r"<[^>]+>", "", text))
    return len(sichtbar.encode("utf-16-le")) // 2


def kuerze_auf_caption(text: str, limit: int = TG_CAPTION) -> str:
    """Notbremse fuer EINEN Beitrag: Passt der Text nicht in die Bildunterschrift, fallen von hinten
    ganze Saetze weg (Schlussgedanke zuerst). Die Schlusszeilen ab „Euer Chris“ bleiben immer stehen."""
    text = text.strip()
    if tg_laenge(text) <= limit:
        return text
    treffer = list(re.finditer(r"\n\s*\nEuer Chris\b", text))
    m = treffer[-1] if treffer else None
    body, schluss = (text[:m.start()].rstrip(), text[m.start():].strip()) if m else (text, "")
    absaetze = [a for a in body.split("\n\n") if a.strip()]

    def zusammen() -> str:
        return "\n\n".join(absaetze) + ("\n\n" + schluss if schluss else "")

    while absaetze and tg_laenge(zusammen()) > limit:
        zeilen = [z for z in absaetze[-1].split("\n") if z.strip()]
        kopf = 1 if zeilen and re.fullmatch(r"\s*<b>[^<]*</b>\s*", zeilen[0]) else 0
        if len(zeilen) <= kopf:
            absaetze.pop()
            continue
        saetze = re.split(r"(?<=[.!?…])\s+", zeilen[-1].strip())
        if len(saetze) > 1:
            zeilen[-1] = " ".join(saetze[:-1])
        else:
            zeilen.pop()
        if len(zeilen) <= kopf:
            absaetze.pop()
        else:
            absaetze[-1] = "\n".join(zeilen)
    ergebnis = zusammen()
    if tg_laenge(ergebnis) > limit or tg_laenge(ergebnis) < limit // 2:
        # Ohne brauchbare Satzgrenzen: harter Schnitt am Ende des Inhalts, Schlusszeilen bleiben.
        roh = html.unescape(re.sub(r"<[^>]+>", "", body))
        platz = max(limit - tg_laenge(schluss) - 3, 0) if schluss else limit - 1
        ergebnis = html.escape(roh[:platz].rstrip(), quote=False) + "…" + ("\n\n" + html.escape(
            html.unescape(re.sub(r"<[^>]+>", "", schluss)), quote=False) if schluss else "")
    print(f"[{KANAL}] WARNUNG: Text fuer EINEN Beitrag gekuerzt ({tg_laenge(text)} -> {tg_laenge(ergebnis)} Zeichen).")
    return ergebnis


def kurze_ueberschrift(item: dict, text: str) -> str:
    titel = (item.get("bild_titel") or "").strip()
    if titel:
        return titel[:TG_CAPTION]
    erste = text.strip().split("\n", 1)[0].strip()
    if len(erste) > 200:
        erste = re.sub(r"</?b>", "", erste)[:197].rsplit(" ", 1)[0] + " …"
    return _tags_ausgleichen(erste)


def _sende_teil(token: str, teil: str) -> dict:
    try:
        return tg_api(token, "sendMessage", {"chat_id": CHAT_ID, "text": teil, "parse_mode": "HTML",
                                             "disable_web_page_preview": True})
    except RuntimeError as e:
        if "migrate_to_chat_id" in str(e):
            raise
        print(f"[{KANAL}] Textteil mit HTML abgelehnt, sende ohne Formatierung: {e}")
        return tg_api(token, "sendMessage", {"chat_id": CHAT_ID, "text": html.unescape(re.sub(r"</?b>", "", teil)),
                                             "disable_web_page_preview": True})


def sende_text(token: str, text: str) -> dict:
    """Sendet einen Text; ueber 4096 Zeichen in mehreren Nachrichten, an Absatzgrenzen geteilt.
    Scheitert erst ein spaeterer Teil, gilt der Beitrag als gesendet (nie doppelte Teile)."""
    teile = teile_text(text)
    letzte = None
    for nr, teil in enumerate(teile, 1):
        try:
            letzte = _sende_teil(token, teil)
        except Exception as e:
            if nr == 1:
                raise
            print(f"[{KANAL}] WARNUNG: nur {nr - 1} von {len(teile)} Textteilen gesendet: {e}")
            break
    return letzte


def sende_bild_und_text(token: str, bilder: list, text: str, titel: str, bild_pflicht: bool = False,
                        ein_beitrag: bool = False) -> dict:
    """ein_beitrag=True: Bild und Text kommen IMMER zusammen in einem Beitrag; der Text steht als
    Bildunterschrift (hoechstens 1024 Zeichen, sonst Notbremse kuerze_auf_caption).
    Sonst: bis 1024 Zeichen Bild mit Text als Unterschrift; laenger erst Bild mit kurzer Ueberschrift,
    gleich danach der komplette Text (ueber 4096 Zeichen an Absatzgrenzen geteilt).
    Ist das Bild einmal raus, gilt der Beitrag als gesendet, damit es nie doppelt erscheint."""
    text = text.rstrip()
    if ein_beitrag:
        if not bilder:
            return _sende_teil(token, kuerze_auf_caption(text, TEIL_LIMIT))
        text = kuerze_auf_caption(text, TG_CAPTION)
    if not bilder:
        return sende_text(token, text)
    unterschrift = text if tg_laenge(text) <= TG_CAPTION else titel
    try:
        if len(bilder) == 1:
            foto = tg_upload(token, "sendPhoto", {"chat_id": CHAT_ID, "caption": unterschrift, "parse_mode": "HTML"},
                             {"photo": bilder[0]})
        else:
            media = [{"type": "photo", "media": f"attach://bild{i}"} for i in range(len(bilder))]
            media[0]["caption"] = unterschrift
            media[0]["parse_mode"] = "HTML"
            foto = tg_upload(token, "sendMediaGroup", {"chat_id": CHAT_ID, "media": json.dumps(media)},
                             {f"bild{i}": b for i, b in enumerate(bilder)})
    except RuntimeError as e:
        if bild_pflicht or "migrate_to_chat_id" in str(e):
            raise
        print(f"[{KANAL}] Foto abgelehnt, sende nur Text: {e}")
        return sende_text(token, text)
    if tg_laenge(text) <= TG_CAPTION:
        return foto
    try:
        return sende_text(token, text)
    except Exception as e:
        print(f"[{KANAL}] WARNUNG: Bild gesendet, Text unvollstaendig: {e}")
        return foto


def send_kurzcheck(token: str, item: dict) -> dict:
    """Kurzcheck: Kachel und Text in EINEM Beitrag (Text als Bildunterschrift)."""
    text = (item.get("text") or "").rstrip()
    try:
        daten = kurzcheck_daten(item)
        sys.path.insert(0, str(BASE_DIR / "kurzcheck"))
        import karte  # noqa: E402
        ziel = STATE_DIR / "kurzcheck_letzte.png"
        karte.render(daten, str(ziel))
        bilder = [ziel.read_bytes()]
        titel = f"<b>Krypto-Kurzcheck</b> · {karte.datum_text(daten['datum'])}"
    except Exception as e:
        print(f"[{KANAL}] Kachel gescheitert, sende nur Text: {e}")
        bilder, titel = [], ""
    return sende_bild_und_text(token, bilder, text, kurze_ueberschrift(item, text) if item.get("bild_titel") else titel,
                               bild_pflicht=True, ein_beitrag=True)


def makro_daten(item: dict) -> dict:
    """Kacheldaten der Makroanalyse; RSI und Fear & Greed notfalls aus dem Montags-Schnappschuss."""
    from zoneinfo import ZoneInfo
    sys.path.insert(0, str(BASE_DIR / "kurzcheck"))
    d = dict(item.get("makro") or {})
    kacheln = {k: dict(v) for k, v in (d.get("kacheln") or {}).items() if isinstance(v, dict)}
    heute = datetime.now(ZoneInfo("Europe/Berlin")).date().isoformat()
    d.setdefault("datum", heute)
    fehlt = lambda k: not str((kacheln.get(k) or {}).get("wert") or "").strip()  # noqa: E731
    if fehlt("rsi") or fehlt("fng"):
        snap = {}
        for f in (makro_kurse_datei(), kurse_datei()):
            if _datum_der_datei(f) == heute:
                snap = json.loads(f.read_text(encoding="utf-8"))
                break
        if not snap:
            sys.path.insert(0, str(BASE_DIR / "kurzcheck"))
            import kurse  # noqa: E402
            snap = kurse.schnappschuss()
        tech = snap.get("btc_technik") or {}
        if fehlt("rsi") and tech.get("rsi_14_tage") is not None:
            r = float(tech["rsi_14_tage"])
            lage = "überkauft" if r >= 70 else "überverkauft" if r <= 30 else "neutral"
            kacheln["rsi"] = {"wert": f"{r:.1f}".replace(".", ","), "info": f"14 Tage · {lage}"}
        fng = snap.get("fng") or {}
        if fehlt("fng") and fng.get("wert") is not None:
            import karte  # noqa: E402
            kacheln["fng"] = {"wert": str(fng["wert"]), "info": karte.fng_text(int(fng["wert"]))[0]}
    d["kacheln"] = kacheln
    return d


def send_makro(token: str, item: dict) -> dict:
    """Woechentliche Makroanalyse: Makro-Kachel und Text in EINEM Beitrag (Text als Bildunterschrift)."""
    text = (item.get("text") or "").rstrip()
    try:
        daten = makro_daten(item)
        sys.path.insert(0, str(BASE_DIR / "kurzcheck"))
        import karte  # noqa: E402
        ziel = STATE_DIR / "makro_letzte.png"
        karte.render_makro(daten, str(ziel))
        bilder = [ziel.read_bytes()]
        kw = daten.get("kw")
        titel = "<b>Krypto-Makroanalyse</b>" + (f" · KW {kw}" if kw else "")
    except Exception as e:
        print(f"[{KANAL}] Makro-Kachel gescheitert, sende nur Text: {e}")
        bilder, titel = [], ""
    return sende_bild_und_text(token, bilder, text, kurze_ueberschrift(item, text) if item.get("bild_titel") else titel,
                               bild_pflicht=True, ein_beitrag=True)


def name_re() -> str:
    """Dateiname: <prefix>-JJJJMMTTTHHMMSSZ.json, wahlweise mit -kurzname vor .json."""
    return re.escape(PREFIX) + r"-\d{8}T\d{6}Z(?:-[A-Za-z0-9-]+)?\.json"


def fetch_text(url: str, timeout: int = 25) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (UNN-Bot)"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read().decode("utf-8", errors="replace")


UA = "UNN-Bot/1.0 (https://t.me/unabhaengig_neutral)"
MAX_IMAGE_BYTES = 9_500_000


def fetch_bytes(url: str, timeout: int = 25) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        ctype = (resp.headers.get("Content-Type") or "").lower()
        data = resp.read(MAX_IMAGE_BYTES + 1)
    if len(data) > MAX_IMAGE_BYTES:
        raise ValueError("Bild zu gross")
    if not (ctype.startswith("image/jpeg") or ctype.startswith("image/png") or ctype.startswith("image/webp")):
        raise ValueError(f"kein Foto ({ctype})")
    return data


def wiki_portrait_urls(title: str) -> list:
    """Bild des englischen Wikipedia-Artikels: erst 960 px, dann die Vorschau."""
    api = "https://en.wikipedia.org/api/rest_v1/page/summary/" + urllib.parse.quote(title.strip().replace(" ", "_"), safe="")
    req = urllib.request.Request(api, headers={"User-Agent": UA, "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    if data.get("type") == "disambiguation":
        return []
    thumb = (data.get("thumbnail") or {}).get("source") or ""
    orig = data.get("originalimage") or {}
    urls = []
    if thumb and int(orig.get("width") or 0) >= 960:
        bigger = re.sub(r"/\d+px-", "/960px-", thumb)
        if bigger != thumb:
            urls.append(bigger)
    if thumb:
        urls.append(thumb)
    return [u for u in urls if not u.lower().split("?")[0].endswith(".svg")]


def commons_url(url: str) -> str:
    """Macht aus einer Commons-Dateiseite eine direkte Bildadresse."""
    m = re.match(r"^https?://(?:commons\.wikimedia|[a-z]+\.wikipedia)\.org/wiki/(?:File|Datei):(.+)$", url.strip())
    if m:
        return "https://commons.wikimedia.org/wiki/Special:FilePath/" + m.group(1) + "?width=960"
    return url.strip()


def collect_images(item: dict) -> list:
    """Bis zu zwei Bilder als Bytes: zuerst "bilder"/"images", sonst Portraets aus "personen"."""
    out = []
    direct = item.get("bilder") or item.get("images") or []
    if isinstance(direct, str):
        direct = [direct]
    for url in [u for u in direct if isinstance(u, str) and u.strip().lower().startswith("http")][:2]:
        try:
            out.append(fetch_bytes(commons_url(url)))
        except Exception as e:
            print(f"Bild uebersprungen ({url[:80]}): {e}")
    if out:
        return out
    persons = item.get("personen") or []
    if isinstance(persons, str):
        persons = [persons]
    for name in [p for p in persons if isinstance(p, str) and p.strip()][:2]:
        try:
            for url in wiki_portrait_urls(name):
                try:
                    out.append(fetch_bytes(url))
                    break
                except Exception as e:
                    print(f"Portraet-Adresse uebersprungen ({name}): {e}")
        except Exception as e:
            print(f"Portraet uebersprungen ({name}): {e}")
    return out


def tg_upload(token: str, method: str, fields: dict, files: dict) -> dict:
    """Telegram-Aufruf mit hochgeladenen Bildern (multipart/form-data)."""
    boundary = "----unn" + uuid.uuid4().hex
    body = b""
    for key, val in fields.items():
        body += (f"--{boundary}\r\nContent-Disposition: form-data; name=\"{key}\"\r\n\r\n{val}\r\n").encode("utf-8")
    for key, data in files.items():
        body += (f"--{boundary}\r\nContent-Disposition: form-data; name=\"{key}\"; filename=\"{key}.jpg\"\r\n"
                 "Content-Type: application/octet-stream\r\n\r\n").encode("utf-8") + data + b"\r\n"
    body += f"--{boundary}--\r\n".encode("utf-8")
    req = urllib.request.Request(f"https://api.telegram.org/bot{token}/{method}", data=body,
                                 headers={"Content-Type": f"multipart/form-data; boundary={boundary}"})
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"Telegram HTTP {e.code}: {e.read().decode('utf-8', errors='replace')}")


def parse_iso_utc(value: str):
    if not value:
        return None
    try:
        return datetime.fromisoformat(value.replace("Z", "+00:00")).astimezone(timezone.utc)
    except Exception:
        return None


def parse_filename_utc(name: str):
    m = re.match(r"^" + re.escape(PREFIX) + r"-(\d{8}T\d{6}Z)(?:-[A-Za-z0-9-]+)?\.json$", name)
    if not m:
        return None
    try:
        return datetime.strptime(m.group(1), "%Y%m%dT%H%M%SZ").replace(tzinfo=timezone.utc)
    except Exception:
        return None


def list_recent_drive_files(now_utc: datetime):
    html = fetch_text(f"https://drive.google.com/embeddedfolderview?id={FOLDER_ID}#list")
    # Pair each /file/d/<id> link with the following unn-*.json filename in the same entry block
    pattern = re.compile(
        r'/file/d/([A-Za-z0-9_-]+)[^<]*?</a>.*?flip-entry-title">(' + name_re() + r')<',
        re.S,
    )
    matches = pattern.findall(html)
    if not matches:
        # Fallback: loose pairing within 600 chars
        loose = re.compile(r'/file/d/([A-Za-z0-9_-]+).{0,600}?(' + name_re() + r')', re.S)
        matches = loose.findall(html)

    seen = {}
    for file_id, fname in matches:
        seen[fname] = file_id

    recent = []
    for fname, file_id in sorted(seen.items()):
        ts = parse_filename_utc(fname)
        if not ts:
            continue
        age_min = (now_utc - ts).total_seconds() / 60.0
        if age_min <= SCAN_WINDOW_MIN:
            recent.append((fname, file_id, ts))
    return recent


def load_sent() -> dict:
    if not SENT_FILE.exists():
        return {}
    try:
        data = json.loads(SENT_FILE.read_text(encoding="utf-8"))
        if isinstance(data, dict):
            # Altes Format: Eintraege lagen unter "sent". Immer auf die oberste Ebene heben,
            # damit jede ID nur einmal geprueft und nie doppelt gesendet wird.
            nested = data.pop("sent", None)
            if isinstance(nested, dict):
                for key, val in nested.items():
                    data.setdefault(str(key), val if isinstance(val, dict) else {"legacy": True})
            return data
        if isinstance(data, list):
            return {str(k): {"legacy": True} for k in data}
    except Exception:
        pass
    return {}


def save_sent(sent: dict):
    SENT_FILE.write_text(json.dumps(sent, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def tg_api(token: str, method: str, payload: dict) -> dict:
    url = f"https://api.telegram.org/bot{token}/{method}"
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=25) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"Telegram HTTP {e.code}: {body}")


def send_item(token: str, item: dict) -> dict:
    """Sendet einen Beitrag; bei aufgewerteten Gruppen einmal mit der neuen ID erneut."""
    try:
        return _send_item(token, item)
    except RuntimeError as e:
        if migration_pruefen(str(e)):
            return _send_item(token, item)
        raise


def _send_item(token: str, item: dict) -> dict:
    if item.get("typ") == "kurzcheck":
        return send_kurzcheck(token, item)
    if item.get("typ") == "makro":
        return send_makro(token, item)
    text = (item.get("text") or "").rstrip()
    if not text:
        raise ValueError("Leerer Beitragstext")
    if SIGNATUR and not text.endswith(SIGNATUR):
        text += "\n\n" + SIGNATUR
    # Ueber 1024 Zeichen mit Bild: Bild mit kurzer Ueberschrift, danach der komplette Text.
    if EIN_BEITRAG or tg_laenge(text) > TG_CAPTION:
        return sende_bild_und_text(token, collect_images(item), text, kurze_ueberschrift(item, text),
                                   ein_beitrag=EIN_BEITRAG)

    # Bilder: bei einer Absage von Telegram (HTTP 4xx) geht der Beitrag als reiner Text raus.
    # Andere Stoerungen (Zeitueberschreitung) brechen ab, damit nie Bild und Text doppelt erscheinen.
    images = collect_images(item) if len(text) <= 1024 else []
    if len(images) == 1:
        try:
            return tg_upload(token, "sendPhoto", {"chat_id": CHAT_ID, "caption": text, "parse_mode": "HTML"},
                             {"photo": images[0]})
        except RuntimeError as e:
            print(f"Foto abgelehnt, sende Text: {e}")
    elif len(images) > 1:
        media = [{"type": "photo", "media": f"attach://bild{i}"} for i in range(len(images))]
        media[0]["caption"] = text
        media[0]["parse_mode"] = "HTML"
        try:
            return tg_upload(token, "sendMediaGroup", {"chat_id": CHAT_ID, "media": json.dumps(media)},
                             {f"bild{i}": img for i, img in enumerate(images)})
        except RuntimeError as e:
            print(f"Fotos abgelehnt, sende Text: {e}")
    return tg_api(token, "sendMessage", {
        "chat_id": CHAT_ID,
        "text": text,
        "parse_mode": "HTML",
        "disable_web_page_preview": True,
    })


def pruefen(token: str) -> int:
    """Prueft Bot, Kanal, Post-Recht und Drive-Ordner. Sendet keine Nachricht."""
    ok = True
    if GRUPPE and not CHAT_ID:
        gruppe_finden(token)
        if not CHAT_ID:
            print(f"[{KANAL}] Gruppen-ID fehlt: Secret TELEGRAM_CHAT_ID_KRYPTO_KURZCHECK setzen (Telegram Web oder Desktop zeigt die ID).")
            ok = False
    try:
        me = tg_api(token, "getMe", {})["result"]
        if not CHAT_ID:
            raise RuntimeError(f"Bot @{me.get('username')} gueltig, Gruppen-ID fehlt")
        chat = tg_api(token, "getChat", {"chat_id": CHAT_ID})["result"]
        member = tg_api(token, "getChatMember", {"chat_id": CHAT_ID, "user_id": me["id"]})["result"]
        if GRUPPE:
            st = member.get("status")
            rechte = chat.get("permissions") or {}
            if chat.get("type") == "channel":
                darf_text = darf_foto = st == "creator" or bool(member.get("can_post_messages"))
            elif st in ("creator", "administrator"):
                darf_text, darf_foto = True, True
            elif st == "member":
                darf_text = rechte.get("can_send_messages", True)
                darf_foto = rechte.get("can_send_photos", darf_text)
            elif st == "restricted":
                darf_text = bool(member.get("can_send_messages"))
                darf_foto = bool(member.get("can_send_photos"))
            else:
                darf_text = darf_foto = False
            darf = bool(darf_text and darf_foto)
            print(f"[{KANAL}] Bot @{me.get('username')} (ID {me.get('id')}) | Gruppe {chat.get('title')} | "
                  f"Typ {chat.get('type')} | Status {st} | Text erlaubt: {darf_text} | Bilder erlaubt: {darf_foto}")
        else:
            darf = member.get("status") == "creator" or bool(member.get("can_post_messages"))
            print(f"[{KANAL}] Bot @{me.get('username')} | Kanal {chat.get('title')} (@{chat.get('username')}) | "
                  f"Status {member.get('status')} | darf posten: {darf}")
        ok = ok and darf
    except Exception as e:
        print(f"[{KANAL}] Telegram-Pruefung gescheitert: {e}")
        ok = False
    try:
        html = fetch_text(f"https://drive.google.com/embeddedfolderview?id={FOLDER_ID}#list")
        n = len(set(re.findall(name_re(), html)))
        lesbar = "flip-entry" in html or "folder" in html.lower()
        print(f"[{KANAL}] Drive-Ordner {FOLDER_ID}: oeffentlich lesbar: {lesbar}, passende Dateien: {n}")
    except Exception as e:
        print(f"[{KANAL}] Drive-Ordner unlesbar: {e}")
        ok = False
    return 0 if ok else 1


def main() -> int:
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--kanal", default="unn")
    ap.add_argument("--trocken", action="store_true", help="nur anzeigen, weder senden noch speichern")
    ap.add_argument("--pruefen", action="store_true", help="Bot, Kanal und Ordner pruefen, ohne zu senden")
    ap.add_argument("--kurse", action="store_true", help="nur den taeglichen Kurs-Schnappschuss holen (ab 07:30 Uhr DE)")
    ap.add_argument("--erzwingen", action="store_true", help="mit --kurse: Schnappschuss sofort holen")
    ap.add_argument("--gruppe-suchen", action="store_true", help="nur die Gruppe ueber getUpdates suchen, sendet nichts")
    args = ap.parse_args()
    waehle_kanal(args.kanal)

    if args.kurse:
        return kurse_aktualisieren(args.erzwingen)

    token = os.environ.get(TOKEN_ENV, "").strip()
    if not token and not args.trocken:
        print(f"FEHLER: {TOKEN_ENV} fehlt.", file=sys.stderr)
        return 1
    if args.gruppe_suchen:
        if not CHAT_ID:
            gruppe_finden(token)
        print(f"[{KANAL}] Gruppe: {CHAT_ID or 'unbekannt'}")
        return 0
    if args.pruefen:
        return pruefen(token)
    if GRUPPE and not CHAT_ID and not args.trocken:
        if not AUTO_SUCHEN:
            print(f"[{KANAL}] Gruppen-ID fehlt – Beitraege warten (Suche nur ueber --pruefen).")
            return 0
        if not gruppe_finden(token):
            print(f"[{KANAL}] Gruppe unbekannt – Beitraege warten, bis der Bot in der Gruppe ist.")
            return 0

    now_utc = datetime.now(timezone.utc)
    sent = load_sent()
    changed = False
    sent_now = 0

    recent = list_recent_drive_files(now_utc)
    print(f"[{KANAL}] Drive-Pruefung ({now_utc.strftime('%Y-%m-%dT%H:%M:%SZ')}): {len(recent)} Datei(en) im {SCAN_WINDOW_MIN}-Min-Fenster.")

    for fname, file_id, fname_ts in recent:
        if fname in sent:
            continue
        raw = fetch_text(f"https://drive.google.com/uc?export=download&id={file_id}")
        try:
            payload = json.loads(raw)
        except Exception as e:
            print(f"Uebersprungen ({fname}): ungueltiges JSON ({e})")
            continue

        items = payload if isinstance(payload, list) else [payload]
        for idx, item in enumerate(items):
            if not isinstance(item, dict) or not item.get("text"):
                continue
            item_id = str(item.get("id") or f"{fname}#{idx}")
            if item_id in sent:
                continue

            created = parse_iso_utc(item.get("created_at") or item.get("zeit") or "") or fname_ts
            # "senden_ab": fester Sendezeitpunkt (ISO-UTC), z. B. 08:00 Uhr deutscher Zeit.
            ab = parse_iso_utc(item.get("senden_ab") or "")
            if ab and now_utc < ab:
                print(f"Wartet bis {ab.strftime('%Y-%m-%dT%H:%M:%SZ')}: {item_id}")
                continue
            if ab and ab > created:
                created = ab
            age_min = (now_utc - created).total_seconds() / 60.0
            if age_min > MAX_MIN:
                print(f"Verfallen ({item_id}, {age_min:.0f} Min > {MAX_MIN} Min) – nicht gesendet.")
                sent[item_id] = {
                    "file": fname,
                    "skipped": "expired",
                    "age_min": round(age_min, 1),
                    "checked_at": now_utc.isoformat(),
                }
                changed = True
                continue

            if sent_now >= MAX_SEND:
                print(f"Wartet auf den naechsten Durchlauf: {item_id}")
                continue
            if args.trocken:
                vorschau = (item.get("text") or "").rstrip()
                if not vorschau.endswith(SIGNATUR):
                    vorschau += "\n\n" + SIGNATUR
                print(f"TROCKEN an {CHAT_ID} ({item_id}):\n{vorschau}\n  personen={item.get('personen')} bilder={item.get('bilder')}")
                if item.get("typ") == "kurzcheck":
                    kurzcheck_bild(item)
                    print(f"Kachel: {STATE_DIR / 'kurzcheck_letzte.png'}")
                sent_now += 1
                continue
            try:
                res = send_item(token, item)
            except Exception as e:
                print(f"Senden gescheitert ({item_id}): {e}", file=sys.stderr)
                continue
            sent_now += 1
            msg = res.get("result")
            msg_id = msg[0].get("message_id") if isinstance(msg, list) else (msg or {}).get("message_id")
            print(f"GESENDET: {item_id} -> message_id={msg_id}")
            sent[item_id] = {
                "file": fname,
                "message_id": msg_id,
                "sent_at": now_utc.isoformat(),
            }
            LAST_FILE.write_text(f"{now_utc.isoformat()} | {item_id} | message_id={msg_id}\n", encoding="utf-8")
            save_sent(sent)  # sofort sichern, damit ein spaeterer Abbruch nie zu einem zweiten Versand fuehrt
            changed = True

    if changed and not args.trocken:
        save_sent(sent)
    return 0


if __name__ == "__main__":
    sys.exit(main())
