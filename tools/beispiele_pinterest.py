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
