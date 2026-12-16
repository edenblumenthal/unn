# -*- coding: utf-8 -*-
"""Pinterest: Pinnwaende, Link-Funktion und Beispiel-Pins im Stil 2.

PINS: Vorlagen je Visual (Sprechblase, Balken, Kurve, Zahl, Stempel, Karte,
Entscheidungsbaum, Echt gegen Fake, Karussell). Neue Pins mit denselben Feldern anhaengen
(nr, pinnwand, uhrzeit, format, farbe, titel, beschreibung, alt, bau).
Neu geschrieben am 12.12.2026; die frueheren Pins 1 bis 15 gingen verloren. Die Beispiele
hier tragen Buchstaben statt Nummern und sind keine eingeplanten Pins.
Rendern: python3 tools/beispiele_pinterest.py [Schluessel]
"""
import sys
from gen import check_text
from pin_gen import (pin2, vz_bubble, vz_bars, vz_curve, vz_num, vz_card, vz_stamp,
                     vz_flow, vz_vs2, build_pin, pin_link)  # noqa: F401

BOARD_ID = {
    'Krypto für Anfänger': '1101693196287264183',
    'Krypto-Betrug erkennen': '1101693196287264186',
    'Bitcoin sicher aufbewahren': '1101693196287264188',
    'Geld anlegen und Inflation': '1101693196287264189',
    'Krypto': '1101693196287264156',   # Ausweich-Pinnwand
}

