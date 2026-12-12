#!/usr/bin/env python3
"""Kurs-Schnappschuss fuer den Krypto-Kurzcheck: Bitcoin, Ethereum, Solana, XRP (USD, 24 Std.),
Gesamt-Handelsvolumen des Kryptomarkts und Angst-und-Gier-Index (alternative.me).

Quellen: CoinGecko (frei, ohne Schluessel), Ersatz CryptoCompare. Laeuft in GitHub Actions.
"""
import json
import time
import urllib.request
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

BERLIN = ZoneInfo("Europe/Berlin")
UA = "Mozilla/5.0 (Kurzcheck-Bot; +https://github.com/edenblumenthal/unn)"
COINS = [("bitcoin", "BTC", "Bitcoin"), ("ethereum", "ETH", "Ethereum"),
         ("solana", "SOL", "Solana"), ("ripple", "XRP", "XRP")]


def hole_json(url: str, versuche: int = 3):
    fehler = None
    for i in range(versuche):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
            with urllib.request.urlopen(req, timeout=25) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except Exception as e:  # Netz, Rate-Limit
            fehler = e
            time.sleep(6 * (i + 1))
    raise RuntimeError(f"{url[:60]}: {fehler}")


def kurse_coingecko():
    ids = ",".join(c[0] for c in COINS)
    data = hole_json(f"https://api.coingecko.com/api/v3/simple/price?ids={ids}"
                     "&vs_currencies=usd&include_24hr_change=true")
    out = []
    for cid, _sym, name in COINS:
        d = data[cid]
        out.append({"name": name, "preis": float(d["usd"]), "change_24h": float(d.get("usd_24h_change") or 0.0)})
    return out, "CoinGecko"


def kurse_cryptocompare():
    syms = ",".join(c[1] for c in COINS)
    data = hole_json(f"https://min-api.cryptocompare.com/data/pricemultifull?fsyms={syms}&tsyms=USD")
    out = []
    for _cid, sym, name in COINS:
        d = data["RAW"][sym]["USD"]
        out.append({"name": name, "preis": float(d["PRICE"]), "change_24h": float(d["CHANGEPCT24HOUR"])})
    return out, "CryptoCompare"


def volumen_coingecko():
    try:
        g = hole_json("https://api.coingecko.com/api/v3/global")
        return float(g["data"]["total_volume"]["usd"])
    except Exception as e:
        print(f"Volumen fehlt: {e}")
        return None


def angst_gier():
    try:
        d = hole_json("https://api.alternative.me/fng/?limit=2")["data"]
        heute = int(d[0]["value"])
        gestern = int(d[1]["value"]) if len(d) > 1 else None
        return {"wert": heute, "gestern": gestern, "quelle": "alternative.me"}
    except Exception as e:
        print(f"Angst-und-Gier-Index fehlt: {e}")
        return None


def schnappschuss() -> dict:
    try:
        coins, quelle = kurse_coingecko()
    except Exception as e:
        print(f"CoinGecko gescheitert, nehme CryptoCompare: {e}")
        coins, quelle = kurse_cryptocompare()
    jetzt = datetime.now(timezone.utc)
    vol = volumen_coingecko()
    return {
        "datum": jetzt.astimezone(BERLIN).date().isoformat(),
        "stand_utc": jetzt.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "stand_de": jetzt.astimezone(BERLIN).strftime("%H:%M"),
        "quelle": quelle,
        "coins": coins,
        "volumen_usd": vol,
        "volumen_mrd_usd": round(vol / 1e9, 1) if vol else None,
        "fng": angst_gier(),
    }


if __name__ == "__main__":
    print(json.dumps(schnappschuss(), ensure_ascii=False, indent=2))
