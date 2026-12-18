# -*- coding: utf-8 -*-
"""Instagram-Beispiele 17 bis 19 nach Abschnitt 3a (Hook -> Retain -> Reward).

Folienfolge: Hook -> Proof -> Punkte mit Sog -> Merkzettel -> CTA.
Neue Texte als weiteren POSTS-Eintrag anhaengen. Neu geschrieben am 12.12.2026.
Rendern: python3 tools/beispiele_v2.py [Nummer]
"""
import sys
from gen import s_hook, s_point, s_proof, s_memo, s_cta, build, sheet, check_text

POSTS = {
    17: dict(format='Schritt-für-Schritt-Anleitung', thema='So funktioniert mein System',
             slides=lambda: [
                 s_hook('Fast <em>80.000 $</em> Lehrgeld. Daraus wurden 4 Schritte.', cue='Warum es vier wurden'),
                 s_proof(big='5', big_sub='Maschen haben mich erwischt, bevor ich ein System hatte.', cue='Schritt 1'),
                 s_point(1, 'Verstehen', 'Ich kaufe nur, was ich in zwei Sätzen erklären kann.', cue='Schritt 2 schützt dein Geld'),
                 s_point(2, 'Sichern', 'Die Schlüssel liegen bei mir.', cue='Schritt 3 nimmt die Hektik raus'),
                 s_point(3, 'Regelmäßig statt hektisch', 'Ein fester Rhythmus. Der Kurs von heute spielt keine Rolle.', cue='Der letzte Schritt'),
                 s_point(4, 'Liegen lassen', 'Jahre statt Wochen.', cue='Dein Merkzettel'),
                 s_memo(['Verstehen', 'Sichern', 'Regelmäßig', 'Liegen lassen'], cta='Speichern für deinen ersten Kauf'),
                 s_cta('Das kostenlose Training findest du im Link in meiner Bio.')],
             caption='Vier Schritte. Mehr ist es heute bei mir kaum.\n\nWie jeder Schritt im Detail aussieht, zeige ich im Training.\n\nDas kostenlose Training findest du im Link in meiner Bio.'),
    18: dict(format='FAQ beantworten', thema='Wie viel Geld brauche ich?',
             slides=lambda: [
                 s_hook('„Wie viel Geld brauche ich für Krypto?“ <em>Weniger als ich verloren hab.</em>', label='Frage aus der Community', cue='Meine teuerste Antwort'),
                 s_proof(big='5.000 $', big_sub='hab ich in einen Influencer-Coin gesteckt. Verstanden hatte ich ihn nie.', cue='Was die Zahl zeigt'),
                 s_point(1, 'Der Betrag war nie die Hürde', 'Mit viel Geld und ohne Wissen verlierst du nur schneller.', cue='Womit ich heute anfangen würde'),
                 s_point(2, 'Klein und regelmäßig', 'Ein Betrag, dessen Verlust dich ruhig schlafen lässt.', cue='Dein Merkzettel'),
                 s_memo(['Wissen vor Betrag', 'Klein anfangen', 'Regelmäßig statt alles auf einmal'], cta='Speichern für deinen Einstieg'),
                 s_cta('Das kostenlose Training findest du im Link in meiner Bio.')],
             caption='Die Frage kommt jede Woche.\n\nMeine Antwort: Der Betrag entscheidet wenig. Ich hab große Summen eingesetzt und sie verloren.\n\nDas kostenlose Training findest du im Link in meiner Bio.'),
    19: dict(format='Aufzählung', thema='Diese 4 Sätze erkennst du sofort als Warnsignal',
             slides=lambda: [
                 s_hook('Diese <em>4 Sätze</em> haben mich viel Geld gekostet.', cue='Satz 1 kam per Instagram'),
                 s_proof(quote='Der Bot verlangt eine Gebühr.', quote_from='Nachgestellt, so lief es', cue='Satz 2 klang seriös'),
                 s_point(2, '„Feste Rendite, jeden Monat.“', '4.000 bis 5.000 $ gingen in ein Cloud-Mining.', cue='Satz 3 kam am Telefon'),
                 s_point(3, '„Wir synchronisieren deine Wallet.“', 'Er wollte meine 12 Wörter. Bekommen hat er zwölf ausgedachte.', cue='Der 4. Satz kostet am meisten'),
                 s_point(4, '„Die App sieht doch echt aus.“', 'Mein eigener Satz. 70.000 $ weg. Den Anbieter gab es als Handy-App nie.', cue='Dein Merkzettel'),
                 s_memo(['Gebühr vor Auszahlung', 'Feste Rendite', 'Frage nach den 12 Wörtern', 'App aus fremder Quelle'], head='4 Warnsignale'),
                 s_cta('Speichere dir das, bevor die nächste Nachricht kommt.')],
             caption='Vier Sätze. Jeder klang harmlos.\n\nWelchen davon hast du schon gehört? Schreib die Zahl in die Kommentare.\n\nSpeichere dir das, bevor die nächste Nachricht kommt.'),
}


