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


# Beitrag 8 (Lauf vom 19.12.2026): Schritt-für-Schritt-Anleitung, 4 Schritte vor jeder neuen Wallet-App
from gen import s_hook as _h, s_point as _pt, s_proof as _pr, s_memo as _m, s_cta as _c

_CTA8 = 'Das kostenlose Training findest du im Link in meiner Bio.'
POSTS[8] = dict(
    format='Schritt-für-Schritt-Anleitung',
    thema='4 Schritte vor jeder neuen Wallet-App (70.000 $ an eine gefälschte App, die echt aussah)',
    slides=lambda: [
        _h('Sah echt aus. War gefälscht. <em>70.000 $</em> weg.',
           sub='4 Schritte vor jeder neuen Wallet-App. Die hätte ich damals gebraucht.', cue='Erst die Zahl dahinter'),
        _pr(big='70.000 $', big_sub='hab ich an eine gefälschte Wallet-App verloren. Geladen hab ich sie, weil sie echt aussah.',
            cue='Schritt 1 kommt vor dem Download'),
        _pt(1, 'Gibt es diese App vom Anbieter?',
            'Schau auf der Seite des Anbieters nach, welche Apps er anbietet. Steht deine dort, geht es weiter. Fehlt sie, ist Schluss.',
            cue='Schritt 2: woher dein Link kommt'),
        _pt(2, 'Den Weg zur App wählst du selbst.',
            'Die Adresse des Anbieters tippst du selbst ein. Nie über eine Werbung, einen Link im Chat oder einen Tipp in der Gruppe.',
            cue='Schritt 3 entlarvt die Kopie'),
        _pt(3, 'Wer steht als Herausgeber da?',
            'Im App-Store steht unter dem Namen, wer die App veröffentlicht hat. Name und Logo lassen sich kopieren. Der Herausgeber muss zum Anbieter passen.',
            cue='Schritt 4 entscheidet, wem das Geld gehört'),
        _pt(4, 'Deine 12 Wörter kennt nur du.',
            'Sie entstehen beim Einrichten neu. Wer danach fragt, will dein Geld. Bei mir wollte ein Anrufer sie zum „Synchronisieren“. Er bekam zwölf ausgedachte.',
            cue='Dein Merkzettel'),
        _m(['App steht auf der Seite des Anbieters', 'Adresse selbst eingetippt', 'Herausgeber passt zum Anbieter',
            'Die 12 Wörter kennt nur du'], cta='Speichere dir das vor deinem nächsten Download.'),
        _c(_CTA8)],
    alt=['Schritt-für-Schritt-Anleitung: Sah echt aus. War gefälscht. 70.000 Dollar weg. 4 Schritte vor jeder neuen Wallet-App, die hätte ich damals gebraucht',
         'Beleg: 70.000 Dollar hab ich an eine gefälschte Wallet-App verloren. Geladen hab ich sie, weil sie echt aussah',
         'Schritt 1: Gibt es diese App vom Anbieter? Schau auf der Seite des Anbieters nach, welche Apps er anbietet. Steht deine dort, geht es weiter, fehlt sie, ist Schluss',
         'Schritt 2: Den Weg zur App wählst du selbst. Die Adresse des Anbieters tippst du selbst ein, nie über eine Werbung, einen Link im Chat oder einen Tipp in der Gruppe',
         'Schritt 3: Wer steht als Herausgeber da? Im App-Store steht unter dem Namen, wer die App veröffentlicht hat. Name und Logo lassen sich kopieren, der Herausgeber muss zum Anbieter passen',
         'Schritt 4: Deine 12 Wörter kennt nur du. Sie entstehen beim Einrichten neu, wer danach fragt, will dein Geld. Bei mir wollte ein Anrufer sie zum Synchronisieren, er bekam zwölf ausgedachte',
         'Merkzettel: App steht auf der Seite des Anbieters; Adresse selbst eingetippt; Herausgeber passt zum Anbieter; die 12 Wörter kennt nur du. Speichere dir das vor deinem nächsten Download',
         _CTA8],
    caption=('Eine App auf meinem Handy. Sie sah aus wie das Original. Gekostet hat sie mich 70.000 $.\n\n'
             'Ich weiß, wie es dir geht. Du willst deine erste Wallet einrichten und hast Angst, an die falsche App zu geraten.\n\n'
             'Mir ging es genauso. Nur hab ich damals einfach geladen, was echt aussah. Danach waren 70.000 $ weg.\n\n'
             'Diese 4 Schritte hätte ich damals gebraucht, vor jeder neuen Wallet-App:\n\n'
             '1. Gibt es diese App vom Anbieter?\n'
             '– Schau auf der Seite des Anbieters nach, welche Apps er anbietet.\n'
             '– Steht deine dort, geht es weiter. Fehlt sie, ist Schluss.\n\n'
             '2. Den Weg zur App wählst du selbst.\n'
             '– Die Adresse des Anbieters tippst du selbst ein.\n'
             '– Nie über eine Werbung, einen Link im Chat oder einen Tipp in der Gruppe.\n\n'
             '3. Wer steht als Herausgeber da?\n'
             '– Im App-Store steht unter dem Namen, wer die App veröffentlicht hat.\n'
             '– Name und Logo lassen sich kopieren. Der Herausgeber muss zum Anbieter passen.\n\n'
             '4. Deine 12 Wörter kennt nur du.\n'
             '– Sie entstehen beim Einrichten neu.\n'
             '– Wer danach fragt, will dein Geld. Bei mir wollte ein Anrufer sie zum „Synchronisieren“. Er bekam zwölf ausgedachte.\n\n'
             'Dein Merkzettel:\n'
             '– App steht auf der Seite des Anbieters\n'
             '– Adresse selbst eingetippt\n'
             '– Herausgeber passt zum Anbieter\n'
             '– Die 12 Wörter kennt nur du\n\n'
             'Das sind die groben Schritte. Wie ich Kauf, Börse und Wallet heute Schritt für Schritt aufbaue, zeige ich im Training.\n\n'
             'Keine Anbieter-Empfehlung, keine Coin-Empfehlung. Für jeden Krypto-Anfänger, der Bitcoin kaufen, eine Wallet nutzen und sich vor Betrug schützen will.\n\n'
             + _CTA8 + '\n\n' + _HT7))