PINS = {
    'a': dict(pinnwand='Krypto-Betrug erkennen', uhrzeit='10:40', format='Beispielsatz', farbe='hell',
              titel='Krypto Betrug erkennen: 3 Warnsignale im Support-Chat',
              beschreibung='Krypto Betrug erkennen fängt bei einem Satz an. Ein falscher Support versprach einer Frau aus meiner Community, sie bekomme ihr gesamtes Geld zurück. Währenddessen wurde ihre Wallet leergeräumt. Echter Support schreibt dich nie zuerst an. Welche drei Fehlgriffe Anfänger am meisten Geld kosten, zeige ich im kostenlosen Training über den Link.',
              alt='Sprechblase mit einem Satz eines falschen Supports, darunter drei Warnsignale für Krypto Betrug.',
              bau=lambda: pin2('light', 'Krypto Betrug erkennen: <em>3 Warnsignale</em>',
                               vz_bubble('Sie werden sicherlich Ihr gesamtes Geld zurückbekommen.', 'Wörtlicher Satz, Name geändert'),
                               ['Support schreibt zuerst', 'Will einen Screenshot', 'Verspricht alles zurück'],
                               'Speichern für den nächsten Support-Chat', marks='warn')),
    'b': dict(pinnwand='Krypto für Anfänger', uhrzeit='20:10', format='Balken', farbe='schwarz',
              titel='Krypto für Anfänger: 3 Verluste, 3 Regeln für deinen Einstieg',
              beschreibung='Krypto für Anfänger heißt oft: teuer bezahlen. Bei mir waren es 70.000 $ an eine gefälschte Wallet-App, 5.000 $ in einen Influencer-Coin und bis zu 5.000 $ in ein Cloud-Mining. Aus jedem Verlust wurde eine Regel. Wie daraus ein einfaches System wurde, zeige ich im kostenlosen Training über den Link.',
              alt='Drei Balken mit Verlusten in Dollar und drei Regeln für Krypto Anfänger.',
              bau=lambda: pin2('', 'Krypto für Anfänger: <em>3 Regeln</em> aus 3 Verlusten',
                               vz_bars([('Gefälschte Wallet-App', '70.000 $', 1), ('Influencer-Coin', '5.000 $', .07), ('Cloud-Mining', 'bis 5.000 $', .07)]),
                               ['App nur vom Anbieter', 'Kein Coin auf Zuruf', 'Keine feste Rendite'],
                               'Speichern, bevor du das nächste Mal Geld überweist', size='sm')),
    'c': dict(pinnwand='Krypto für Anfänger', uhrzeit='11:20', format='Kurve', farbe='akzent',
              titel='Bitcoin Sparplan: 4 Regeln, die Anfängern die Hektik nehmen',
              beschreibung='Ein Bitcoin Sparplan ersetzt das Rätseln um den richtigen Zeitpunkt. Ich hab Ende 2024 alle Bitcoin in Panik verkauft. Seitdem halte ich mich an einen festen Rhythmus. Vier kurze Regeln stehen im Bild. Den Rest zeige ich im kostenlosen Training über den Link.',
              alt='Kurve mit Punkten in festem Abstand und vier Regeln für einen Bitcoin Sparplan.',
              bau=lambda: pin2('acc', 'Bitcoin Sparplan: <em>4 Regeln</em> für Anfänger', vz_curve('Ein fester Tag im Monat'),
                               ['Ein fester Tag', 'Ein fester Betrag', 'Kurs ignorieren', 'Jahre statt Wochen'],
                               'Speichern für deinen ersten Kauf')),
    'd': dict(pinnwand='Bitcoin sicher aufbewahren', uhrzeit='19:50', format='Karte', farbe='schwarz',
              titel='Seed Phrase: 12 Wörter, die dein Krypto-Geld schützen',
              beschreibung='Die Seed Phrase sind 12 Wörter, mit denen jeder an deine Wallet kommt. Am Telefon wollte ein Betrüger meine zum „Synchronisieren“. Er bekam zwölf ausgedachte Wörter und rastete aus. Drei Regeln stehen im Bild. Mehr dazu im kostenlosen Training über den Link.',
              alt='Karte mit der Aufschrift 12 Wörter und drei Regeln zur Seed Phrase.',
              bau=lambda: pin2('', 'Seed Phrase: <em>12 Wörter</em> schützen dein Geld', vz_card('12 Wörter', 'gehören nur dir'),
                               ['Nie fotografieren', 'Nie eintippen', 'Nie weitersagen'],
                               'Speichern, bevor du die nächste App lädst')),
    'e': dict(pinnwand='Krypto-Betrug erkennen', uhrzeit='10:15', format='Entscheidungsbaum', farbe='schwarz',
              titel='Krypto Betrug erkennen: 3 Fragen vor jeder Zahlung',
              beschreibung='Krypto Betrug erkennen geht mit drei Fragen. Jede davon hätte mir Geld gespart: Ich hab eine Gebühr vor der Auszahlung gezahlt, an feste Renditen geglaubt und wurde am Telefon nach meinen 12 Wörtern gefragt. Der Baum im Bild ist zum Nachschlagen. Das kostenlose Training findest du über den Link.',
              alt='Entscheidungsbaum mit drei Fragen, um Krypto Betrug zu erkennen.',
              bau=lambda: pin2('', 'Krypto Betrug: <em>3 Fragen</em> vor jeder Zahlung',
                               vz_flow(['Gebühr vor der Auszahlung?', 'Will jemand deine 12 Wörter?', 'Feste Rendite versprochen?'],
                                       'Kein Warnsignal. Trotzdem klein anfangen.'),
                               [], 'Speichern, bevor du das nächste Mal Geld überweist', size='sm')),
    'f': dict(pinnwand='Krypto-Betrug erkennen', uhrzeit='20:40', format='Echt gegen Fake', farbe='hell',
              titel='Falscher Support Krypto: echt gegen Fake auf einen Blick',
              beschreibung='Ein falscher Support in Krypto-Gruppen sieht aus wie Hilfe. In meiner Community verlor eine Frau so rund 1.000 € aus zwei Wallets (Name geändert). Der Vergleich im Bild ist nachgestellt und zeigt, woran du den Unterschied siehst. Das kostenlose Training findest du über den Link.',
              alt='Vergleich: echter Support mit Haken, falscher Support in Krypto-Gruppen mit Kreuzen.',
              bau=lambda: pin2('light', 'Falscher Support Krypto: echt gegen Fake',
                               vz_vs2('Echter Support', ['Antwortet im Ticket', 'Fragt nie nach Wörtern'], 'Fake',
                                      ['Schreibt dich zuerst an', 'Will Screenshot und Wörter'], 'Fake', 'Nachgestellt'),
                               [], 'Speichern für den nächsten Support-Chat', size='sm')),
    'g': dict(pinnwand='Krypto-Betrug erkennen', uhrzeit='11:05', format='Karussell (4 Folien)', farbe='schwarz',
              titel='Krypto Betrug erkennen: 3 Maschen, die mich Geld gekostet haben',
              beschreibung='Krypto Betrug erkennen hab ich teuer bezahlt. Drei Maschen, drei Zahlen: eine gefälschte Wallet-App, eine Gebühr vor der Auszahlung, ein Cloud-Mining mit fester Rendite. Zu jeder Masche stehen zwei Warnzeichen im Bild. Das kostenlose Training findest du über den Link.',
              alt='Vier Folien: Stempel Betrug, danach drei Maschen mit Zahl und Warnzeichen.',
              bau=lambda: [
                  pin2('', 'Krypto Betrug: <em>3 Maschen</em>, 3 Zahlen', vz_stamp('Betrug', 'Alle drei hab ich selbst bezahlt'), [], 'Speichern, bevor du Geld überweist', size='sm'),
                  pin2('', 'Masche 1: die gefälschte App', vz_num('70.000 $', 'weg, weil die App echt aussah'), ['App aus einer Anzeige', 'Anbieter ohne eigene App'], 'Speichern, bevor du die nächste App lädst', marks='warn', size='sm'),
                  pin2('', 'Masche 2: Gebühr vor Auszahlung', vz_stamp('Vorkasse', 'Ich hab gezahlt, die Auszahlung kam nie'), ['Gebühr wird vorab verlangt', 'Jedes Mal ein neuer Grund'], 'Speichern, bevor du zahlst', marks='warn', size='sm'),
                  pin2('', 'Masche 3: feste Rendite', vz_num('5.000 $', 'bis zu so viel ging in ein Cloud-Mining'), ['Rendite steht fest', 'Auszahlung bleibt aus'], 'Speichern für das nächste Angebot', marks='warn', size='sm')]),
    # Eingeplante Pins ab 14.12.2026 (Schluessel = Nummer in themen-pinterest.md)
    '131': dict(nr=131, datum='18.12.2026', pinnwand='Krypto-Betrug erkennen', uhrzeit='10:46', format='Entscheidungsbaum', farbe='hell',
                titel='Cloud-Mining Betrug erkennen: 3 Fragen vor der Einzahlung (4.000 bis 5.000 $ verloren)',
                beschreibung='Cloud-Mining Betrug erkennst du mit drei Fragen, bevor der erste Euro fließt. Mein Cloud-Mining versprach feste Renditen. 4.000 bis 5.000 $ hab ich eingezahlt. Heute stelle ich vor jedem Angebot dieselben drei Fragen. Ein Ja reicht, und mein Geld bleibt liegen. Die EU-Finanzaufsichten nennen garantierte hohe Renditen ein Warnsignal (Quelle: EBA, EIOPA, ESMA, Factsheet zu Krypto-Betrug). Keine Anbieter-Empfehlung. Kostenloses Training über den Link.',
                alt='Cloud-Mining Betrug: Entscheidungsbaum mit drei Fragen vor der Einzahlung, jedes Ja heißt Betrug.',
                bau=lambda: pin2('light', 'Cloud-Mining Betrug: <em>3 Fragen</em> vor der Einzahlung',
                                 vz_flow(['Rendite steht vorher fest?', 'Prämie, wenn du Freunde holst?', 'Erst zahlen, dann auszahlen?'],
                                         'Alles NEIN? Trotzdem nur kleine Beträge.'),
                                 [], 'Speichern, bevor du in ein Mining einzahlst', size='sm')),
    '132': dict(nr=132, datum='18.12.2026', pinnwand='Bitcoin sicher aufbewahren', uhrzeit='20:23', format='Echt gegen Fake', farbe='schwarz',
                titel='Krypto Wallet App echt oder Fake? 2 Prüfungen vor dem Download (70.000 $ an eine Fälschung)',
                beschreibung='Eine Krypto Wallet App prüfst du vor dem Download, danach ist es zu spät. Meine hieß wie eine bekannte Wallet und sah aus wie das Original. Den Anbieter gab es als Handy-App nie. 70.000 $ waren weg. Heute lade ich eine App nur, wenn der Anbieter auf seiner eigenen Seite genau auf sie verweist. Der Vergleich im Bild ist nachgestellt. Keine Anbieter-Empfehlung. Kostenloses Training über den Link.',
                alt='Krypto Wallet App: nachgestellter Vergleich, echte App mit Haken, gefälschte App mit Kreuzen.',
                bau=lambda: pin2('', 'Krypto Wallet App: <em>echt</em> oder gefälscht?',
                                 vz_vs2('Echte App', ['Anbieter verlinkt sie selbst', 'Anbieter hat eine Handy-App'], 'Fake',
                                        ['Nur über die Suche gefunden', 'Anbieter hat gar keine App'], 'Fake', 'Nachgestellt, ohne echte Marken'),
                                 [], 'Speichern, bevor du die nächste App lädst', size='sm')),
    '133': dict(nr=133, datum='19.12.2026', pinnwand='Krypto für Anfänger', uhrzeit='11:52', format='Karussell (4 Folien)', farbe='hell',
                titel='Bitcoin oder Altcoins? 3,7 Mio. Coins seit 2021 vom Markt (CoinGecko), 3 Regeln vor dem Kauf',
                beschreibung='Bitcoin oder Altcoins ist oft die erste Frage, wenn Bitcoin zu teuer wirkt. Seit 2021 haben rund 3,7 Millionen Coins den Handel eingestellt, mehr als die Hälfte aller gelisteten (Quelle: CoinGecko, April 2025). Meinen Memecoin hab ich gekauft, weil ein Chat ihn gefeiert hat. Weg. Ein Bitcoin teilt sich in 100 Millionen Teile. Keine Coin-Empfehlung, keine Kursprognose. Kostenloses Training über den Link.',
                alt=['Bitcoin oder Altcoins: große Zahl 3,7 Millionen Coins seit 2021 vom Markt, Quelle CoinGecko.',
                     'Bitcoin oder Altcoins, Regel 1: zwei Sätze oder kein Kauf, zwei Warnzeichen.',
                     'Bitcoin oder Altcoins, Regel 2: wer die meisten Coins hält, zwei Warnzeichen.',
                     'Bitcoin oder Altcoins, Regel 3: billig ist kein Kaufgrund, zwei Warnzeichen.'],
                bau=lambda: [
                    pin2('light', 'Bitcoin oder Altcoins? <em>3 Regeln</em> vor dem Kauf', vz_num('3,7 Mio.', 'Coins seit 2021 vom Markt (CoinGecko)'), [], 'Speichern, bevor du einen günstigen Coin kaufst', size='sm'),
                    pin2('light', 'Regel 1: Zwei Sätze oder kein Kauf', vz_card('2 Sätze', 'was er kann, wer ihn baute'), ['Du kannst ihn kaum erklären', 'Ein Chat feiert ihn'], 'Speichern für deinen nächsten Coin', marks='warn', size='sm'),
                    pin2('light', 'Regel 2: Wer hält die meisten Coins?', vz_stamp('Anonym', 'Mein Coin-Projekt schwieg zum Team'), ['Macher halten den Großteil', 'Team bleibt unsichtbar'], 'Speichern, bevor du kaufst', marks='warn', size='sm'),
                    pin2('light', 'Regel 3: Billig ist kein Kaufgrund', vz_num('100 Mio.', 'Teile hat ein einziger Bitcoin'), ['„Kostet nur Cent“', '„Das nächste 100x“'], 'Speichern für den nächsten Kauf', marks='warn', size='sm')]),
    '134': dict(nr=134, datum='19.12.2026', pinnwand='Krypto-Betrug erkennen', uhrzeit='20:14', format='Beispielsatz', farbe='akzent',
                titel='Krypto Betrug erkennen: „Admin“ schreibt dir privat? 3 Warnsignale (4.000 bis 5.000 € weg)',
                beschreibung='Krypto Betrug erkennen in Telegram-Gruppen fängt bei einer privaten Nachricht an. Ich war Admin in der Gruppe eines Coin-Projekts. Ein Fake-Account mit meinem Namen schrieb Mitglieder an. Danach waren Wallets leer, geschätzt 4.000 bis 5.000 €. Auf meine Fragen nach dem Entwicklerteam kam keine Antwort. Bei mir gilt seitdem: Wer als Admin zuerst privat schreibt, ist keiner. Der Satz im Bild ist nachgestellt. Kostenloses Training über den Link.',
                alt='Krypto Betrug erkennen: nachgestellter Satz eines falschen Admins in einer Sprechblase, darunter 3 Warnsignale.',
                bau=lambda: pin2('acc', 'Falscher Admin im Chat: <em>3 Warnsignale</em>',
                                 vz_bubble('Hi, ich bin Admin hier. Schreib mir privat, ich helfe dir.', 'Nachgestellt'),
                                 ['Admin schreibt zuerst', 'Name fast wie das Original', 'Schickt einen Wallet-Link'],
                                 'Speichern für die nächste Krypto-Gruppe', marks='warn')),
    # Eingeplant am 16.12.2026
    '135': dict(nr=135, datum='20.12.2026', pinnwand='Krypto für Anfänger', uhrzeit='11:38', format='Balken', farbe='schwarz',
      titel='Krypto für Anfänger: 3 Fehlgriffe, fast 80.000 $ weg, 3 Fragen, die jeden davon gestoppt hätten',
      beschreibung='Krypto für Anfänger: Drei Fehlgriffe haben mich fast 80.000 $ gekostet. 70.000 $ gingen an eine gefälschte Wallet-App, die echt aussah. 5.000 $ steckten in einem Influencer-Coin. 4.000 bis 5.000 $ zahlte ich in ein Cloud-Mining mit festen Renditen. Jede der drei Fragen im Bild hätte einen davon gestoppt. Wie daraus mein System wurde, zeigt das kostenlose Training über den Link.',
      alt='Krypto für Anfänger: drei Balken mit Verlusten in Dollar, darunter drei Fragen vor jedem Kauf.',
      bau=lambda: pin2('', 'Krypto für Anfänger: <em>3 Fehlgriffe</em>, 3 Fragen',
         vz_bars([('Gefälschte Wallet-App', '70.000 $', 1), ('Influencer-Coin', '5.000 $', .07), ('Cloud-Mining', '4.000–5.000 $', .07)]),
         ['Wer hat die App gebaut?', 'Kann ich den Coin erklären?', 'Woher kommt die Rendite?'],
         'Speichern vor dem ersten Coin-Kauf', size='sm', marks='num')),
    '136': dict(nr=136, datum='20.12.2026', pinnwand='Krypto für Anfänger', uhrzeit='20:31', format='Kurve', farbe='hell',
      titel='Bitcoin für Anfänger: Kurs halbiert in 4 Monaten? 3 Regeln, bevor du in Panik verkaufst',
      beschreibung='Bitcoin für Anfänger heißt auch: Der Kurs kann sich halbieren. Anfang Februar 2026 war ein Bitcoin nur halb so viel wert wie vier Monate davor (Quelle: RNZ, 06.02.2026). Ende 2024 hab ich alle meine Bitcoin in Panik verkauft. Eine Regel für rote Tage hatte ich keine. Heute steht sie fest, bevor ich kaufe. Keine Kursprognose. Kostenloses Training über den Link.',
      alt='Bitcoin für Anfänger: Kurve mit Kreuz am Tag des Panikverkaufs, darunter drei Regeln für rote Tage.',
      bau=lambda: pin2('light', 'Kurs <em>halbiert</em>? 3 Regeln vor dem Verkauf',
         vz_curve('Ende 2024 hab ich in Panik verkauft', marks='x'),
         ['Regel steht vor dem Kauf', 'Nur Geld, das liegen darf', 'Rote Tage ändern keinen Plan'],
         'Speichern für den nächsten roten Tag', size='sm')),
    '137': dict(nr=137, datum='21.12.2026', pinnwand='Geld anlegen und Inflation', uhrzeit='10:52', format='Zahl', farbe='schwarz',
      titel='Geldentwertung: 475 % Inflation in Venezuela in einem Jahr, 3 Regeln, bevor du Erspartes anlegst',
      beschreibung='Geldentwertung erlebe ich in Venezuela jeden Tag. 2025 lag die Inflation hier bei 475 %, laut Zentralbank (Quelle: ORF, März 2026). Darum stehen Preise in Dollar, und ich bezahle digital mit Krypto über das Internet. Wer Angst um sein Erspartes hat, landet schnell bei festen Renditen. So hab ich 4.000 bis 5.000 $ in ein Cloud-Mining gesteckt. Keine Anlageempfehlung. Kostenloses Training über den Link.',
      alt='Geldentwertung: große Zahl 475 Prozent Inflation in Venezuela, darunter drei Regeln für Erspartes.',
      bau=lambda: pin2('', 'Geldentwertung: <em>475 %</em> Inflation in einem Jahr',
         vz_num('475 %', 'Inflation in Venezuela, laut Zentralbank'),
         ['Erst verstehen, dann anlegen', 'Nur Geld, das Jahre liegt', 'Feste Rendite heißt Vorsicht'],
         'Speichern, bevor du Erspartes anlegst', size='sm')),
    '138': dict(nr=138, datum='21.12.2026', pinnwand='Krypto-Betrug erkennen', uhrzeit='20:44', format='Stempel', farbe='hell',
      titel='Krypto Betrug erkennen: Gebühr vor der Auszahlung? 3 Warnsignale (ich hab gezahlt, es kam nichts)',
      beschreibung='Krypto Betrug erkennen beginnt bei einer Gebühr, die vor dem Geld kommt. Ein Kontakt auf Instagram verlangte vor der Auszahlung eine „Netzwerkgebühr“. Ich hab gezahlt. Die Auszahlung kam nie. Heute gilt bei mir: Wer Geld sehen will, bevor ich meins bekomme, bekommt keins. Kostenloses Training über den Link.',
      alt='Krypto Betrug erkennen: Stempel Vorkasse für eine Gebühr vor der Auszahlung, darunter drei Warnsignale.',
      bau=lambda: pin2('light', 'Gebühr vor der Auszahlung? <em>3 Warnsignale</em>',
         vz_stamp('Vorkasse', 'Gezahlt. Die Auszahlung kam nie.'),
         ['Erst zahlen, dann Geld', 'Fremder schreibt zuerst', 'Gebühr hat einen Zeitdruck'],
         'Speichern, bevor du Gebühren zahlst', marks='warn')),
}


def render(key):
    p = PINS[key]
    for k in ('titel', 'beschreibung', 'alt'):
        check_text('Pin %s %s' % (key, k), p[k])
    assert len(p['titel']) <= 100 and 200 <= len(p['beschreibung']) <= 500 and len(p['alt']) <= 125, key
    build_pin('p-beispiel-%s' % key, p['bau']())


if __name__ == '__main__':
    for key in (sys.argv[1:] or sorted(PINS)):
        render(key)
