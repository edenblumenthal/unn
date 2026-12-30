"""Schickt einmal das Wort "Test" in die Diskussionsgruppe von @selbstschutzcourage."""
import json, os, sys, urllib.request, urllib.error

TOKEN = os.environ.get("TELEGRAM_TOKEN_SELBSTSCHUTZCOURAGE", "")


def api(method, payload):
    req = urllib.request.Request(
        f"https://api.telegram.org/bot{TOKEN}/{method}",
        data=json.dumps(payload).encode(),
        headers={"Content-Type": "application/json"},
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        try:
            return json.load(e)
        except Exception:
            return {"ok": False, "description": f"HTTP {e.code}"}
    except Exception as e:
        return {"ok": False, "description": type(e).__name__}


if not TOKEN:
    print("Secret fehlt")
    sys.exit(1)
chat = api("getChat", {"chat_id": "@selbstschutzcourage"})
gruppe = (chat.get("result") or {}).get("linked_chat_id")
if not gruppe:
    print("Keine verknuepfte Diskussionsgruppe gefunden:", chat.get("description", "linked_chat_id leer"))
    sys.exit(1)
ich = (api("getMe", {}).get("result") or {})
mitglied = (api("getChatMember", {"chat_id": gruppe, "user_id": ich.get("id")}).get("result") or {})
print("Bot-Status in der Gruppe:", mitglied.get("status"), "| anonym:", mitglied.get("is_anonymous"))
antwort = api("sendMessage", {"chat_id": gruppe, "text": "Test"})
if antwort.get("ok"):
    r = antwort["result"]
    print("GESENDET, message_id", r["message_id"])
    print("Absender laut Telegram: from =", (r.get("from") or {}).get("first_name"), "| sender_chat =", (r.get("sender_chat") or {}).get("title"), "| Gruppentitel =", (r.get("chat") or {}).get("title"))
else:
    print("NICHT GESENDET:", antwort.get("description"))
    sys.exit(1)
