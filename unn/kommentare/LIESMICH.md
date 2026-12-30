# Kommentare beantworten (@selbstschutzcourage)

Die Antworten auf Kommentare in der Diskussionsgruppe laufen ueber ein eigenes Telegram-Konto.

- `sitzung.enc`: Sitzung des Kontos, AES-256-verschluesselt mit einem Repo-Secret. Niemals ersetzen oder loeschen.
- `lesen_anstoss.txt` aendern und pushen: der Lauf "Kommentare lesen" legt `kommentare.enc` und
  `kommentare.key.enc` ab (nur mit dem Leseschluessel der Routine lesbar, ohne Namen der Schreibenden).
- `antworten.json` (Liste aus `{"id": Kommentar-ID, "text": Antwort}`) schreiben, `antworten_anstoss.txt` aendern
  und pushen: der Lauf "Kommentare beantworten" sendet jede Antwort einmal, mit Pausen. Erledigte IDs stehen in
  `beantwortet.json`.
