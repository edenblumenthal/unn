# tools/

Neu aufgebaut am 12.12.2026 nach den Beschreibungen in den geplanten Aufgaben; das frühere Repository ging verloren.

| Datei | Zweck |
| --- | --- |
| `gen.py` | Instagram 1080×1350 und Storys 1080×1920: `s_hook`, `s_point`, `s_proof`, `s_memo`, `s_mail`, `s_chat`, `s_list`, `s_vs`, `s_bingo`, `s_question`, `s_cta`, `s_story`, `build()`, `sheet()`; dazu `banned()` und `check_text()` |
| `x_gen.py` | X, Threads, Facebook 1600×900: `x_card`, `x_vs`, `x_chat`, `x_meme`, `x_list`, `build_x()` |
| `pin_gen.py` | Pinterest 1000×1500 (Stil 2): `pin2`, `vz_bubble`, `vz_bars`, `vz_curve`, `vz_num`, `vz_card`, `vz_stamp`, `vz_flow`, `vz_vs2`, `build_pin()`, `pin_link()` |
| `kennzahlen.py` | Täglicher Zahlen-Check: liest Metricool-Rohdaten (Instagram, Threads, Pinterest), bewertet jeden Beitrag und schreibt `kennzahlen/auswertung.json` und `.md` für die Content-Aufgaben; `python3 tools/kennzahlen.py selbsttest` prüft ohne echte Daten |
| `beispiele*.py` | Beispieltexte und Vorlagen je Kanal; jede Datei lässt sich mit `python3 tools/<datei>` prüfen oder rendern |

Vorbereitung im Scratch-Verzeichnis: `npm i @fontsource/montserrat @fontsource/libre-baskerville playwright`, dann `NM=<pfad>/node_modules` und `OUT=<ausgabeordner>` setzen. Ausgabe: `<OUT>/<name>/<name>-01.png`. `build*()` meldet je Bild `over`, `overlap`, `bad`; alles muss `false` bzw. leer sein. Der Wert `k` zeigt, ob die Schrift automatisch verkleinert wurde (1 = unverändert).