# Beiträge 1 bis 3 nach dem Neustart (Lauf vom 14.12.2026), Texte in beitraege_ig_dez.py
from beitraege_ig_dez import P as _P
POSTS.update({_n: dict(format=_p['format'], thema=_p['thema'], slides=(lambda _p=_p: _p['slides']), caption=_p['caption'])
              for _n, _p in _P.items()})


# Beitrag 7 (Lauf vom 18.12.2026): Frage an die Zielgruppe, Geldentwertung in Deutschland
from gen import s_question as _s_question, esc as _esc


def _frage_mit_quelle(question, cta, source, label=''):
    s = _s_question(question, cta=cta, label=label)
    s['inner'] = s['inner'][:-len('</div>')] + '<div class="src chk">Quelle: %s</div></div>' % _esc(source)
    return s


_HT7 = ('#krypto #kryptowährung #kryptowährungen #bitcoindeutschland #bitcoinkaufen '
        '#bitcoinfüranfänger #kryptofüranfänger #kryptobetrug #anlagebetrug #onlinebetrug '
        '#betrugsmasche #kryptosicherheit #kryptowallet #finanzbildung #geldanlage #vermögensaufbau')

POSTS[7] = dict(
    format='Frage an die Zielgruppe',
    thema='Hand aufs Herz: 18 € Kaufkraft je 100 € weg seit 2020 (Destatis), spürst du es beim Ersparten?',
    slides=lambda: [_frage_mit_quelle(
        'Von jedem 100-€-Schein sind seit 2020 rund 18 € Kaufkraft weg. Spürst du das bei deinem Ersparten?',
        'Schreib Ja oder Nein in die Kommentare.',
        'Destatis, Verbraucherpreisindex 2025 (2020 = 100: 121,9)',
        label='GELDENTWERTUNG')],
    alt=['Frage an die Zielgruppe, Hand aufs Herz: Von jedem 100-Euro-Schein sind seit 2020 rund 18 Euro Kaufkraft weg. '
         'Spürst du das bei deinem Ersparten? Schreib Ja oder Nein in die Kommentare. Quelle: Destatis, Verbraucherpreisindex 2025.'],
    caption=('Auf dem Konto steht dieselbe Zahl. Im Einkaufswagen liegt weniger.\n\n'
             'Hier in Venezuela sehe ich Geldentwertung jeden Tag. Darum ist Krypto hier Alltag. In Deutschland passiert sie leiser:\n\n'
             '– 2020 stand der Verbraucherpreisindex bei 100.\n'
             '– 2025 lag er bei 121,9.\n'
             '– Was 2020 100 € gekostet hat, kostete 2025 rund 122 €.\n'
             '– Dein 100-€-Schein kauft damit rund 18 € weniger als 2020.\n'
             '– Nahrungsmittel lagen 2025 rund 36 % über 2020.\n'
             '(Quelle: Destatis, Pressemitteilung Nr. 019 vom 16.01.2026)\n\n'
             'Viele Krypto-Anfänger fragen mich zuerst nach Bitcoin. Die Frage dahinter ist oft eine andere: '
             'Wie schütze ich mein Erspartes vor genau diesem Schwund?\n\n'
             'Wer aus Angst handelt, landet schneller bei Betrug als bei Bitcoin. Darum frage ich zuerst dich.\n\n'
             'Hand aufs Herz: Spürst du das bei deinem Ersparten? Und wenn Ja, wo am meisten: beim Einkauf, bei der Miete oder beim Tanken?\n\n'
             'Schreib Ja oder Nein in die Kommentare.\n\n' + _HT7))


def render(n):
    p = POSTS[n]
    for k in ('thema', 'caption'):
        check_text('Beitrag %d %s' % (n, k), p[k])
    build('beitrag-%d' % n, p['slides']())
    sheet('beitrag-%d' % n)


if __name__ == '__main__':
    for n in ([int(a) for a in sys.argv[1:]] or sorted(POSTS)):
        render(n)
