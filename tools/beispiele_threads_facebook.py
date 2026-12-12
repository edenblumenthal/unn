# -*- coding: utf-8 -*-
"""Facebook-Beispiele (600 bis 1.200 Zeichen, viele Absaetze). Neu geschrieben am 12.12.2026.
THREADS_ALT ist das alte Muster und dient nur dem Abgleich; Vorlage fuer Threads ist
tools/beispiele_threads_v4.py. Pruefen: python3 tools/beispiele_threads_facebook.py
"""
from gen import check_text

FACEBOOK = [
    dict(format='Geschichte', link=True, text=(
        'Du liest von Krypto und denkst: Das ist bestimmt alles Abzocke.\n\n'
        'Ich weiß, wie sich das anfühlt.\n\n'
        'Mir ging es genauso. Nur zu spät. Erst hab ich 70.000 $ an eine gefälschte Wallet-App verloren. Ich hab sie geladen, weil sie echt aussah. Den Anbieter gab es als Handy-App nie.\n\n'
        'Danach kam die Wut. Auf die Betrüger. Auf mich.\n\n'
        'Irgendwann hab ich angefangen, Schritt für Schritt zu verstehen, was ich da eigentlich kaufe. Ohne Hektik. Ohne die Stimmen von außen.\n\n'
        'Herausgefunden hab ich dabei eine einfache Sache: Mein Geld ging nie durch Bitcoin verloren. Es ging durch Dinge verloren, die ich ungeprüft geglaubt hab.\n\n'
        'Heute lebe ich in Venezuela, wo Krypto Alltag ist, und hab ein einfaches System mit vier Schritten.\n\n'
        'Welche drei Fehlgriffe Anfänger am meisten Geld kosten, zeige ich im kostenlosen Training.\n\n'
        'Link im ersten Kommentar.')),
    dict(format='Frage an die Zielgruppe', link=False, text=(
        'Eine Frage an alle, die schon einmal Geld online angelegt haben.\n\n'
        'Hättet ihr eine Gebühr gezahlt, bevor die Auszahlung kommt?\n\n'
        'Ich fange an: Ja. Ich hab sie gezahlt. Ein Betrüger auf Instagram nannte sie „Netzwerkgebühr“. Danach kam die nächste Begründung, und die Auszahlung kam nie.\n\n'
        'Heute weiß ich: Echte Gebühren werden vom Betrag abgezogen. Niemand lässt sie sich vorab überweisen.\n\n'
        'Damals klang es logisch. Der Betrag war klein, das Guthaben auf dem Bildschirm groß.\n\n'
        'Genau so funktioniert die Masche: Die Gebühr wirkt winzig neben der Summe, die angeblich wartet. Also zahlst du. Und beim nächsten Mal wieder.\n\n'
        'Mich interessiert, wo bei euch die Grenze liegt. Bei 20 €? Bei 200 €? Oder schon beim ersten Wort „Gebühr“?\n\n'
        'Wie wäre es bei euch gelaufen?')),
    dict(format='Aufzählung', link=True, text=(
        'Vier Sätze, die mich viel Geld gekostet haben.\n\n'
        '1. „Die App sieht doch echt aus.“ Mein eigener Satz. Danach waren 70.000 $ weg.\n\n'
        '2. „Feste Rendite, jeden Monat.“ 4.000 bis 5.000 $ gingen in ein Cloud-Mining.\n\n'
        '3. „Der Coin wird von einem Bekannten empfohlen.“ 5.000 $ in einen Influencer-Coin. Die Macher verkauften alles auf einmal.\n\n'
        '4. „Ich verkaufe lieber, bevor es schlimmer wird.“ Ende 2024 hab ich alle Bitcoin in Panik verkauft.\n\n'
        'Keiner dieser Sätze klang gefährlich. Jeder klang vernünftig.\n\n'
        'Das ist die Gemeinsamkeit: Ich hab jedes Mal geglaubt statt geprüft. Die Betrüger mussten kaum etwas tun. Den Rest hab ich selbst erledigt.\n\n'
        'Seitdem gilt bei mir eine einfache Reihenfolge. Erst verstehen, dann kaufen. Und alles, was eilig klingt, darf warten.\n\n'
        'Was ich heute anders mache, zeige ich im kostenlosen Training.\n\n'
        'Link im ersten Kommentar.')),
]
KOMMENTAR = 'Das kostenlose Training: https://chrisalcatrez.de'

THREADS_ALT = [
    'Ich hab eine Wallet-App geladen, weil sie echt aussah. Danach waren 70.000 $ weg.',
]

if __name__ == '__main__':
    for f in FACEBOOK:
        check_text(f['format'], f['text'])
        print('   Zeichen:', len(f['text']), 'OK' if 600 <= len(f['text']) <= 1200 else 'LAENGE PRUEFEN')
