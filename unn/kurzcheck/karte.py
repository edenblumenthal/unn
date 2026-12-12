#!/usr/bin/env python3
"""Krypto-Kurzcheck-Kachel fuer die Kryptofuehrerschein-Gruppe (1024 x 1280 PNG).

Aufruf:  python3 karte.py daten.json ausgabe.png
daten.json hat den Aufbau von unn/kanaele/kryptofuehrerschein/kurse.json:
  {"datum": "2026-12-12", "stand_de": "07:32",
   "coins": [{"name": "Bitcoin", "preis": 47449.0, "change_24h": -2.0}, ...],
   "fng": {"wert": 7}}
"""
import json
import sys
from datetime import date
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent
FONTS = BASE / "fonts"
KOPFBILD = BASE / "kopfbild.jpg"

W, H = 1024, 1280
NAVY = (12, 22, 34)
KARTE = (20, 38, 58)
KASTEN = (18, 29, 47)
ORANGE = (247, 147, 26)
WEISS = (255, 255, 255)
LABEL = (170, 182, 198)
FUSS = (138, 151, 168)
ROT = (255, 92, 92)
GRUEN = (46, 204, 113)

NAME = "Chris"
MARKE = "Kryptoführerschein"
WOCHENTAGE = ["Montag", "Dienstag", "Mittwoch", "Donnerstag", "Freitag", "Samstag", "Sonntag"]


def font(stil: str, groesse: int):
    return ImageFont.truetype(str(FONTS / f"Inter-{stil}.otf"), groesse)


def preis_text(p: float) -> str:
    if p >= 1000:
        s = f"{p:,.0f}"
    elif p >= 0.1:
        s = f"{p:,.2f}"
    else:
        s = f"{p:,.4f}"
    return s.replace(",", "#").replace(".", ",").replace("#", ".") + " $"


def change_text(c: float) -> str:
    c = round(c, 1)
    zahl = f"{abs(c):.1f}".replace(".", ",")
    if c > 0:
        return f"+{zahl} %"
    if c < 0:
        return f"−{zahl} %"
    return f"{zahl} %"


def change_farbe(c: float):
    c = round(c, 1)
    return GRUEN if c > 0 else ROT if c < 0 else LABEL


def fng_text(wert: int):
    if wert <= 24:
        return "extreme Angst", ROT
    if wert <= 44:
        return "Angst", (255, 159, 67)
    if wert <= 55:
        return "neutral", (247, 201, 72)
    if wert <= 75:
        return "Gier", (163, 228, 120)
    return "extreme Gier", GRUEN


def datum_text(iso: str) -> str:
    d = date.fromisoformat(iso)
    return f"{WOCHENTAGE[d.weekday()]}, {d.strftime('%d.%m.%Y')}"


def kopf(canvas: Image.Image, start: int = 430, ende: int = 660):
    """Teleskop-Bild oben, weicher Uebergang in das dunkle Blau (ab start, voll ab ende)."""
    foto = Image.open(KOPFBILD).convert("RGB")
    breite = 1100
    hoehe = round(foto.height * breite / foto.width)
    foto = foto.resize((breite, hoehe), Image.LANCZOS)
    links = 38
    foto = foto.crop((links, 0, links + W, hoehe))
    canvas.paste(foto, (0, 0))
    verlauf = Image.new("L", (1, H), 0)
    for y in range(H):
        if y <= start:
            a = 0
        elif y >= ende:
            a = 255
        else:
            t = (y - start) / (ende - start)
            a = int(255 * (t * t * (3 - 2 * t)))
        verlauf.putpixel((0, y), a)
    verlauf = verlauf.resize((W, H))
    canvas.paste(Image.new("RGB", (W, H), NAVY), (0, 0), verlauf)


def icon(d: ImageDraw.ImageDraw, x: int, y: int):
    """Kleines Balkendiagramm (gezeichnet, kein Emoji)."""
    d.rounded_rectangle((x, y, x + 38, y + 38), radius=7, fill=(236, 240, 245))
    for i, (h, farbe) in enumerate([(16, (59, 181, 74)), (10, (229, 57, 53)), (24, (30, 136, 229))]):
        bx = x + 7 + i * 9
        d.rectangle((bx, y + 32 - h, bx + 6, y + 32), fill=farbe)


