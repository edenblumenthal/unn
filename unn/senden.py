#!/usr/bin/env python3
"""UNN Telegram-Versand fuer GitHub Actions: liest neue unn-*.json aus dem oeffentlichen UNN-Drive-Ordner und sendet sie an @unabhaengig_neutral."""
import json
import os
import re
import sys
import urllib.error
import urllib.request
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

    images = item.get("images") or []
    if isinstance(images, list) and len(images) == 1 and len(text) <= 1024:
        return tg_api(token, "sendPhoto", {
            "chat_id": CHAT_ID,
            "photo": images[0],
            "caption": text,
            "parse_mode": "HTML",
        })
    if isinstance(images, list) and len(images) > 1 and len(text) <= 1024:
        media = []
        for idx, img in enumerate(images[:10]):
            entry = {"type": "photo", "media": img}
            if idx == 0:
                entry["caption"] = text
                entry["parse_mode"] = "HTML"
            media.append(entry)
        return tg_api(token, "sendMediaGroup", {
            "chat_id": CHAT_ID,
            "media": media,
        })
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
            changed = True

    if changed:
        save_sent(sent)
    return 0


if __name__ == "__main__":
    sys.exit(main())
