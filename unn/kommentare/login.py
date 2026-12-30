"""Einmalige Anmeldung des Antwort-Kontos. Gibt nichts Vertrauliches aus.
Daten und Code kommen verschluesselt (RSA, Schluessel lebt nur in diesem Lauf) ueber den Zweig,
die fertige Sitzung wird mit einem Repo-Secret verschluesselt abgelegt (AES-256)."""
import asyncio, json, os, subprocess, sys, time

D = "unn/kommentare"
BR = os.environ["BR"]
PRIV = "/tmp/priv.pem"


def sh(*a, check=True, **k):
    return subprocess.run(a, check=check, capture_output=True, text=True, **k)


def push(msg, files):
    sh("git", "add", *files)
    if sh("git", "diff", "--cached", "--quiet", check=False).returncode == 0:
        return
    sh("git", "commit", "-q", "-m", msg)
    for _ in range(6):
        if sh("git", "pull", "-q", "--rebase", "origin", BR, check=False).returncode == 0 and \
           sh("git", "push", "-q", "origin", "HEAD:" + BR, check=False).returncode == 0:
            return
        time.sleep(3)
    print("Push gescheitert")


def status(text):
    with open(f"{D}/login_status.txt", "w") as f:
        f.write(time.strftime("%Y-%m-%dT%H:%M:%SZ ", time.gmtime()) + text + "\n")
    push("Kommentare-Login: " + text.split(" ")[0], [f"{D}/login_status.txt"])
    print("STATUS:", text)


def warte(datei, sek):
    ende = time.time() + sek
    while time.time() < ende:
        sh("git", "pull", "-q", "--rebase", "origin", BR, check=False)
        p = f"{D}/{datei}"
        if os.path.exists(p):
            r = subprocess.run(["openssl", "pkeyutl", "-decrypt", "-inkey", PRIV, "-pkeyopt",
                                "rsa_padding_mode:oaep", "-in", p], capture_output=True)
            if r.returncode == 0 and r.stdout:
                return r.stdout.decode().strip()
        time.sleep(5)
    return None


async def main():
    from telethon import TelegramClient, errors, functions
    from telethon.sessions import StringSession

    sh("openssl", "genrsa", "-out", PRIV, "2048")
    sh("openssl", "rsa", "-in", PRIV, "-pubout", "-out", f"{D}/login_pub.pem")
    for alt in ("login_daten.enc", "login_code.enc"):
        if os.path.exists(f"{D}/{alt}"):
            sh("git", "rm", "-q", "-f", f"{D}/{alt}")
    push("Kommentare-Login: Schluessel", [f"{D}/login_pub.pem"])
    status("bereit")

    roh = warte("login_daten.enc", 240)
    if not roh:
        status("abbruch_keine_daten")
        return 1
    d = json.loads(roh)
    for v in (str(d["i"]), d["h"], d["p"]):
        print("::add-mask::" + v)
    client = TelegramClient(StringSession(), int(d["i"]), d["h"])
    await client.connect()
    try:
        await client.send_code_request(d["p"])
    except Exception as e:
        status("code_anfrage_gescheitert " + type(e).__name__)
        return 1
    status("code_gesendet")

    code = warte("login_code.enc", 900)
    if not code:
        status("abbruch_kein_code")
        return 1
    print("::add-mask::" + code)
    try:
        await client.sign_in(d["p"], code)
    except errors.SessionPasswordNeededError:
        status("zweistufige_bestaetigung_aktiv")
        return 1
    except Exception as e:
        status("anmeldung_gescheitert " + type(e).__name__)
        return 1

    sitzung = client.session.save()
    print("::add-mask::" + sitzung)
    blob = json.dumps({"i": int(d["i"]), "h": d["h"], "s": sitzung})
    r = subprocess.run(["openssl", "enc", "-aes-256-cbc", "-pbkdf2", "-iter", "600000", "-salt", "-a", "-A",
                        "-pass", "env:KEY", "-out", f"{D}/sitzung.enc"], input=blob.encode(), capture_output=True)
    if r.returncode != 0:
        status("ablage_gescheitert")
        return 1
    push("Kommentare-Login: Sitzung", [f"{D}/sitzung.enc"])

    info = []
    try:
        kanal = await client.get_entity("selbstschutzcourage")
        voll = await client(functions.channels.GetFullChannelRequest(kanal))
        gid = voll.full_chat.linked_chat_id
        info.append("gruppe_gefunden=" + str(bool(gid)))
        if gid:
            gruppe = await client.get_entity(gid)
            try:
                rechte = await client.get_permissions(gruppe, "me")
                info.append("admin=" + str(bool(rechte.is_admin)))
                info.append("anonym=" + str(bool(getattr(rechte, "anonymous", False))))
            except Exception as e:
                info.append("rechte=" + type(e).__name__)
            try:
                sa = await client(functions.channels.GetSendAsRequest(peer=gruppe))
                info.append("senden_als=" + "/".join(getattr(c, "title", "ich") for c in list(sa.chats) + list(sa.users)))
            except Exception as e:
                info.append("senden_als=" + type(e).__name__)
    except Exception as e:
        info.append("pruefung=" + type(e).__name__)
    await client.disconnect()
    status("angemeldet " + " ".join(info))
    return 0


sys.exit(asyncio.run(main()))