def render(daten: dict, ausgabe: str):
    img = Image.new("RGB", (W, H), NAVY)
    kopf(img)

    # Kopf-Kasten (halbtransparent) mit oranger Kante
    ebene = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    e = ImageDraw.Draw(ebene)
    e.rounded_rectangle((46, 41, 527, 162), radius=12, fill=KASTEN + (235,))
    img.paste(ebene, (0, 0), ebene)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((46, 41, 52, 162), radius=3, fill=ORANGE)
    d.rectangle((49, 41, 52, 162), fill=ORANGE)
    icon(d, 76, 64)
    d.text((128, 83), "Krypto-Kurzcheck", font=font("Bold", 40), fill=WEISS, anchor="lm")
    d.text((78, 133), datum_text(daten["datum"]), font=font("Regular", 25), fill=(208, 214, 224), anchor="lm")

    # Name und Marke
    f_name = font("Bold", 30)
    d.text((46, 627), f"{NAME} · ", font=f_name, fill=WEISS, anchor="lm")
    x = 46 + d.textlength(f"{NAME} · ", font=f_name)
    d.text((x, 627), MARKE, font=f_name, fill=ORANGE, anchor="lm")

    # Vier Kurs-Karten
    coins = daten["coins"][:4]
    plaetze = [(46, 668), (521, 668), (46, 855), (521, 855)]
    for (x0, y0), c in zip(plaetze, coins):
        d.rounded_rectangle((x0, y0, x0 + 457, y0 + 169), radius=14, fill=KARTE)
        d.text((x0 + 25, y0 + 38), c["name"], font=font("Regular", 25), fill=LABEL, anchor="lm")
        d.text((x0 + 24, y0 + 88), preis_text(float(c["preis"])), font=font("Bold", 44), fill=WEISS, anchor="lm")
        ch = float(c.get("change_24h") or 0.0)
        d.text((x0 + 25, y0 + 135), change_text(ch), font=font("SemiBold", 26), fill=change_farbe(ch), anchor="lm")

    # Angst-und-Gier-Index
    d.rounded_rectangle((46, 1077, 978, 1160), radius=14, fill=KARTE)
    d.text((70, 1119), "Angst-und-Gier-Index", font=font("Regular", 26), fill=LABEL, anchor="lm")
    fng = daten.get("fng") or {}
    if fng.get("wert") is not None:
        wert = int(fng["wert"])
        label, farbe = fng_text(wert)
        d.text((954, 1119), f"{wert} · {label}", font=font("Bold", 33), fill=farbe, anchor="rm")
    else:
        d.text((954, 1119), "k. A.", font=font("Bold", 33), fill=LABEL, anchor="rm")

    # Fusszeile
    f_fuss = font("Regular", 20)
    d.text((46, 1235), f"Veränderung in 24 Std. · Stand {daten.get('stand_de', '--:--')} Uhr (DE)",
           font=f_fuss, fill=FUSS, anchor="lm")
    d.text((978, 1235), "Keine Anlageberatung", font=f_fuss, fill=FUSS, anchor="rm")

    img.save(ausgabe, "PNG")
    return ausgabe


# ---------------------------------------------------------------- Woechentliche Makroanalyse
MAKRO_KACHELN = [
    ("ppi", "PPI"), ("cpi", "CPI"), ("zinsen", "Zinsen (Fed)"),
    ("inflation", "US-Inflation"), ("arbeitsmarkt", "Arbeitslosenzahlen"), ("schulden", "US-Schuldenstand"),
    ("rsi", "RSI Bitcoin"), ("etf", "Krypto-ETF-Flüsse"), ("fng", "Fear & Greed"),
]
SIGNALFARBE = {"positiv": GRUEN, "negativ": ROT}


def passend(d: ImageDraw.ImageDraw, text: str, stil: str, groesse: int, breite: int, minimum: int = 18):
    """Groesste Schrift bis `groesse`, in der `text` in `breite` passt."""
    while groesse > minimum and d.textlength(text, font=font(stil, groesse)) > breite:
        groesse -= 1
    return font(stil, groesse)


