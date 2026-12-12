# -*- coding: utf-8 -*-
"""Threads-Beispiele nach dem Bauplan HOOK -> Beleg -> Erkenntnis -> Takeaway -> Frage.

MUSTER: Vorlagen (hoechstens 500 Zeichen, erste Zeile hoechstens zwoelf Woerter,
Takeaway ohne Ich als vorletzter Absatz, letzte Zeile genau eine Frage).
RESERVE: ungenutzte Varianten (Felder thema, feld, var, frei_ab, verwendet, text).
Neu geschrieben am 12.12.2026; die frueheren Beitraege 15 bis 22 gingen verloren.
Pruefen: python3 tools/beispiele_threads_v4.py
"""
from gen import check_text

MUSTER = [
    dict(format='Statement', feld='Betrug', var='These',
         text='Erfunden wäre billiger gewesen. Selbst schuld stimmt.\n\n70.000 $ gingen an eine gefälschte Wallet-App. Geladen hab ich sie selbst, weil sie echt aussah.\n\nWer seinen Anteil sieht, kann ihn ändern.\n\nBist du bei „selbst schuld“ auf meiner Seite?'),
    dict(format='Geschichte', feld='Betrug', var='Fall',
         text='Drei Begründungen, eine Gebühr, null Auszahlung.\n\nErst „Netzwerkschwankungen“. Dann „Internetstörung“. Dann „der Bot verlangt eine Gebühr“. Ich hab jedes Mal gezahlt.\n\nAls ich ihn Betrüger nannte, schrieb er: „Dann trade ich eben nie wieder für dich.“\n\nEine Gebühr, die zweimal fällig wird, ist keine Gebühr.\n\nBei welcher Begründung wärst du ausgestiegen?'),
    dict(format='Frage an die Zielgruppe', feld='Sicherheit', var='Frage',
         text='Hand aufs Herz.\n\nEin Fremder am Telefon will deine 12 Wörter zum „Synchronisieren“. Ich hab ihm zwölf ausgedachte gegeben. Er rastete aus.\n\nWer deine 12 Wörter will, will dein Geld.\n\nHat dich schon mal jemand nach deinen 12 Wörtern gefragt?'),
    dict(format='Aufzählung', feld='Betrug', var='Fall',
         text='Fremde Wallet, fünfstellig voll. Meine 10 $ Gebühr: nach Minuten weg.\n\n1. Die Seed-Phrase stand öffentlich im Kommentar.\n2. Zum Abheben fehlte nur etwas TRX.\n3. Ein Bot räumte jede Einzahlung ab.\n\nGeschenktes Guthaben ist der Köder, die Gebühr die Beute.\n\nHättest du die 10 $ riskiert?'),
    dict(format='Thread', feld='Betrug', var='Fall',
         text='83.000 € standen auf dem Konto. Ausgezahlt wurden 5 €.',
         antworten=[
             'Peter (Name geändert) kam über eine Werbung auf Instagram. Für gut 250 € wurde sein Handelskonto „aktiviert“.',
             '„Laura“, angeblich zehn Jahre Erfahrung, telefonierte mehrmals täglich mit ihm und handelte für ihn.',
             'Vor jeder Überweisung gab es einen Videoanruf mit geteiltem Bildschirm. Schaden laut Anzeige: rund 62.000 €.',
             'An welchen drei Fehlgriffen Anfänger ihr Geld verlieren, zeige ich im kostenlosen Training: https://chrisalcatrez.de',
             'An welcher Stelle hättest du aufgelegt?']),
]

RESERVE = []

if __name__ == '__main__':
    for m in MUSTER:
        for i, t in enumerate([m['text']] + m.get('antworten', [])):
            check_text('%s/%d' % (m['format'], i), t)
            print('   Zeichen:', len(t), 'OK' if len(t) <= 500 else 'ZU LANG')
