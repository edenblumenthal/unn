"""Sendet die Antworten aus antworten.json als Antwort auf den jeweiligen Kommentar, in ruhigem Tempo.
Jede Kommentar-ID wird nur einmal beantwortet (beantwortet.json)."""
import asyncio, json, os, random, sys
sys.path.insert(0, "unn/kommentare")
import konto

D = konto.D


async def main():
    liste = json.load(open(f"{D}/antworten.json"))
    pfad = f"{D}/beantwortet.json"
    fertig = json.load(open(pfad)) if os.path.exists(pfad) else []
    offen = [a for a in liste if a["id"] not in fertig]
    if not offen:
        print("Nichts offen")
        return 0
    client = konto.oeffnen()
    await client.connect()
    if not await client.is_user_authorized():
        print("Sitzung ungueltig")
        return 1
    _, gruppe = await konto.gruppe_holen(client)
    rc = 0
    for n, a in enumerate(offen):
        try:
            async with client.action(gruppe, "typing"):
                await asyncio.sleep(min(12, 3 + len(a["text"]) / 60))
            await client.send_message(gruppe, a["text"], reply_to=a["id"])
            fertig.append(a["id"])
            json.dump(fertig, open(pfad, "w"))
            print("Antwort gesendet auf", a["id"])
        except Exception as e:
            print("Antwort gescheitert auf", a["id"], type(e).__name__)
            rc = 1
            if type(e).__name__ in ("FloodWaitError", "UserDeactivatedBanError", "AuthKeyUnregisteredError", "ChatWriteForbiddenError"):
                break
        if n < len(offen) - 1:
            await asyncio.sleep(random.randint(50, 110))
    await client.disconnect()
    return rc


sys.exit(asyncio.run(main()))