# Beitrag 9 (Lauf vom 20.12.2026): FAQ beantworten, Kann ich mit wenig Zeit einsteigen?
_CTA9 = 'Das kostenlose Training findest du im Link in meiner Bio.'
POSTS[9] = dict(
    format='FAQ beantworten',
    thema='Kann ich mit wenig Zeit einsteigen? 75.000 $ verloren, an der Zeit lag es nie (gefälschte App, Influencer-Coin, Panikverkauf)',
    slides=lambda: [
        _h('„Kann ich mit wenig Zeit einsteigen?“ Ich hab <em>75.000 $</em> verloren. An der Zeit lag es nie.',
           sub='Die Frage, die ich mir heute stelle, steht auf Folie 6.', label='HÄUFIGE FRAGE', cue='Wohin die 75.000 $ gingen'),
        _pr(head='Wohin mein Geld ging', big='75.000 $',
            big_sub='70.000 $ an eine gefälschte Wallet-App, geladen, weil sie echt aussah. 5.000 $ in einen Influencer-Coin, weil ein bekanntes Gesicht ihn zeigte.',
            cue='Was beide Käufe gemeinsam hatten'),
        _pt(1, 'Mir fehlte keine Zeit. Mir fehlte Verständnis.',
            'Für beide Käufe hatte ich Zeit genug. Ich wusste nur nie, was ich da kaufe. Darum war das Geld weg.',
            cue='Warum mehr Hinschauen dich kein bisschen schützt'),
        _pt(2, 'Ein Blick auf den Kurs ersetzt keine Regel.',
            'Ende 2024 fiel der Kurs. Eine Regel für so einen Tag hatte ich keine. Also hat die Angst entschieden: alle meine Bitcoin verkauft, in Panik.',
            cue='Wofür du Zeit wirklich brauchst'),
        _pt(3, 'Zeit brauchst du vor allem einmal: zum Verstehen.',
            'Was kaufe ich? Wer verdient daran? Wo liegt mein Schlüssel? Diese Fragen hab ich mir Schritt für Schritt selbst beantwortet. Daraus wurde mein einfaches, langfristiges System.',
            cue='Dein Test in 5 Sekunden'),
        _pt(4, 'Der 5-Sekunden-Test vor jedem Kauf.',
            'Kannst du in einem Satz sagen, was du kaufst und wo dein Schlüssel liegt? Ja: weiter. Nein: erst verstehen, dann kaufen.',
            cue='Dein Merkzettel'),
        _m(['Mir fehlte nie Zeit, mir fehlte Verständnis', 'Ein Blick auf den Kurs ersetzt keine Regel',
            'Zeit brauchst du einmal: zum Verstehen', 'Test: Was kaufe ich, wo liegt mein Schlüssel?'],
           cta='Speichere dir das für deinen ersten Kauf.'),
        _c(_CTA9)],
    alt=['FAQ, häufige Frage: Kann ich mit wenig Zeit einsteigen? Ich hab 75.000 Dollar verloren. An der Zeit lag es nie. Die Frage, die ich mir heute stelle, steht auf Folie 6',
         'Beleg, wohin mein Geld ging: 75.000 Dollar. 70.000 Dollar an eine gefälschte Wallet-App, geladen, weil sie echt aussah. 5.000 Dollar in einen Influencer-Coin, weil ein bekanntes Gesicht ihn zeigte',
         'Punkt 1: Mir fehlte keine Zeit, mir fehlte Verständnis. Für beide Käufe hatte ich Zeit genug. Ich wusste nur nie, was ich da kaufe',
         'Punkt 2: Ein Blick auf den Kurs ersetzt keine Regel. Ende 2024 fiel der Kurs, eine Regel für so einen Tag hatte ich keine. Also hat die Angst entschieden, alle meine Bitcoin verkauft, in Panik',
         'Punkt 3: Zeit brauchst du vor allem einmal, zum Verstehen. Was kaufe ich, wer verdient daran, wo liegt mein Schlüssel. Daraus wurde mein einfaches, langfristiges System',
         'Punkt 4, der 5-Sekunden-Test vor jedem Kauf: Kannst du in einem Satz sagen, was du kaufst und wo dein Schlüssel liegt? Ja: weiter. Nein: erst verstehen, dann kaufen',
         'Merkzettel: Mir fehlte nie Zeit, mir fehlte Verständnis; ein Blick auf den Kurs ersetzt keine Regel; Zeit brauchst du einmal, zum Verstehen; Test: Was kaufe ich, wo liegt mein Schlüssel? Speichere dir das für deinen ersten Kauf',
         _CTA9],
    caption=('Wenig Zeit hat mich nie Geld gekostet. Wenig Verständnis schon: 75.000 $.\n\n'
             '„Kann ich mit wenig Zeit in Krypto einsteigen?“ Diese Frage stellen mir viele Anfänger. Meist mit Job, Familie und vollem Kalender.\n\n'
             'Ich weiß, wie es dir geht. Du denkst, Bitcoin braucht jeden Tag Stunden am Handy. Mir ging es genauso. Nur lagen meine teuersten Verluste ganz woanders:\n\n'
             '– 70.000 $ an eine gefälschte Wallet-App. Geladen hab ich sie, weil sie echt aussah.\n'
             '– 5.000 $ in einen Influencer-Coin. Gekauft, weil ein bekanntes Gesicht ihn zeigte.\n'
             '– Ende 2024 alle meine Bitcoin verkauft, in Panik. Der Kurs fiel, eine Regel hatte ich keine.\n\n'
             'Für keinen dieser Fehlgriffe fehlte mir Zeit. Mir fehlte Verständnis.\n\n'
             'Das hab ich herausgefunden:\n'
             '– Zeit brauchst du vor allem einmal, am Anfang: um zu verstehen, was du kaufst, wer daran verdient und wo dein Schlüssel liegt.\n'
             '– Ein Blick auf den Kurs ersetzt keine Regel. Häufiger hinschauen macht dich vor Betrug und Panik kein bisschen sicherer.\n'
             '– Danach läuft mein System einfach und langfristig, Jahr für Jahr gleich.\n\n'
             'Dein 5-Sekunden-Test vor jedem Kauf:\n'
             'Kannst du in einem Satz sagen, was du kaufst und wo dein Schlüssel liegt? Ja: weiter. Nein: erst verstehen, dann kaufen.\n\n'
             'Dein Merkzettel:\n'
             '– Mir fehlte nie Zeit, mir fehlte Verständnis\n'
             '– Ein Blick auf den Kurs ersetzt keine Regel\n'
             '– Zeit brauchst du einmal: zum Verstehen\n'
             '– Test: Was kaufe ich, wo liegt mein Schlüssel?\n\n'
             'Wie mein System im Detail aussieht und welche drei Fehlgriffe Anfänger am meisten kosten, zeige ich im Training.\n\n'
             'Keine Coin-Empfehlung, keine Anbieter-Empfehlung, keine Kursprognose. Für jeden Krypto-Anfänger, der Bitcoin kaufen, eine Wallet nutzen und sich vor Betrug schützen will.\n\n'
             + _CTA9 + '\n\n' + _HT7))

def render(n):
    p = POSTS[n]
    for k in ('thema', 'caption'):
        check_text('Beitrag %d %s' % (n, k), p[k])
    for i, a in enumerate(p.get('alt', [])):
        check_text('Beitrag %d alt %d' % (n, i + 1), a)
    build('beitrag-%d' % n, p['slides']())
    sheet('beitrag-%d' % n)


if __name__ == '__main__':
    for n in ([int(a) for a in sys.argv[1:]] or sorted(POSTS)):
        render(n)
