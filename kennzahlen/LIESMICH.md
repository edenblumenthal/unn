# kennzahlen/

Täglicher Zahlen-Check für Instagram (_chrisalcatrez_), Threads und Pinterest der Metricool-Marke „_chrisalcatrez_“ (blogId 7110005). Auftrag von Chris vom 14.12.2026.

## Ablauf jeden Tag

1. **07:13 Uhr deutscher Zeit** – geplante Aufgabe „Zahlen-Check Instagram, Threads, Pinterest (täglich)“:
   - prüft in Metricool, ob Instagram, Threads und Pinterest verbunden sind,
   - holt die Beiträge der letzten 30 Tage (Pinterest 60) samt Kennzahlen und die Follower,
   - legt die Antworten roh in einen Ordner und ruft `python3 tools/kennzahlen.py einlesen --roh <ordner>` auf,
   - committet die Dateien in diesem Ordner und meldet sich nur, wenn ein Kanal fehlt oder etwas scheitert.
2. **Ab 11:07 Uhr** – die Content-Aufgaben „Instagram-Vorrat mit Zahlen“ (11:07), „Threads und Facebook-Vorrat mit Zahlen“ (11:43) und „Pinterest-Vorrat mit Zahlen“ (12:23) lesen `auswertung.json` bzw. `auswertung.md`, bevor sie Format, Hook und Thema wählen, wenden die Regeln an und vermerken in der Themenliste je Beitrag die Spalte `Zahlen: <angewendet>`.

## Geplante Aufgaben (Stand 13.12.2026, deutsche Zeit)

| Aufgabe | Zeit | Stand |
| --- | --- | --- |
| Zahlen-Check Instagram, Threads, Pinterest (täglich) | 07:13 | aktiv |
| Instagram-Vorrat mit Zahlen (täglich) | 11:07 | aktiv |
| Threads und Facebook-Vorrat mit Zahlen (täglich) | 11:43 | aktiv |
| Pinterest-Vorrat mit Zahlen (täglich) | 12:23 | aktiv |
| X-Vorrat neu (täglich) | 12:47 | aktiv; plant erst, wenn X in Metricool verbunden ist, und erinnert montags und donnerstags an die Verbindung |
| Instagram-Vorrat (Code) | wie bisher | aktiv, unverändert |
| Arbeitsplan neu (täglich) | 06:48 Uhr Caracas-Zeit (11:48 Uhr deutscher Zeit im Winter) | aktiv; ohne Reels, Videos und Kamera-Auftritte, Meta-Anzeigen nur nach Chris' Ja; prüft morgens den Metricool-Vorrat |
| Threads und Facebook-Vorrat (täglich), Pinterest-Vorrat (täglich), X-Vorrat (täglich), Arbeitsplan (täglich) | – | ausgeschaltet am 13.12.2026 (brachen beim Start ab) |

## Dateien

| Datei | Inhalt |
| --- | --- |
| `tage/JJJJ-MM-TT.json` | alle Beiträge des Tages mit Kennzahlen, Zuordnung zur Themenliste (Format, Thema, Farbe, Variante), Hook, Hook-Mechanik, Themenfeld und Index |
| `follower.csv` | Follower je Tag und Netz |
| `verlauf.csv` | Summen der Beiträge der letzten 7 Tage je Tag und Netz (Reichweite, Impressionen, Anteil außerhalb der Follower, Speichern, Teilen, Klicks, Interaktionen) |
| `auswertung.json` | Regeln für die Content-Aufgaben: verstärken, aussetzen (mit Datum), Probe nach Pause, Top-Hooks, schwächste Hooks, alle Gruppenwerte, feste Vorgaben |
| `auswertung.md` | dieselben Regeln zum Lesen |

## Bewertung

- Erfasst werden je Beitrag, soweit Metricool sie liefert: Reichweite, Impressionen bzw. Aufrufe, Reichweite außerhalb der Follower, Speichern, Teilen, Klicks (Link bzw. ausgehend), Pin-Klicks, Likes, Kommentare bzw. Antworten, Reposts, Zitate, Interaktionen, Profilbesuche, neue Follower.
- Wert eines Beitrags: Speichern × 3 + Teilen × 3 + Klicks × 2 + Reposts × 2 + Zitate × 2 + Kommentare × 1 + Pin-Klicks × 0,5 + Likes × 0,25.
- Index: 60 % Wert je 1.000 Reichweite, 25 % Reichweite, 15 % Anteil außerhalb der Follower (fehlt eine Größe, verteilt sich das Gewicht auf die übrigen), jeweils im Verhältnis zum Median der Plattform. Index 1,0 = Median.
- Bewertet werden Beiträge ab 20 Stunden Alter, Instagram und Threads bis 30 Tage, Pinterest bis 60 Tage. Storys zählen nur in den Rohdaten.
- Gruppen: Format, Hook-Mechanik (Liste mit Zahl, Zahl und Schaden, Frage, Geständnis, Warnung, Zahl, Aussage), Themenfeld (Betrug, Sicherheit, Einstieg, Psychologie, Geldentwertung), bei Threads die Variante, bei Pinterest Farbe und Pinnwand.

## Regeln (je Plattform ab 6 bewerteten Beiträgen, zusammen mindestens 300 Reichweite und Wert 15)

Darunter steht in `auswertung.md` „Zu wenig Signal“, und die Content-Aufgaben arbeiten nach ihrer festen Rotation. Stand 13.12.2026 gilt das für alle drei Plattformen.


- **Verstärken**: Gruppe mit mindestens 2 Beiträgen und Index ab 1,2. Die Content-Aufgabe setzt sie öfter ein und variiert die Mechanik mit neuem Wortlaut und neuem Fall.
- **Aussetzen**: Gruppe mit mindestens 3 Beiträgen und Index bis 0,7. Pause 14 Tage, danach 7 Tage Probe; nach der Pause zählen für eine neue Pause nur Beiträge, die danach erschienen sind.
- **Top-Hooks** und **schwächste Hooks**: die fünf besten und drei schwächsten Beiträge mit erster Zeile, Mechanik und Zahlen.
- Die Regeln gelten bis drei Tage nach dem Stand. Ist die Auswertung älter oder fehlt sie, arbeiten die Content-Aufgaben nach ihrer festen Rotation.

## Feste Vorgaben von Chris (gelten immer)

- Keine Reels, keine Videos, keine Kamera-Auftritte: nur kamerafreie Formate (Karussell, Infografik, Text- und Grafikbeitrag, Pin, Thread).
- Kein Geld ausgeben: keine bezahlten Anzeigen, kein Boost, keine bezahlten Tools.
- Keine Test-, Probe- oder Platzhalterbeiträge auf echten Konten; Prüfungen nur lokal.
- Planung und Veröffentlichung immer in deutscher Zeit (Europe/Berlin).

## Prüfen ohne echte Daten

`python3 tools/kennzahlen.py selbsttest` rechnet mit erfundenen Beispieldaten in einem Ordner unter /tmp und schreibt nichts in dieses Repository.
