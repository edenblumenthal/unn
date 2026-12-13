# kennzahlen/

Täglicher Zahlen-Check für Instagram (_chrisalcatrez_), Threads und Pinterest der Metricool-Marke „_chrisalcatrez_“ (blogId 7110005). Auftrag von Chris vom 14.12.2026 samt Nachschärfung (Vorbilder, 1 % pro Tag, Fenster 28 und 7 Tage).

## Ablauf jeden Tag

1. **07:13 Uhr deutscher Zeit** – geplante Aufgabe „Zahlen-Check Instagram, Threads, Pinterest (täglich)“:
   - prüft in Metricool, ob Instagram, Threads und Pinterest verbunden sind,
   - holt die Beiträge der letzten 90 Tage samt Kennzahlen und die Follower,
   - legt die Antworten roh in einen Ordner und ruft `python3 tools/kennzahlen.py einlesen --roh <ordner>` auf,
   - committet die Dateien in diesem Ordner und meldet sich nur, wenn ein Kanal fehlt oder etwas scheitert.
2. **Ab 11:07 Uhr** – die Content-Aufgaben „Instagram-Vorrat mit Zahlen“ (11:07), „Threads und Facebook-Vorrat mit Zahlen“ (11:43) und „Pinterest-Vorrat mit Zahlen“ (12:23) lesen `auswertung.json` bzw. `auswertung.md`, bevor sie Format, Hook und Thema wählen, setzen genau die eine Stellschraube des Tages in genau einem neuen Beitrag um und vermerken in der Themenliste je Beitrag `Zahlen: Stellschraube <Schlüssel>`, `Zahlen: Grundrichtung <Schlüssel>` oder `Zahlen: Rotation` (Threads zusätzlich ` · eigene Antworten N`).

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
| `auswertung.json` | je Plattform: Stellschraube des Tages, aktive Grundrichtung, Vorbilder mit Merkmalen und tragender Kennzahl, gemeinsame Muster, Fenster 28 Tage (Signal, Gruppen), Fenster 7 Tage (Signal, Top- und schwächste Hooks), Ergebnisse bisheriger Stellschrauben, bewährte und ruhende Stellschrauben; dazu unter `zustand` der Verlauf für die Folgetage |
| `auswertung.md` | dasselbe zum Lesen |

## Bewertung

- Erfasst werden je Beitrag, soweit Metricool sie liefert: Reichweite, Impressionen bzw. Aufrufe, Reichweite außerhalb der Follower, Speichern, Teilen, Klicks (Link bzw. ausgehend), Pin-Klicks, Likes, Kommentare bzw. Antworten, Reposts, Zitate, Interaktionen, Profilbesuche, neue Follower.
- Wert eines Beitrags: Speichern × 3 + Teilen × 3 + Klicks × 2 + Reposts × 2 + Zitate × 2 + Kommentare × 1 + Pin-Klicks × 0,5 + Likes × 0,25.
- Index: 60 % Wert je 1.000 Reichweite (geglättet), 25 % Reichweite, 15 % Anteil außerhalb der Follower (fehlt eine Größe, verteilt sich das Gewicht auf die übrigen), jeweils im Verhältnis zum Median der Plattform. Index 1,0 = Median, Obergrenze 5.
- Bewertet werden Beiträge ab 20 Stunden Alter und bis 90 Tage. Storys zählen nur in den Rohdaten.
- Threads: Metricool zählt die eigenen Folgebeiträge einer Antwortkette als Antworten mit. Steht in der Themenliste „eigene Antworten N“, wird N abgezogen; ohne Angabe gelten bei Format Thread oder ab 4 Antworten alle als eigene.
- Gruppen: Format, Hook-Mechanik (Liste mit Zahl, Zahl und Schaden, Frage, Geständnis, Warnung, Zahl, Aussage), Hook-Länge, Themenfeld (Betrug, Sicherheit, Einstieg, Psychologie, Geldentwertung), bei Threads die Variante, bei Pinterest Farbe und Pinnwand.

