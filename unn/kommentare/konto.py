"""Oeffnet die verschluesselt abgelegte Sitzung des Antwort-Kontos. Gibt nichts Vertrauliches aus."""
import json, subprocess

D = "unn/kommentare"


def oeffnen():
    from telethon import TelegramClient
    from telethon.sessions import StringSession
    r = subprocess.run(["openssl", "enc", "-d", "-aes-256-cbc", "-pbkdf2", "-iter", "600000", "-a", "-A",
                        "-pass", "env:KEY", "-in", f"{D}/sitzung.enc"], capture_output=True)
    if r.returncode != 0:
        raise SystemExit("Sitzung laesst sich nicht oeffnen")
    d = json.loads(r.stdout)
    for v in (str(d["i"]), d["h"], d["s"]):
        print("::add-mask::" + v)
    return TelegramClient(StringSession(d["s"]), d["i"], d["h"])


async def gruppe_holen(client):
    from telethon import functions
    kanal = await client.get_entity("selbstschutzcourage")
    voll = await client(functions.channels.GetFullChannelRequest(kanal))
    return kanal, await client.get_entity(voll.full_chat.linked_chat_id)
