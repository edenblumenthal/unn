#!/usr/bin/env python3
"""UNN Telegram-Versand fuer GitHub Actions: liest neue unn-*.json aus dem oeffentlichen UNN-Drive-Ordner und sendet sie an @unabhaengig_neutral."""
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
    m = re.match(r"^unn-(\d{8}T\d{6}Z)\.json$", name)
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
        r'/file/d/([A-Za-z0-9_-]+)[^<]*?</a>.*?flip-entry-title">(unn-\d{8}T\d{6}Z\.json)<',
        re.S,
    )
    matches = pattern.findall(html)
    if not matches:
        # Fallback: loose pairing within 600 chars
        loose = re.compile(r'/file/d/([A-Za-z0-9_-]+).{0,600}?(unn-\d{8}T\d{6}Z\.json)', re.S)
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
    text = (item.get("text") or "").rstrip()
    if not text:
        raise ValueError("Leerer Beitragstext")
    if not text.endswith("@unabhaengig_neutral"):
        text += "\n\n@unabhaengig_neutral"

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


def main() -> int:
    token = os.environ.get("TELEGRAM_TOKEN", "").strip()
    if not token:
        print("FEHLER: TELEGRAM_TOKEN fehlt.", file=sys.stderr)
        return 1

    now_utc = datetime.now(timezone.utc)
    sent = load_sent()
    changed = False
    sent_now = 0

    recent = list_recent_drive_files(now_utc)
    print(f"Drive-Pruefung ({now_utc.strftime('%Y-%m-%dT%H:%M:%SZ')}): {len(recent)} Datei(en) im {SCAN_WINDOW_MIN}-Min-Fenster.")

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

    if changed:
        save_sent(sent)
    return 0


if __name__ == "__main__":
    sys.exit(main())