def kopfkasten(d_img: Image.Image, titel: str, unterzeile: str):
    d = ImageDraw.Draw(d_img)
    f_titel = font("Bold", 40)
    breite = int(128 + d.textlength(titel, font=f_titel) + 34)
    ebene = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    e = ImageDraw.Draw(ebene)
    e.rounded_rectangle((46, 41, 46 + breite, 162), radius=12, fill=KASTEN + (235,))
    d_img.paste(ebene, (0, 0), ebene)
    d = ImageDraw.Draw(d_img)
    d.rounded_rectangle((46, 41, 52, 162), radius=3, fill=ORANGE)
    d.rectangle((49, 41, 52, 162), fill=ORANGE)
    icon(d, 76, 64)
    d.text((128, 83), titel, font=f_titel, fill=WEISS, anchor="lm")
    d.text((78, 133), unterzeile, font=font("Regular", 25), fill=(208, 214, 224), anchor="lm")
    return d


def render_makro(daten: dict, ausgabe: str):
    """daten: {"datum": "2026-12-14", "kw": 51, "stand": "14.12.2026, 06:00 Uhr",
               "kacheln": {"ppi": {"wert": "3,1 %", "info": "Erw. 3,0 %", "signal": "neutral"}, ...},
               "quellen": "BLS, BEA, CME, Treasury, SoSoValue, alternative.me"}"""
    img = Image.new("RGB", (W, H), NAVY)
    kopf(img, 330, 560)
    kw = daten.get("kw")
    unter = (f"KW {kw} · " if kw else "") + datum_text(daten["datum"])
    d = kopfkasten(img, "Krypto-Makroanalyse", unter)

    f_name = font("Bold", 30)
    d.text((46, 522), f"{NAME} · ", font=f_name, fill=WEISS, anchor="lm")
    x = 46 + d.textlength(f"{NAME} · ", font=f_name)
    d.text((x, 522), MARKE, font=f_name, fill=ORANGE, anchor="lm")

    kacheln = daten.get("kacheln") or {}
    spalten = [46, 362, 678]
    zeilen = [562, 754, 946]
    for i, (schluessel, titel) in enumerate(MAKRO_KACHELN):
        x0, y0 = spalten[i % 3], zeilen[i // 3]
        k = kacheln.get(schluessel) or {}
        d.rounded_rectangle((x0, y0, x0 + 300, y0 + 176), radius=14, fill=KARTE)
        d.text((x0 + 22, y0 + 34), k.get("titel") or titel,
               font=passend(d, k.get("titel") or titel, "Regular", 23, 256), fill=LABEL, anchor="lm")
        wert = str(k.get("wert") or "k. A.")
        farbe = WEISS
        if schluessel == "fng" and k.get("wert") not in (None, ""):
            try:
                farbe = fng_text(int(str(k["wert"]).split()[0]))[1]
            except ValueError:
                pass
        d.text((x0 + 21, y0 + 88), wert, font=passend(d, wert, "Bold", 40, 258, 24), fill=farbe, anchor="lm")
        info = str(k.get("info") or "")
        if info:
            d.text((x0 + 22, y0 + 140), info, font=passend(d, info, "SemiBold", 21, 258, 15),
                   fill=SIGNALFARBE.get(k.get("signal"), LABEL), anchor="lm")

    f_fuss = font("Regular", 20)
    if daten.get("quellen"):
        q = f"Quellen: {daten['quellen']}"
        d.text((46, 1180), q, font=passend(d, q, "Regular", 20, 932, 14), fill=FUSS, anchor="lm")
    d.text((46, 1235), f"Wöchentliche Makroanalyse · Stand {daten.get('stand', '')}".rstrip(" ·"),
           font=f_fuss, fill=FUSS, anchor="lm")
    d.text((978, 1235), "Keine Anlageberatung", font=f_fuss, fill=FUSS, anchor="rm")
    img.save(ausgabe, "PNG")
    return ausgabe


if __name__ == "__main__":
    daten = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    if len(sys.argv) > 3 and sys.argv[3] == "makro":
        render_makro(daten, sys.argv[2])
    else:
        render(daten, sys.argv[2])
    print(sys.argv[2])