## Regeln (Vorgabe von Chris)

**Vorbilder.** Die drei zahlenmäßig stärksten bisherigen Beiträge je Plattform (bis 90 Tage, ab 20 Reichweite oder Wert 3) mit Thema, Format, Hook-Mechanik und Wortzahl der ersten Zeile, Aufbau-Merkmalen (Zahl oder Geldbetrag in der ersten Zeile, Ich-Form, Frage, Liste im Text, kurze Sätze, Nutzwert zum Aufheben), Verständlichkeit (Wörter je Satz) und der Kennzahl, die sie getragen hat (Reichweite, Speichern, Teilen, Klicks, Antworten oder Reposts, mindestens 1,3-fach des Plattform-Schnitts). Merkmale, die mindestens zwei Vorbilder teilen und die übrigen Beiträge seltener haben, stehen als gemeinsame Muster darunter.

**1 % pro Tag.** Je Plattform und Tag genau eine Stellschraube, umgesetzt in genau einem neuen Beitrag; alles andere folgt der Rotation. Am selben Tag bleibt sie gleich, am Folgetag kommt möglichst eine andere Art an die Reihe. Reihenfolge der Arten:
1. Grundrichtung (nur 28 Tage, höchstens eine je Plattform und Woche): Format, Themenfeld, Variante oder Farbe eine Stufe öfter (Gruppe aus mindestens 2 Beiträgen ab dem 1,2-Fachen des Medians, ein zusätzlicher Einsatz in 7 Tagen) oder eine Stufe seltener (mindestens 3 Beiträge bis zum 0,7-Fachen, nächster Rotationsplatz einmal überspringen). Nichts fällt ganz raus.
2. Hook-Mechanik (nur 7 Tage): Mechanik mit mindestens 2 Beiträgen ab dem 1,15-Fachen des Medians.
3. Einstieg (nur 7 Tage): Länge der ersten Zeile mit mindestens 2 Beiträgen ab dem 1,15-Fachen.
4. Vorbild-Element: ein einzelnes Merkmal der Vorbilder, das die übrigen Beiträge seltener haben.
Ohne belastbare Zahlen lautet die Stellschraube „keine“.

**Zwei Fenster.** Hauptfenster 28 Tage (mindestens 6 Beiträge, 300 Reichweite, Wert 15) für Themen, Formate und Grundrichtung; schnelles Fenster 7 Tage (mindestens 3 Beiträge, 100 Reichweite, Wert 5) für Hooks und Einstiege. Fehlt einem Fenster das Mindest-Signal, ruhen dessen Regeln.

**Nachmessen.** Beiträge mit „Zahlen: Stellschraube <Schlüssel>“ oder „Zahlen: Grundrichtung <Schlüssel> +1“ werden gegen den Median der 28 Tage gemessen. Ab 2 Beiträgen: ab dem 1,1-Fachen „trägt“ (bleibt als bewährte Option), bis zum 0,8-Fachen „schwächer“ (ruht 14 Tage), dazwischen „neutral“.

Die Auswertung gilt bis drei Tage nach dem Stand. Ist sie älter oder fehlt sie, arbeiten die Content-Aufgaben nach ihrer festen Rotation.

## Feste Vorgaben von Chris (gelten immer)

- Keine Reels, keine Videos, keine Kamera-Auftritte: nur kamerafreie Formate (Karussell, Infografik, Text- und Grafikbeitrag, Pin, Thread).
- Kein Geld ausgeben: keine bezahlten Anzeigen, kein Boost, keine bezahlten Tools.
- Keine Test-, Probe- oder Platzhalterbeiträge auf echten Konten; Prüfungen nur lokal.
- Planung und Veröffentlichung immer in deutscher Zeit (Europe/Berlin).

## Prüfen ohne echte Daten

`python3 tools/kennzahlen.py selbsttest` rechnet mit erfundenen Beispieldaten in einem Ordner unter /tmp und schreibt nichts in dieses Repository.
