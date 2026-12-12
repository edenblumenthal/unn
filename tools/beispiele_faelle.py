# -*- coding: utf-8 -*-
"""Instagram-Beispiele mit freigegebenen Faellen (Name geaendert).

Neu geschrieben am 12.12.2026. Enthalten: Beitrag 10 (Peter), 14 und 15 nach Abschnitt 3a
(Hook -> Proof -> Punkte mit Sog -> Merkzettel -> CTA). Nur die freigegebenen Fakten.
Rendern: python3 tools/beispiele_faelle.py [Nummer]
"""
import sys
from gen import s_hook, s_point, s_proof, s_memo, s_mail, s_chat, s_cta, build, sheet, check_text

POSTS = {
    10: dict(format='Statement-Karussell', thema='Peter: 83.000 € auf dem Bildschirm',
             slides=lambda: [
                 s_hook('<em>83.000 €</em> auf dem Bildschirm. 5 € ausgezahlt. So lief der Betrug.', label='Echter Fall · Name geändert', cue='Womit es anfing'),
                 s_proof(big='250 €', big_sub='So viel kostete es, sein Handelskonto zu „aktivieren“.', cue='Was dann passierte'),
                 s_point(1, 'Anrufe, mehrmals täglich', '„Laura“, angeblich zehn Jahre Erfahrung, handelte für Peter.', cue='Hier wird es gefährlich'),
                 s_point(2, 'Videoanruf mit geteiltem Bildschirm', 'Vor jeder Überweisung. Sie sah alles mit.', cue='Dein Merkzettel'),
                 s_memo(['Kein Konto wird für Geld „aktiviert“', 'Niemand handelt für dich am Telefon', 'Bildschirm teilen heißt Kontrolle abgeben']),
                 s_cta('Schick das jemandem, der gerade mit Krypto anfängt.')],
             caption='Sein Handelskonto zeigte 83.000 €. Ausgezahlt wurden 5 €.\n\nPeter (Name geändert) kam über eine Werbung auf Instagram. Schaden laut seiner Anzeige: rund 62.000 €.\n\nSchick das jemandem, der gerade mit Krypto anfängt.'),
    14: dict(format='Aufzählung', thema='Thomas: vier Retter im Postfach',
             slides=lambda: [
                 s_hook('<em>40.000 $</em> verloren. Dann meldeten sich 4 „Retter“. Diese Sätze verraten sie.', label='Echter Fall · Name geändert', cue='Die erste Mail'),
                 s_mail('„BaFin Team“', '', 'Schreibt, die BaFin sei ein „legitimes und seriöses Unternehmen“, und verlinkt die echte BaFin-Seite.', tag='Retter 1', label='Sinngemäß wiedergegeben', note='Eine Behörde nennt sich nie Unternehmen.', cue='Der Satz, an dem du es erkennst'),
                 s_mail('„Blockchain Support“', '', 'Meldet 2,08 BTC als ausgesetzt und verlangt Ausweis und Stromrechnung.', tag='Retter 2', label='Sinngemäß wiedergegeben', note='Wer Geld zurückbringt, braucht keine Stromrechnung.', cue='Dein Test in 5 Sekunden'),
                 s_point(3, 'Der 5-Sekunden-Test', 'Hab ich dort je ein Konto eröffnet? Wenn nein: löschen.', cue='Dein Merkzettel'),
                 s_memo(['Verlorenes Geld holt keine Mail zurück', 'Behörden schreiben nie zuerst', 'Erst prüfen, dann antworten'], cta='Speichere dir das, bevor die nächste Mail kommt.'),
                 s_cta('Speichere dir das, bevor die nächste Mail kommt.')],
             caption='Erst der Verlust. Dann die Retter.\n\nThomas (Name geändert) verlor rund 40.000 $ beim Online-Trading. Seitdem kommen Mails von einer Londoner Kanzlei, einem „BaFin Team“, einem „Blockchain Support“.\n\nSpeichere dir das, bevor die nächste Mail kommt.'),
    15: dict(format='Nischenmythos entlarven', thema='Lena: der falsche Community Support',
             slides=lambda: [
                 s_hook('Sie bat um Hilfe. <em>1.000 €</em> später war die Wallet leer.', label='Echter Fall · Name geändert', cue='Was der „Support“ schrieb'),
                 s_chat([('er', 'Schicken Sie mir einen Screenshot … damit ich sehen kann.'),
                         ('er', 'Sie werden sicherlich Ihr gesamtes Geld zurückbekommen.')],
                        tag='Falscher Support', note='Echter Support schreibt dich nie zuerst an.', caption='Wörtliche Sätze des falschen Supports', cue='Der Satz, an dem du es erkennst'),
                 s_point(1, '„Zu Ihrem eigenen Vorteil“', 'Druck plus Versprechen: Die Kombination ist das Warnsignal.', cue='Dein Merkzettel'),
                 s_memo(['Hilfe in Gruppen nur öffentlich', 'Private Nachricht vom „Support“: blockieren', 'Keine fremde App, kein Screenshot']),
                 s_cta('Schick das jemandem, der in Krypto-Gruppen unterwegs ist.')],
             caption='Sie hat nur eine Frage gestellt.\n\nLena (Name geändert) bat in einer Krypto-Gruppe um Hilfe. Ein falscher „Community Support“ meldete sich. In wenigen Wochen waren rund 1.000 € aus zwei Wallets weg.\n\nSchick das jemandem, der in Krypto-Gruppen unterwegs ist.'),
}


def render(n):
    p = POSTS[n]
    for k in ('thema', 'caption'):
        check_text('Beitrag %d %s' % (n, k), p[k])
    build('beitrag-%d' % n, p['slides']())
    sheet('beitrag-%d' % n)


if __name__ == '__main__':
    for n in ([int(a) for a in sys.argv[1:]] or sorted(POSTS)):
        render(n)
