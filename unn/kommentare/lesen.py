"""Liest die Kommentare der letzten Tage aus der Diskussionsgruppe und legt sie verschluesselt ab
(nur fuer den Leseschluessel lese_pub.pem lesbar). Ohne Namen der Schreibenden."""
import asyncio, datetime, json, subprocess, sys
sys.path.insert(0, "unn/kommentare")
import konto

D = konto.D


async def main():
    client = konto.oeffnen()
    await client.connect()
    if not await client.is_user_authorized():
        print("Sitzung ungueltig")
        return 1
    ich = await client.get_me()
    kanal, gruppe = await konto.gruppe_holen(client)
    seit = datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(days=10)
    zeilen = []
    async for m in client.iter_messages(gruppe, limit=600):
        if m.date < seit:
            break
        absender = m.sender
        art = "nutzer"
        if m.fwd_from and getattr(m.fwd_from, "channel_post", None) and m.sender_id in (kanal.id, None) or (m.sender_id and abs(m.sender_id) % 10**10 == kanal.id % 10**10):
            art = "beitrag"
        elif m.sender_id == ich.id:
            art = "wir"
        elif absender is not None and getattr(absender, "bot", False):
            art = "bot"
        elif m.post or (m.sender_id and m.sender_id < 0):
            art = "kanal_oder_gruppe"
        rt = m.reply_to
        zeilen.append({
            "id": m.id, "zeit": m.date.strftime("%Y-%m-%d %H:%M"), "art": art,
            "text": (m.message or "")[:1500], "medien": bool(m.media),
            "antwort_auf": getattr(rt, "reply_to_msg_id", None) if rt else None,
            "faden": getattr(rt, "reply_to_top_id", None) if rt else None,
            "absender": (m.sender_id or 0) % 100000,
        })
    await client.disconnect()
    with open("/tmp/dump.json", "w") as f:
        json.dump(zeilen, f, ensure_ascii=False)
    subprocess.run("openssl rand -hex 32 > /tmp/k", shell=True, check=True)
    subprocess.run(["openssl", "enc", "-aes-256-cbc", "-pbkdf2", "-pass", "file:/tmp/k", "-in", "/tmp/dump.json",
                    "-out", f"{D}/kommentare.enc"], check=True)
    subprocess.run(["openssl", "pkeyutl", "-encrypt", "-pubin", "-inkey", f"{D}/lese_pub.pem", "-pkeyopt",
                    "rsa_padding_mode:oaep", "-in", "/tmp/k", "-out", f"{D}/kommentare.key.enc"], check=True)
    print("Kommentare gelesen:", len(zeilen))
    return 0


sys.exit(asyncio.run(main()))
