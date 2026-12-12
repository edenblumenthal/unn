# -*- coding: utf-8 -*-
"""Instagram-Beispiele, Beitraege 3 bis 9: je ein Format aus der Rotation.

Neu geschrieben am 12.12.2026 (die frueheren Texte gingen mit dem alten Repository verloren).
Nur Chris' belegte Fakten. Rendern: python3 tools/beispiele.py [Nummer]
"""
import sys
from gen import (s_hook, s_point, s_proof, s_memo, s_list, s_vs, s_bingo, s_question,
                 s_cta, build, sheet, check_text)

HASHTAGS = ('#krypto #kryptowährung #kryptowährungen #bitcoindeutschland #bitcoinkaufen '
            '#bitcoinfüranfänger #kryptofüranfänger #kryptobetrug #anlagebetrug #onlinebetrug '
            '#betrugsmasche #kryptosicherheit #kryptowallet #finanzbildung #geldanlage #vermögensaufbau')

POSTS = {
    3: dict(format='Statement-Karussell', thema='Selbst schuld stimmt',
            slides=lambda: [
                s_hook('Jeden Betrüger, der mich erwischt hat, hab ich <em>selbst reingelassen</em>.', cue='Wie das fünfmal passieren konnte'),
                s_proof(big='70.000 $', big_sub='weg durch eine gefälschte Wallet-App. Ich hab sie selbst geladen.', cue='Der Grund dahinter'),
                s_point(1, 'Ich wollte glauben', 'Die App sah echt aus. Den Anbieter gab es als Handy-App nie. Geprüft hab ich das erst danach.', cue='Was ich daraus mitgenommen hab'),
                s_point(2, 'Schuld ist kein Urteil', 'Wer seinen Anteil sieht, kann ihn ändern. Wer nur den Betrüger sieht, wartet auf den nächsten.', cue='Dein Merkzettel'),
                s_memo(['App nur vom Anbieter selbst', 'Keine Gebühr vor Auszahlung', 'Verstehen vor Kaufen']),
                s_cta('Schreib Ja oder Nein in die Kommentare.', 'Siehst du das auch so?')],
            caption='Selbst schuld. Den Satz hab ich lange gehasst.\n\nHeute ist er mein Schutz. 70.000 $ gingen an eine gefälschte Wallet-App. Geladen hab ich sie selbst, weil sie echt aussah.\n\n- Der Betrüger hat die Tür gebaut.\n- Durchgegangen bin ich.\n\nSiehst du das auch so?\n\nSchreib Ja oder Nein in die Kommentare.'),
    4: dict(format='Gegenüberstellung', thema='Früher ich, heute ich',
            slides=lambda: [s_vs('Früher ich', ['Kaufe, was ein Influencer zeigt', 'Lade die App aus der Anzeige', 'Verkaufe bei jedem Minus'],
                                 'Heute ich', ['Kaufe, was ich erklären kann', 'Lade nur beim Anbieter selbst', 'Halte mich an meinen Plan'],
                                 title='Krypto: früher ich, heute ich', cta='Schick das jemandem, der gerade mit Krypto anfängt.')],
            caption='Zwischen den zwei Spalten liegen fast 80.000 $.\n\nFrüher hab ich gekauft, was laut war. Heute kaufe ich, was ich erklären kann.\n\nSchick das jemandem, der gerade mit Krypto anfängt.'),
    5: dict(format='Nischenmythos entlarven', thema='Für Bitcoin ist es zu spät',
            slides=lambda: [
                s_hook('„Für Bitcoin ist es <em>zu spät</em>.“', sub='Den Satz hab ich selbst geglaubt.', label='Mythos', cue='Was mich wirklich Geld gekostet hat'),
                s_point(1, 'Zu spät war ich nie', 'Zu hastig schon. Ende 2024 hab ich alle Bitcoin in Panik verkauft.', cue='Die Frage, die mehr bringt'),
                s_point(2, 'Die bessere Frage', 'Verstehe ich, was ich kaufe? Halte ich ein Minus aus?', cue='Dein Merkzettel'),
                s_memo(['Hast kostet mehr als ein später Einstieg', 'Ein Plan schlägt den Zeitpunkt', 'Kein Kauf ohne Verstehen']),
                s_cta('Schreib Ja oder Nein in die Kommentare.', 'Hast du den Satz auch schon gehört?')],
            caption='Zu spät für Bitcoin? Mein Geld ging an anderer Stelle verloren.\n\nEnde 2024 hab ich alles in Panik verkauft. Der Zeitpunkt war nie die Ursache. Die Hast war es.\n\nHast du den Satz auch schon gehört?\n\nSchreib Ja oder Nein in die Kommentare.'),
    6: dict(format='Erfolgsgeschichte', thema='Damals und heute',
            slides=lambda: [
                s_hook('Fast <em>80.000 $</em> verloren. Heute jedes Jahr ein fünfstelliger Gewinn.', sub='Meine Zahl, kein Versprechen für dich.', cue='Was dazwischen lag'),
                s_point('Damals', 'Fünf Maschen, fünfmal gezahlt', 'Gefälschte App, Influencer-Coin, Gebühr vor Auszahlung, Cloud-Mining, Köder-Wallet.', cue='Der Wendepunkt'),
                s_point('Heute', 'Ein einfaches System', 'Schritt für Schritt verstanden, was ich kaufe. Langfristig, ohne Hektik.', cue='Dein Merkzettel'),
                s_memo(['Verstehen vor Kaufen', 'Langfristig statt hektisch', 'Schlüssel bei mir'], cta='Speichern für deinen Einstieg'),
                s_cta('Das kostenlose Training findest du im Link in meiner Bio.')],
            caption='Ich bin kein Genie.\n\nWenn ich das nach 70.000 $ Verlust geschafft habe, schaffst du den sicheren Einstieg auch.\n\nDas kostenlose Training findest du im Link in meiner Bio.'),
    7: dict(format='Visueller Post', thema='Krypto-Anfänger-Bingo',
            slides=lambda: [s_bingo('Krypto-Anfänger-Bingo: Was ist dir passiert?',
                                    ['Coin vom Influencer', 'Gebühr vor Auszahlung', 'Panikverkauf', 'App aus einer Anzeige', 'Feste Rendite',
                                     'Support schreibt zuerst', 'Memecoin', '12 Wörter am Telefon', 'Drei Meinungen pro Abend'],
                                    cta='Schreib die Zahl in die Kommentare.')],
            caption='Ich hab eine volle Reihe. Mehr als eine.\n\nWie viele Felder treffen auf dich zu?\n\nSchreib die Zahl in die Kommentare.'),
    8: dict(format='Frage an die Zielgruppe', thema='Die zweite Gebühr',
            slides=lambda: [s_question('Hättest du die Gebühr ein zweites Mal gezahlt?', cta='Schreib Ja oder Nein in die Kommentare.')],
            caption='Ich hab gezahlt. Die Auszahlung kam nie.\n\nEin Betrüger auf Instagram wollte vor der Auszahlung eine „Netzwerkgebühr“. Danach kam die nächste Begründung.\n\nSchreib Ja oder Nein in die Kommentare.'),
    9: dict(format='Aufzählung', thema='4 Sätze, die ich nie wieder glaube',
            slides=lambda: [s_list('4 Sätze, die ich nie wieder glaube',
                                   ['„Nur eine kleine Netzwerkgebühr.“', '„Feste Rendite, jeden Monat.“', '„Wir synchronisieren deine Wallet.“', '„Der Coin geht sicher hoch.“'],
                                   cta='Speichere dir das für deinen ersten Kauf.')],
            caption='Jeden dieser Sätze hab ich einmal geglaubt. Jeder hat Geld gekostet.\n\nSpeichere dir das für deinen ersten Kauf.'),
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
