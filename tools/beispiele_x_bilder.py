# -*- coding: utf-8 -*-
"""Bildbeispiele fuer X, Threads und Facebook (1600x900). Neu geschrieben am 12.12.2026.
Rendern: python3 tools/beispiele_x_bilder.py  ->  <OUT>/x-beispiel-*/...-01.png
"""
from x_gen import x_card, x_vs, x_chat, x_meme, x_list, build_x

BILDER = {
    'x-beispiel-vs': lambda: x_vs('Mythos', ['Für Bitcoin ist es zu spät.'], 'Realität',
                                  ['Zu spät war ich nie. Zu hastig schon: Ende 2024 alles in Panik verkauft.'], title='Zu spät für Bitcoin?'),
    'x-beispiel-chat': lambda: x_chat([('er', 'Der Bot verlangt eine Gebühr.'), ('ich', 'Schon wieder?'),
                                       ('er', 'Dann trade ich eben nie wieder für dich.')], note='Nachgestellt'),
    'x-beispiel-meme': lambda: x_meme('Er schreibt', 'Nur eine kleine Netzwerkgebühr.', 'Er meint', 'Zahl, solange du zahlst.'),
    'x-beispiel-liste': lambda: x_list('3 Warnzeichen für eine Köder-Wallet',
                                       ['Seed-Phrase steht öffentlich im Kommentar', 'Guthaben fünfstellig, nur die Gebühr fehlt',
                                        'Dein TRX ist nach Minuten weg'], mark='warn'),
    'x-beispiel-karte': lambda: x_card('83.000 € auf dem Konto. Ausgezahlt wurden <em>5 €</em>.', 'Echter Fall, Name geändert.'),
}

if __name__ == '__main__':
    for name, fn in BILDER.items():
        build_x(name, fn())
