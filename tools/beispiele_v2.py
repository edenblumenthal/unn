# -*- coding: utf-8 -*-
"""Instagram-Beispiele 17 bis 19 nach Abschnitt 3a (Hook -> Retain -> Reward).

Folienfolge: Hook -> Proof -> Punkte mit Sog -> Merkzettel -> CTA.
Neue Texte als weiteren POSTS-Eintrag anhaengen. Neu geschrieben am 12.12.2026.
Rendern: python3 tools/beispiele_v2.py [Nummer]
"""
import sys
from gen import s_hook, s_point, s_proof, s_memo, s_cta, build, sheet, check_text, s_flow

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
             '„Kann ich mit wenig Zeit in Krypto einsteigen?“ Diese Frage kommt oft.\n\n'
             'Ich weiß, wie es dir geht. Du hast wenig Zeit und Angst, etwas zu übersehen. Bei mir lagen die teuersten Verluste ganz woanders:\n\n'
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


# Beiträge 10 bis 12 (Lauf vom 23.12.2026): Aufzählung, Statement-Karussell, Gegenüberstellung
from gen import s_mail as _ml, s_vs as _vs

_CTA10 = 'Speichere dir das, bevor die nächste Retter-Mail kommt.'
POSTS[10] = dict(
    format='Aufzählung',
    thema='Thomas: 4 Retter-Mails nach 40.000 $ Verlust, keine echt (Recovery-Betrug, BaFin-Warnung)',
    slides=lambda: [
        _h('Vier Mails nach <em>40.000 $</em> Verlust. Jede bot Hilfe. Keine war echt.',
           sub='Thomas (Name geändert) leitet mir jede weiter und fragt: echt? Hier sind alle vier.',
           cue='Erst der Verlust dahinter'),
        _pr(big='40.000 $', big_sub='verlor Thomas nach eigener Aussage beim Online-Trading. Seitdem schreiben ihm die Retter.',
            cue='Mail 1 beruft sich auf eine Aufsicht'),
        _ml('Angebliche Londoner Kanzlei', '„Im Auftrag der britischen Finanzaufsicht“',
            'Will das verlorene Geld zurückholen. Zahlung nur bei Erfolg.', tag='Mail 1', label='SINNGEMÄSS WIEDERGEGEBEN',
            note='Laut BaFin kontaktiert die britische Aufsicht FCA keine Verbraucher in Deutschland. (Quelle: BaFin, 28.10.2022)',
            cue='Mail 2 nennt sich BaFin'),
        _ml('„BaFin Team“', 'Mit Link zur echten BaFin-Seite',
            'Schreibt, die BaFin sei ein „legitimes und seriöses Unternehmen“.', tag='Mail 2', label='SINNGEMÄSS WIEDERGEGEBEN',
            note='Die BaFin ist eine Behörde. Verlorenes Geld zurückholen ist laut BaFin keine ihrer Aufgaben. (Quelle: BaFin, 04.05.2026)',
            cue='Mail 3 will deine Stromrechnung'),
        _ml('„Blockchain Support“', '2,08 BTC angeblich ausgesetzt',
            'Für die Freigabe verlangt er Ausweis und Stromrechnung.', tag='Mail 3', label='SINNGEMÄSS WIEDERGEGEBEN',
            note='Bitcoin gehört keiner Firma. Einen Support, der Coins freigibt, gibt es dort nie.',
            cue='Mail 4 sieht am echtesten aus'),
        _ml('„Coinbase Wallet“', 'Von einer fremden Adresse',
            'Ein bekannter Name im Absender. Die Mailadresse dahinter gehört einem Fremden.', tag='Mail 4', label='SINNGEMÄSS WIEDERGEGEBEN',
            note='Den Namen im Absender kann jeder frei eintippen. Es zählt die Adresse dahinter.',
            cue='Dein Merkzettel'),
        _m(['Die BaFin schreibt dich nie von selbst an', 'Ein echter Link macht keine Mail echt',
            'Ausweis und Stromrechnung bleiben bei dir', 'Es zählt die Adresse, nie der Name im Absender',
            'Test: Will die Mail zuerst etwas von dir? Dann löschen.']),
        _c(_CTA10)],
    alt=['Aufzählung: Vier Mails nach 40.000 Dollar Verlust. Jede bot Hilfe, keine war echt. Thomas, Name geändert, leitet mir jede weiter und fragt: echt? Hier sind alle vier',
         'Beleg: 40.000 Dollar verlor Thomas nach eigener Aussage beim Online-Trading. Seitdem schreiben ihm die Retter',
         'Mail 1, sinngemäß wiedergegeben: eine angebliche Londoner Kanzlei, im Auftrag der britischen Finanzaufsicht. Will das verlorene Geld zurückholen, Zahlung nur bei Erfolg. Laut BaFin kontaktiert die britische Aufsicht FCA keine Verbraucher in Deutschland. Quelle: BaFin, 28.10.2022',
         'Mail 2, sinngemäß wiedergegeben: ein BaFin Team mit Link zur echten BaFin-Seite schreibt, die BaFin sei ein legitimes und seriöses Unternehmen. Die BaFin ist eine Behörde, verlorenes Geld zurückholen ist laut BaFin keine ihrer Aufgaben. Quelle: BaFin, 04.05.2026',
         'Mail 3, sinngemäß wiedergegeben: ein Blockchain Support meldet 2,08 BTC als ausgesetzt und verlangt für die Freigabe Ausweis und Stromrechnung. Bitcoin gehört keiner Firma, einen Support, der Coins freigibt, gibt es dort nie',
         'Mail 4, sinngemäß wiedergegeben: eine Coinbase Wallet von einer fremden Adresse. Ein bekannter Name im Absender, die Mailadresse dahinter gehört einem Fremden. Den Namen im Absender kann jeder frei eintippen, es zählt die Adresse dahinter',
         'Merkzettel: Die BaFin schreibt dich nie von selbst an; ein echter Link macht keine Mail echt; Ausweis und Stromrechnung bleiben bei dir; es zählt die Adresse, nie der Name im Absender; Test: Will die Mail zuerst etwas von dir? Dann löschen',
         _CTA10],
    caption=('Erst ist das Geld weg. Dann schreibt dir jemand, der es zurückholen will.\n\n'
             'Thomas (Name geändert, anonym und mit Zustimmung) hat beim Online-Trading nach eigener Aussage rund 40.000 $ verloren. '
             'Seitdem kommen Mails. Jede leitet er an mich weiter und fragt: echt?\n\n'
             'Die vier Absender, sinngemäß wiedergegeben:\n\n'
             '1. Eine angebliche Londoner Kanzlei, „im Auftrag der britischen Finanzaufsicht“\n'
             '– Will das Geld zurückholen. Zahlung nur bei Erfolg.\n'
             '– Laut BaFin kontaktiert die britische Aufsicht FCA keine Verbraucher in Deutschland (Quelle: BaFin, Warnung vom 28.10.2022).\n\n'
             '2. Ein „BaFin Team“\n'
             '– Schreibt, die BaFin sei ein „legitimes und seriöses Unternehmen“, und verlinkt die echte BaFin-Seite.\n'
             '– Die BaFin ist eine Behörde. Verlorenes Geld zurückholen gehört laut BaFin zu keiner ihrer Aufgaben. '
             'Sie beauftragt dafür keine Dritten und schreibt von sich aus niemanden an (Quelle: BaFin, Verbrauchermitteilung vom 04.05.2026).\n\n'
             '3. Ein „Blockchain Support“\n'
             '– Meldet 2,08 BTC als ausgesetzt und will Ausweis und Stromrechnung.\n'
             '– Bitcoin gehört keiner Firma. Einen Support, der Coins freigibt, gibt es dort nie.\n\n'
             '4. Eine „Coinbase Wallet“\n'
             '– Bekannter Name im Absender, geschickt von einer fremden Adresse.\n'
             '– Den Namen im Absender kann jeder frei eintippen. Es zählt die Adresse dahinter.\n\n'
             'Ich kenne das Gefühl nach einem Verlust. Du greifst nach jeder Hand, die sich anbietet. '
             'Ich hab nach meinen Verlusten lange bei anderen nach Bestätigung gesucht. Genau dort warten die Retter.\n\n'
             'Dein Merkzettel:\n'
             '– Die BaFin schreibt dich nie von selbst an\n'
             '– Ein echter Link macht keine Mail echt\n'
             '– Ausweis und Stromrechnung bleiben bei dir\n'
             '– Es zählt die Adresse, nie der Name im Absender\n'
             '– Test: Will die Mail zuerst etwas von dir? Dann löschen.\n\n'
             'Keine Anbieter-Empfehlung. Für jeden Krypto-Anfänger, der nach einem Betrug Hilfe sucht, eine Wallet hat oder an einer Börse Bitcoin kauft.\n\n'
             'Hast du nach einem Verlust schon so eine Mail bekommen? Schreib Ja oder Nein in die Kommentare.\n\n'
             + _CTA10 + '\n\n' + _HT7))

_CTA11 = 'Schick das jemandem, der gerade seinen ersten Bitcoin kaufen will.'
_SRC11a = 'Blockstream Glossar, Eintrag „Sats“'
_SRC11b = 'Verbraucherzentrale, Kryptoanlagen: Was sind die Risiken?, Stand 06.08.2026'
POSTS[11] = dict(
    format='Statement-Karussell',
    thema='Dein erster Bitcoin-Kauf sollte lächerlich klein sein (5.000 $ Influencer-Coin, wie viel Geld zum Start)',
    slides=lambda: [
        _h('Dein erster Bitcoin-Kauf sollte <em>lächerlich klein</em> sein.',
           sub='Klingt nach Zeitverschwendung. Mein Influencer-Coin sieht das anders.', cue='Was er mich gekostet hat'),
        _pr(big='5.000 $', big_sub='steckte ich in einen Influencer-Coin, weil ein bekanntes Gesicht ihn zeigte. Mit 50 € hätte mich derselbe Fehlgriff 50 € gekostet.',
            cue='Warum klein am Anfang zählt'),
        _pt(1, 'Am Anfang weißt du am wenigsten.',
            'Darum ist dort jeder Fehlgriff am wahrscheinlichsten. Bei mir kamen Influencer-Coin, Memecoin und Cloud-Mining, bevor ich verstand, was ich kaufe.',
            cue='Der Einwand, den ich am häufigsten höre'),
        _pt(2, '„Ein Bitcoin ist mir zu teuer.“',
            'Du musst keinen ganzen kaufen. Ein Bitcoin teilt sich in 100 Millionen Stücke. Das kleinste heißt Satoshi.',
            source=_SRC11a, cue='Was ein kleiner Betrag dir schenkt'),
        _pt(3, 'Ein kleiner Betrag kauft dir Übung.',
            'Den ersten Kauf, die erste Wallet, die erste Überweisung machst du mit Geld, dessen Verlust du verschmerzt. Ein Fehlgriff kostet dann Kleingeld statt Erspartes.',
            cue='Und jetzt die milde Seite'),
        _pt(4, 'Klein bleibt es nur am Anfang.',
            'Verstehst du, was du kaufst und wo dein Schlüssel liegt, darf der Betrag wachsen. Wie viel, entscheidest du. Auch ein Totalverlust ist bei Krypto denkbar.',
            source=_SRC11b, cue='Dein Merkzettel'),
        _m(['Erster Kauf: so klein, dass ein Fehlgriff kaum wehtut', 'Ein Bitcoin teilt sich in 100 Millionen Stücke',
            'Erst verstehen, dann den Betrag erhöhen', 'Nur Geld, dessen Verlust du verschmerzt']),
        _c(_CTA11)],
    alt=['Statement: Dein erster Bitcoin-Kauf sollte lächerlich klein sein. Klingt nach Zeitverschwendung, mein Influencer-Coin sieht das anders',
         'Beleg: 5.000 Dollar steckte ich in einen Influencer-Coin, weil ein bekanntes Gesicht ihn zeigte. Mit 50 Euro hätte mich derselbe Fehlgriff 50 Euro gekostet',
         'Punkt 1: Am Anfang weißt du am wenigsten, darum ist dort jeder Fehlgriff am wahrscheinlichsten. Bei mir kamen Influencer-Coin, Memecoin und Cloud-Mining, bevor ich verstand, was ich kaufe',
         'Punkt 2: Ein Bitcoin ist mir zu teuer. Du musst keinen ganzen kaufen, ein Bitcoin teilt sich in 100 Millionen Stücke, das kleinste heißt Satoshi. Quelle: Blockstream Glossar',
         'Punkt 3: Ein kleiner Betrag kauft dir Übung. Den ersten Kauf, die erste Wallet, die erste Überweisung machst du mit Geld, dessen Verlust du verschmerzt',
         'Punkt 4: Klein bleibt es nur am Anfang. Verstehst du, was du kaufst und wo dein Schlüssel liegt, darf der Betrag wachsen. Auch ein Totalverlust ist bei Krypto denkbar. Quelle: Verbraucherzentrale',
         'Merkzettel: erster Kauf so klein, dass ein Fehlgriff kaum wehtut; ein Bitcoin teilt sich in 100 Millionen Stücke; erst verstehen, dann den Betrag erhöhen; nur Geld, dessen Verlust du verschmerzt',
         _CTA11],
    caption=('„Mit 50 € lohnt sich Bitcoin kaum.“ Für deinen ersten Kauf ist genau das der Punkt.\n\n'
             'Meine These: Dein erster Bitcoin-Kauf sollte lächerlich klein sein.\n\n'
             'Warum ich so denke:\n'
             '– 5.000 $ hab ich in einen Influencer-Coin gesteckt, weil ein bekanntes Gesicht ihn zeigte. Das Geld war weg. Mit 50 € hätte mich derselbe Fehlgriff 50 € gekostet.\n'
             '– Am Anfang weißt du am wenigsten. Bei mir kamen Influencer-Coin, Memecoin und Cloud-Mining, bevor ich verstand, was ich kaufe.\n'
             '– „Ein Bitcoin ist mir zu teuer“ zählt dabei kaum. Ein Bitcoin teilt sich in 100 Millionen Stücke, das kleinste heißt Satoshi (Quelle: Blockstream Glossar, Eintrag „Sats“).\n'
             '– Ein kleiner Betrag kauft dir Übung: den ersten Kauf, die erste Wallet, die erste Überweisung. Ein Fehlgriff kostet dann Kleingeld statt Erspartes.\n\n'
             'Die milde Seite: Klein bleibt es nur am Anfang. Verstehst du, was du kaufst und wo dein Schlüssel liegt, darf der Betrag wachsen. '
             'Wie viel, entscheidest du. Auch ein Totalverlust ist bei Krypto denkbar (Quelle: Verbraucherzentrale, „Kryptoanlagen: Was sind die Risiken?“, Stand 06.08.2026).\n\n'
             'Dein Merkzettel:\n'
             '– Erster Kauf: so klein, dass ein Fehlgriff kaum wehtut\n'
             '– Ein Bitcoin teilt sich in 100 Millionen Stücke\n'
             '– Erst verstehen, dann den Betrag erhöhen\n'
             '– Nur Geld, dessen Verlust du verschmerzt\n\n'
             'Keine Kursprognose, keine Coin-Empfehlung, keine Anbieter-Empfehlung. Für jeden Krypto-Anfänger, der Bitcoin kaufen will und Angst vor dem ersten Fehlgriff hat.\n\n'
             'Mit welchem Betrag in Euro hast du angefangen oder würdest du anfangen? Schreib die Zahl in die Kommentare.\n\n'
             + _CTA11 + '\n\n' + _HT7))

_CTA12 = 'Speichere dir das, bevor du deine Hardware-Wallet einrichtest.'
_SRC12 = 'BTC-ECHO, 16.08.2024: Das BSI rät zu Hardware-Wallets'


def _vs_mit_quelle(*a, source='', **k):
    s = _vs(*a, **k)
    s['inner'] = s['inner'][:-len('</div>')] + '<div class="src chk">Quelle: %s</div></div>' % _esc(source)
    return s


_L12 = ['Deine Schlüssel bleiben auf dem Gerät, offline.', 'Schadsoftware auf Handy oder Rechner kommt kaum an sie ran.',
        'Jede Überweisung bestätigst du am Gerät.']
_R12 = ['Deine 12 Wörter. Wer sie kennt, braucht dein Gerät nie.', 'Die Adresse, an die du sendest. Vergleich sie am Gerät.',
        'Woher das Gerät kommt. Kauf es neu beim Hersteller.']
POSTS[12] = dict(
    format='Gegenüberstellung',
    thema='Was eine Hardware-Wallet schützt – was nur du schützt (Anrufer wollte die 12 Wörter)',
    slides=lambda: [_vs_mit_quelle('Schützt deine Hardware-Wallet', _L12, 'Schützt nur du', _R12,
                                   title='Ein Anrufer wollte meine <em>12 Wörter</em>. Keine Hardware-Wallet hätte ihn gestoppt.',
                                   cta=_CTA12, label='SICHERHEIT', source=_SRC12)],
    alt=['Gegenüberstellung: Ein Anrufer wollte meine 12 Wörter, keine Hardware-Wallet hätte ihn gestoppt. Schützt deine Hardware-Wallet: Deine Schlüssel bleiben auf dem Gerät, offline; Schadsoftware auf Handy oder Rechner kommt kaum an sie ran; Jede Überweisung bestätigst du am Gerät. Schützt nur du: Deine 12 Wörter, wer sie kennt, braucht dein Gerät nie; Die Adresse, an die du sendest, vergleich sie am Gerät; Woher das Gerät kommt, kauf es neu beim Hersteller. Speichere dir das, bevor du deine Hardware-Wallet einrichtest. Quelle: BTC-ECHO, 16.08.2024, das BSI rät zu Hardware-Wallets.'],
    caption=('Er wollte meine Seed-Phrase zum „Synchronisieren“. Ich gab ihm zwölf ausgedachte Wörter.\n\n'
             'Das war am Telefon, in der Community eines Mining-Anbieters. Der Betrüger rastete aus.\n\n'
             'Eine Hardware-Wallet ist eine gute Sache. Auch das BSI rät zu Hardware-Wallets (Quelle: BTC-ECHO, 16.08.2024). '
             'Den Anrufer hätte sie trotzdem nie gestoppt. Wer deine 12 Wörter kennt, braucht dein Gerät nie.\n\n'
             'Das schützt deine Hardware-Wallet:\n'
             '– Deine Schlüssel bleiben auf dem Gerät, offline.\n'
             '– Schadsoftware auf Handy oder Rechner kommt kaum an sie ran.\n'
             '– Jede Überweisung bestätigst du am Gerät.\n\n'
             'Das schützt nur du:\n'
             '– Deine 12 Wörter. Sie öffnen deine Wallet auch ohne das Gerät.\n'
             '– Die Adresse, an die du sendest. Vergleich sie am Gerät, bevor du bestätigst.\n'
             '– Woher das Gerät kommt. Kauf es neu beim Hersteller.\n\n'
             'Das Gerät schützt deine Schlüssel. Deine Seed-Phrase schützt nur du.\n\n'
             'Keine Anbieter-Empfehlung, keine Coin-Empfehlung. Für jeden Krypto-Anfänger, der Bitcoin von der Börse in eine eigene Wallet holen will.\n\n'
             'Hast du deine 12 Wörter schon einmal in ein Handy eingetippt oder fotografiert? Schreib Ja oder Nein in die Kommentare.\n\n'
             + _CTA12 + '\n\n' + _HT7))


_CTA13 = 'Schick das jemandem, der sagt, Krypto sei nur Betrug.'
_SRC13 = 'Chainalysis, Crypto Crime Report 2026, via The Block, 08.01.2026'
POSTS[13] = dict(
    format='Nischenmythos entlarven',
    thema='Mythos: Krypto ist nur Betrug (unter 1 % laut Chainalysis, Betrug sitzt an App, Kontakt, Versprechen)',
    slides=lambda: [
        s_hook('„Krypto ist nur Betrug.“', label='MYTHOS',
               sub='Ich hab <em>70.000 $</em> an Betrüger verloren. Der Bitcoin selbst hat mir davon keinen Cent genommen.',
               cue='Die Zahl, die den Mythos kippt'),
        s_proof(big='unter 1 %', big_sub='aller Krypto-Zahlungen gingen 2025 an Adressen von Kriminellen. In Summe trotzdem 154 Mrd. $.',
                source=_SRC13, cue='Wo der Betrug bei mir saß'),
        s_point(1, 'Die App', 'Meine Wallet-App sah echt aus. Als Handy-App gab es sie beim Anbieter nie. 70.000 $ weg. Gefälscht war die App, kein Bitcoin.',
                cue='Der 2. Ort will Geld vor der Auszahlung'),
        s_point(2, 'Der Kontakt', 'Ein Betrüger auf Instagram wollte vor der Auszahlung eine „Netzwerkgebühr“. Ich zahlte. Die Auszahlung kam nie.',
                cue='Der 3. Ort klingt am sichersten'),
        s_point(3, 'Das Versprechen', '4.000 bis 5.000 $ steckte ich in ein Cloud-Mining mit festen Renditen. Die feste Zahl hat mich beruhigt. Weg war das Geld trotzdem.',
                cue='Die Frage, die ich mir heute stelle'),
        s_point('Ergebnis', 'Ich frage heute nie: Ist Krypto Betrug?',
                'Ich frage: Wer steht zwischen mir und meinem Bitcoin? Eine App, ein Kontakt oder ein Versprechen? Genau dort prüfe ich.',
                cue='Dein Merkzettel'),
        s_memo(['Unter 1 % der Krypto-Zahlungen gehen an Kriminelle (Chainalysis)',
                'Eine App nur, wenn der Anbieter sie selbst anbietet',
                'Wer vor der Auszahlung Geld will, zahlt nie aus',
                'Feste Rendite heißt: Finger weg',
                'Frage: Wer steht zwischen mir und meinem Bitcoin?']),
        s_cta(_CTA13)],
    alt=['Mythos: Krypto ist nur Betrug. Ich hab 70.000 Dollar an Betrüger verloren, der Bitcoin selbst hat mir davon keinen Cent genommen',
         'Beleg: unter 1 Prozent aller Krypto-Zahlungen gingen 2025 an Adressen von Kriminellen, in Summe trotzdem 154 Milliarden Dollar. Quelle: Chainalysis, Crypto Crime Report 2026, via The Block, 08.01.2026',
         'Punkt 1, die App: Meine Wallet-App sah echt aus, als Handy-App gab es sie beim Anbieter nie. 70.000 Dollar weg, gefälscht war die App, kein Bitcoin',
         'Punkt 2, der Kontakt: Ein Betrüger auf Instagram wollte vor der Auszahlung eine Netzwerkgebühr. Ich zahlte, die Auszahlung kam nie',
         'Punkt 3, das Versprechen: 4.000 bis 5.000 Dollar steckte ich in ein Cloud-Mining mit festen Renditen. Die feste Zahl hat mich beruhigt, weg war das Geld trotzdem',
         'Ergebnis: Ich frage heute nie, ob Krypto Betrug ist. Ich frage, wer zwischen mir und meinem Bitcoin steht: eine App, ein Kontakt oder ein Versprechen',
         'Merkzettel: unter 1 Prozent der Krypto-Zahlungen gehen an Kriminelle; eine App nur, wenn der Anbieter sie selbst anbietet; wer vor der Auszahlung Geld will, zahlt nie aus; feste Rendite heißt Finger weg; Frage: Wer steht zwischen mir und meinem Bitcoin?',
         _CTA13],
    caption=('Fast jeder Betrug, den ich erlebt hab, saß neben dem Bitcoin. Nie im Bitcoin.\n\n'
             'Der Mythos: Krypto ist nur Betrug.\n\n'
             'Ich verstehe, woher der Satz kommt. Ich hab 70.000 $ an eine gefälschte Wallet-App verloren. Ich hab einem Betrüger auf Instagram eine „Netzwerkgebühr“ gezahlt. Ich hab 4.000 bis 5.000 $ in ein Cloud-Mining mit festen Renditen gesteckt.\n\n'
             'Die Zahl dazu: Unter 1 % aller Krypto-Zahlungen gingen 2025 an Adressen von Kriminellen. In Summe trotzdem 154 Mrd. $ (Quelle: Chainalysis, Crypto Crime Report 2026, via The Block, 08.01.2026). Wenig im Anteil, viel Geld in Summe. Darum lohnt der Blick, wo der Betrug sitzt.\n\n'
             'Bei mir saß er an drei Orten:\n'
             '1. Die App. Sie sah echt aus, als Handy-App gab es sie beim Anbieter nie. Gefälscht war die App, kein Bitcoin.\n'
             '2. Der Kontakt. Wer vor der Auszahlung eine Gebühr will, zahlt nie aus.\n'
             '3. Das Versprechen. Eine feste Rendite hat mich beruhigt. Weg war das Geld trotzdem.\n\n'
             'Meine Frage heute: Wer steht zwischen mir und meinem Bitcoin? Eine App, ein Kontakt oder ein Versprechen? Genau dort prüfe ich.\n\n'
             'Dein Merkzettel:\n'
             '– Unter 1 % der Krypto-Zahlungen gehen an Kriminelle (Chainalysis)\n'
             '– Eine Wallet-App nur, wenn der Anbieter sie selbst anbietet\n'
             '– Wer vor der Auszahlung Geld will, zahlt nie aus\n'
             '– Feste Rendite heißt: Finger weg\n'
             '– Frage: Wer steht zwischen mir und meinem Bitcoin?\n\n'
             'Keine Coin-Empfehlung, keine Kursprognose. Für jeden Krypto-Anfänger, der Betrug erkennen will, bevor er an einer Börse kauft oder eine Wallet einrichtet.\n\n'
             'Hast du selbst schon mal gedacht, Krypto sei nur Betrug? Schreib Ja oder Nein in die Kommentare.\n\n'
             + _CTA13 + '\n\n' + _HT7))


# Beitrag 14 (Lauf vom 25.12.2026): Erfolgsgeschichte, Damals Admin ohne bekanntes Team, heute ein eigenes System
_CTA14 = 'Das kostenlose Training findest du im Link in meiner Bio.'
POSTS[14] = dict(
    format='Erfolgsgeschichte',
    thema='Damals – Heute: Admin im Coin-Projekt ohne Antwort vom Team, Fake-Account mit meinem Namen, heute ein eigenes System (Gruppen-Kontakte)',
    slides=lambda: [
        s_hook('Damals Admin in einem Coin-Projekt, dessen Team nie antwortete. Heute jedes Jahr <em>fünfstellig</em> im Plus.',
               sub='Meine Zahl, kein Versprechen für dich. Dazwischen lag eine Gruppe, die Geld verlor.', cue='Was in meiner Gruppe passierte'),
        s_proof(head='Damals, in meiner eigenen Telegram-Gruppe', big='4.000–5.000 €',
                big_sub='So viel war geschätzt aus Wallets von Mitgliedern weg. Angeschrieben hatte sie ein Fake-Account mit meinem Namen.',
                cue='Die Frage, auf die nie eine Antwort kam'),
        s_point('Damals', 'Ich hab nach dem Team gefragt. Zurück kam nichts.',
                'Als Admin wollte ich wissen, wer hinter dem Projekt steht. Auf meine Fragen gab es keine Antwort. Mein Name stand trotzdem für die Gruppe.',
                cue='Was mein Name wert war'),
        s_point('Die Erkenntnis', 'Ein Name in der Gruppe beweist nichts.',
                'Meinen hat ein Fremder kopiert und damit Mitglieder privat angeschrieben. Name und Bild kann jeder übernehmen.',
                cue='Der Wendepunkt'),
        s_point('Wendepunkt', 'Ich hab angefangen, selbst zu verstehen.',
                'Schritt für Schritt. Was kaufe ich da? Wer steht dahinter? Wo liegt mein Schlüssel? Daraus wurde ein einfaches, langfristiges System.',
                cue='Was daraus wurde'),
        s_point('Heute', 'Jedes Jahr ein fünfstelliger Gewinn.',
                'Meine Zahl, kein Versprechen für dich. Dazu über 250 Kunden. Ich bin kein Genie. Wenn ich das nach 70.000 $ Verlust geschafft habe, schaffst du den sicheren Einstieg auch.',
                cue='Dein Merkzettel'),
        s_memo(['Kein bekanntes Team: kein Kauf',
                'Ein Name in der Gruppe beweist nichts',
                'Schreibt dir „der Admin“ privat: nichts senden',
                'Kaufen erst, wenn du erklären kannst, was es ist'],
               cta='Speichere dir das, bevor du einer Krypto-Gruppe beitrittst.'),
        s_cta(_CTA14)],
    alt=['Erfolgsgeschichte: Damals Admin in einem Coin-Projekt, dessen Team nie antwortete. Heute jedes Jahr fünfstellig im Plus. Meine Zahl, kein Versprechen für dich',
         'Beleg: In meiner eigenen Telegram-Gruppe waren geschätzt 4.000 bis 5.000 Euro aus Wallets von Mitgliedern weg. Angeschrieben hatte sie ein Fake-Account mit meinem Namen',
         'Damals: Ich hab nach dem Team gefragt, zurück kam nichts. Als Admin wollte ich wissen, wer hinter dem Projekt steht, auf meine Fragen gab es keine Antwort',
         'Die Erkenntnis: Ein Name in der Gruppe beweist nichts. Meinen hat ein Fremder kopiert und damit Mitglieder privat angeschrieben',
         'Wendepunkt: Ich hab angefangen, selbst zu verstehen. Was kaufe ich, wer steht dahinter, wo liegt mein Schlüssel. Daraus wurde ein einfaches, langfristiges System',
         'Heute: jedes Jahr ein fünfstelliger Gewinn, meine Zahl, kein Versprechen für dich. Dazu über 250 Kunden. Ich bin kein Genie, wenn ich das nach 70.000 Dollar Verlust geschafft habe, schaffst du den sicheren Einstieg auch',
         'Merkzettel: kein bekanntes Team, kein Kauf; ein Name in der Gruppe beweist nichts; schreibt dir der Admin privat, nichts senden; kaufen erst, wenn du erklären kannst, was es ist. Speichere dir das, bevor du einer Krypto-Gruppe beitrittst',
         _CTA14],
    caption=('Mein Name stand für ein Coin-Projekt. Wer dahinter stand, hab ich nie erfahren.\n\n'
             'Ich weiß, wie es dir geht. Du bist in einer Krypto-Gruppe, der Admin wirkt vertraut, der Name passt. Also wird es schon stimmen.\n\n'
             'Mir ging es genauso, nur von der anderen Seite:\n'
             '– Ich war Admin in der Telegram-Gruppe eines Coin-Projekts.\n'
             '– Ich hab gefragt, wer das Entwicklerteam ist. Eine Antwort kam nie.\n'
             '– Ein Fake-Account mit meinem Namen schrieb Mitglieder privat an.\n'
             '– Danach waren Wallets leer, geschätzt 4.000 bis 5.000 €.\n\n'
             'Das habe ich herausgefunden: Ein Name in einer Gruppe beweist nichts. Name und Bild kann jeder kopieren. Sicher wird es erst, wenn du selbst verstehst, was du kaufst und wer dahinter steht.\n\n'
             'Schritt für Schritt hab ich genau das gemacht. Daraus wurde ein einfaches, langfristiges System für Bitcoin.\n\n'
             'Heute steht bei mir jedes Jahr ein fünfstelliger Krypto-Gewinn. Meine Zahl, kein Versprechen für dich. Dazu über 250 Kunden.\n\n'
             'Dein Merkzettel:\n'
             '– Kein bekanntes Team: kein Kauf\n'
             '– Ein Name in der Gruppe beweist nichts\n'
             '– Schreibt dir „der Admin“ privat: nichts senden\n'
             '– Kaufen erst, wenn du erklären kannst, was es ist\n\n'
             'Ich bin kein Genie. Wenn ich das nach 70.000 $ Verlust geschafft habe, schaffst du den sicheren Einstieg auch.\n\n'
             'Keine Coin-Empfehlung, keine Kursprognose. Für jeden Krypto-Anfänger, der in Gruppen unterwegs ist und sich vor Betrug an Wallet und Börse schützen will.\n\n'
             + _CTA14 + '\n\n' + _HT7))



# Beitrag 15 (Lauf vom 26.12.2026): Visueller Post, Ablauf mit Pfeilen, Peters Fall (Fake-Trading über Instagram-Werbung)
_CTA15 = 'Schick das jemandem, der auf Instagram Werbung für ein Nebeneinkommen sieht.'
_STEPS15 = [
    ('Werbung auf Instagram: gute Gewinne, Nebeneinkommen.', 'Gewinn wird versprochen, bevor du etwas verstehst.'),
    ('Für gut 250 € wird sein Handelskonto „aktiviert“.', 'Du zahlst, bevor du einen echten Anbieter siehst.'),
    ('„Laura“ ruft mehrmals am Tag an und handelt für ihn.', 'Eine Fremde entscheidet über dein Geld.'),
    ('Für ein Angebot über 10.000 € will sie 5.000 € privat dazulegen. Peter holt 5.000 € Bargeld von der Kreditkarte.', 'Jemand legt angeblich Geld dazu, damit du mehr einzahlst.'),
    ('Das Konto zeigt 83.000 €. Ausgezahlt werden 5 €.', 'Eine Zahl auf dem Bildschirm ist kein Geld.'),
]
POSTS[15] = dict(
    format='Visueller Post',
    thema='Ablauf mit Pfeilen: Peter, 250 € rein, 83.000 € auf dem Bildschirm, 5 € raus, 5 Schritte mit Warnsignal (Fake-Trading über Instagram-Werbung)',
    slides=lambda: [s_flow('250 € rein. 83.000 € auf dem Bildschirm. <em>5 € raus.</em>', _STEPS15,
                           foot='Schaden laut Peters Anzeige: rund 62.000 €.',
                           source='Peter, Name geändert. Fall aus meiner Community, anonym und mit Zustimmung.',
                           cta=_CTA15)],
    alt=['Ablauf mit Pfeilen: 250 Euro rein, 83.000 Euro auf dem Bildschirm, 5 Euro raus. Peters Weg in fünf Schritten, je mit Warnsignal. '
         '1. Werbung auf Instagram mit guten Gewinnen und Nebeneinkommen, Warnsignal: Gewinn wird versprochen, bevor du etwas verstehst. '
         '2. Für gut 250 Euro wird sein Handelskonto aktiviert, Warnsignal: Du zahlst, bevor du einen echten Anbieter siehst. '
         '3. Laura ruft mehrmals am Tag an und handelt für ihn, Warnsignal: Eine Fremde entscheidet über dein Geld. '
         '4. Für ein Angebot über 10.000 Euro will sie 5.000 Euro privat dazulegen, Peter holt 5.000 Euro Bargeld von der Kreditkarte, Warnsignal: Jemand legt angeblich Geld dazu, damit du mehr einzahlst. '
         '5. Das Konto zeigt 83.000 Euro, ausgezahlt werden 5 Euro, Warnsignal: Eine Zahl auf dem Bildschirm ist kein Geld. '
         'Schaden laut Peters Anzeige rund 62.000 Euro. Peter, Name geändert. ' + _CTA15],
    caption=('Fünf Schritte. Jeder sah nach Gewinn aus.\n\n'
             'Peter (Name geändert) hat mir seinen Fall erzählt. Er ist anonym und mit seiner Zustimmung hier. So lief er ab:\n\n'
             '1. Eine Werbung auf Instagram. Gute Gewinne, ein Nebeneinkommen.\n'
             '2. Für gut 250 € wird sein Handelskonto „aktiviert“.\n'
             '3. „Laura“, angeblich zehn Jahre Erfahrung und Abteilungsleiterin, ruft mehrmals am Tag an. Sie handelt für ihn.\n'
             '4. Für ein Sechs-Monats-Angebot über 10.000 € will sie 5.000 € privat dazulegen. Peter holt 5.000 € als Bargeld von der Kreditkarte.\n'
             '5. Sein Konto zeigt 83.000 €. Ausgezahlt werden 5 €.\n\n'
             'Danach wurde es schlimmer. Statt einer Auszahlung landete Geld von Fremden auf seinem Girokonto. Das sollte er über eine Krypto-Börse an ein „Sicherheitskonto“ weiterschicken. Drei seiner Girokonten wurden geschlossen. Sein Schaden laut Anzeige: rund 62.000 €, einschließlich Forderungen aus zurückgebuchten Zahlungen.\n\n'
             'Die Warnsignale, Schritt für Schritt:\n'
             '– Gewinn wird versprochen, bevor du etwas verstehst\n'
             '– Du zahlst, bevor du einen echten Anbieter siehst\n'
             '– Eine Fremde handelt mit deinem Geld\n'
             '– Jemand legt angeblich Geld dazu, damit du mehr einzahlst\n'
             '– Eine Zahl auf dem Bildschirm ist kein Geld, erst die Auszahlung zählt\n\n'
             'Ich kenne das Gefühl. Mir hat ein Betrüger auf Instagram vor der Auszahlung eine „Netzwerkgebühr“ abverlangt. Ich hab gezahlt. Die Auszahlung kam nie.\n\n'
             'Keine Coin-Empfehlung, keine Anbieter-Empfehlung. Für jeden Krypto-Anfänger, der Bitcoin kaufen will und sich vor Betrug schützen möchte, bevor Geld auf eine Börse oder in eine Wallet geht.\n\n'
             'An welchem Schritt wärst du ausgestiegen? Schreib die Zahl in die Kommentare.\n\n'
             + _CTA15 + '\n\n' + _HT7))


# Beitrag 16 (Lauf vom 27.12.2026): Frage an die Zielgruppe, Gebühr vor Auszahlung (Instagram-Betrüger, Netzwerkgebühr)
_CTA16 = 'Schreib Ja oder Nein in die Kommentare.'
POSTS[16] = dict(
    format='Frage an die Zielgruppe',
    thema='Hand aufs Herz: Netzwerkgebühr gezahlt, 0 $ ausgezahlt, hättest du gezahlt? (Gebühr vor Auszahlung, Instagram-Betrüger, Verbraucherzentrale)',
    slides=lambda: [_s_question('„Zahl erst die Netzwerkgebühr, dann kommt dein Gewinn.“ Ich hab gezahlt. Ausgezahlt: 0 $. Hättest du gezahlt?',
                                cta=_CTA16, label='BETRUG ERKENNEN')],
    alt=['Frage an die Zielgruppe, Hand aufs Herz: Zahl erst die Netzwerkgebühr, dann kommt dein Gewinn. '
         'Ich hab gezahlt. Ausgezahlt: 0 Dollar. Hättest du gezahlt? ' + _CTA16],
    caption=('Dein Gewinn ist da. Davor steht nur eine Gebühr.\n\n'
             'So lief es bei mir. Ein Betrüger auf Instagram versprach mir eine Auszahlung. Vorher wollte er eine „Netzwerkgebühr“. '
             'Ich hab gezahlt. Die Auszahlung kam nie.\n\n'
             'Das ist kein Einzelfall. Die Verbraucherzentrale beschreibt genau diese Masche: Auszahlungen sind unmöglich oder werden an neue Einzahlungen gekoppelt, '
             'um angebliche Steuern oder Gebühren zu begleichen. (Quelle: Verbraucherzentrale, Anlagebetrug über WhatsApp-Gruppen, Stand 17.09.2026)\n\n'
             'Warum zahlt man trotzdem? Weil der Gewinn so nah aussieht. Neben der großen Zahl wirkt die Gebühr klein.\n\n'
             'Daran erkennst du die Masche:\n'
             '– Vor der Auszahlung sollst du zahlen: Gebühr, Steuer oder Freischaltung\n'
             '– Die Gebühr soll extra kommen, statt vom Guthaben abgezogen zu werden\n'
             '– Der Kontakt kam zu dir, über Instagram, WhatsApp oder eine Krypto-Gruppe\n\n'
             'Meine Regel heute: Wer vor dem Auszahlen Geld will, zahlt nie aus.\n\n'
             'Keine Coin-Empfehlung, keine Anbieter-Empfehlung. Für jeden Krypto-Anfänger, der Bitcoin kaufen will und sich vor Betrug schützen möchte, '
             'bevor Geld auf eine Börse oder in eine Wallet geht.\n\n'
             'Hand aufs Herz: Hättest du die Gebühr gezahlt? Ich frage, weil ich es getan hab.\n\n'
             + _CTA16 + '\n\n' + _HT7))



# Beitrag 17 (Lauf vom 28.12.2026): Schritt-für-Schritt-Anleitung, Sparplan statt Timing (Panikverkauf Ende 2024)
_CTA17 = 'Das kostenlose Training findest du im Link in meiner Bio.'
_S17 = [
    ('Erst verstehen, dann kaufen', 'Ich kaufe nur, was ich in zwei Sätzen erklären kann. Ein Ja von anderen ersetzt das eigene Verstehen nie.',
     'Schritt 2 nimmt dem Kurs die Macht'),
    ('Fester Betrag, fester Tag', 'Wie viel und wann, lege ich vorher fest. Beim Kauf schaue ich auf den Kalender, statt auf den Kurs.',
     'Schritt 3 gilt für die roten Tage'),
    ('Die Regel steht vor dem Kursrutsch', 'Was ich bei starkem Minus tue, schreibe ich vorher auf. Am roten Tag lese ich nur ab. Ende 2024 hatte ich keine solche Regel.',
     'Der letzte Schritt braucht am meisten Geduld'),
    ('Jahre statt Wochen', 'Mein System ist langfristig gebaut. Heute bringt es mir jedes Jahr einen fünfstelligen Gewinn. Meine Zahl, kein Versprechen für dich.',
     'Dein Merkzettel'),
]
_M17 = ['Nur kaufen, was du in zwei Sätzen erklären kannst', 'Betrag und Tag vorher festlegen',
        'Die Regel für rote Tage steht vorher auf Papier', 'In Jahren denken statt in Wochen']
_MC17 = 'Speichere dir das für deinen nächsten roten Tag.'
POSTS[17] = dict(
    format='Schritt-für-Schritt-Anleitung',
    thema='So kaufe ich heute: 4 grobe Schritte, der Kurs von heute entscheidet keinen (Sparplan statt Timing, Panikverkauf Ende 2024)',
    slides=lambda: [
        _h('Ende 2024: <em>0\u00a0Bitcoin</em> übrig. Alles in Panik verkauft.',
           sub='Heute kaufe ich nach 4 festen Schritten. Der Kurs von heute entscheidet keinen davon.',
           cue='Was die Panik entschieden hat'),
        _pr(big='100 %', big_sub='meiner Bitcoin hab ich Ende 2024 in Panik verkauft. Entschieden hat das Gefühl des Moments.',
            cue='Schritt 1 kommt vor jedem Kauf'),
    ] + [_pt(i + 1, h, t, cue=c) for i, (h, t, c) in enumerate(_S17)] + [
        _m(_M17, cta=_MC17),
        _c(_CTA17)],
    alt=['Schritt-für-Schritt-Anleitung: Ende 2024: 0 Bitcoin übrig. Alles in Panik verkauft. Heute kaufe ich nach 4 festen Schritten, der Kurs von heute entscheidet keinen davon',
         'Beleg: 100 Prozent meiner Bitcoin hab ich Ende 2024 in Panik verkauft. Entschieden hat das Gefühl des Moments'] +
        ['Schritt %d: %s. %s' % (i + 1, h, t) for i, (h, t, c) in enumerate(_S17)] +
        ['Merkzettel: ' + '; '.join(_M17) + '. ' + _MC17, _CTA17],
    caption=('Mein teuerster Kaufberater war mein eigenes Bauchgefühl.\n\n'
             'Ich weiß, wie es dir geht. Der Bitcoin-Kurs springt, jeden Tag kommt eine neue Schlagzeile. Und du fragst dich: Jetzt kaufen oder lieber warten?\n\n'
             'Mir ging es genauso. Ende 2024 hab ich alle meine Bitcoin in Panik verkauft. Davor hab ich lange nach Bestätigung durch andere gesucht. Einen eigenen Plan hatte ich keinen.\n\n'
             'Das habe ich herausgefunden: Die Frage nach dem richtigen Moment führt dich ins Bauchgefühl. '
             'Darum hab ich Schritt für Schritt selbst verstanden, was ich kaufe. Daraus wurde ein einfaches, langfristiges System. Grob sieht es so aus:\n\n'
             '1. Erst verstehen, dann kaufen\n'
             '– Ich kaufe nur, was ich in zwei Sätzen erklären kann.\n'
             '– Ein Ja von anderen ersetzt das eigene Verstehen nie.\n\n'
             '2. Fester Betrag, fester Tag\n'
             '– Wie viel und wann, lege ich vorher fest.\n'
             '– Beim Kauf schaue ich auf den Kalender, statt auf den Kurs.\n\n'
             '3. Die Regel steht vor dem Kursrutsch\n'
             '– Was ich bei starkem Minus tue, schreibe ich vorher auf.\n'
             '– Am roten Tag lese ich nur ab. Ende 2024 hatte ich keine solche Regel.\n\n'
             '4. Jahre statt Wochen\n'
             '– Mein System ist langfristig gebaut.\n'
             '– Heute bringt es mir jedes Jahr einen fünfstelligen Gewinn. Meine Zahl, kein Versprechen für dich.\n\n'
             'Dein Merkzettel:\n' + ''.join('– %s\n' % x for x in _M17) + '\n'
             'Das sind die groben Schritte. Wie ich Betrag, Kauf und Wallet im Detail aufsetze, zeige ich im Training.\n\n'
             'Keine Kursprognose, keine Coin-Empfehlung. Für jeden Krypto-Anfänger, der Bitcoin kaufen will, ohne nach Gefühl zu handeln, '
             'und sein Geld auf Börse und Wallet vor Betrug schützen möchte.\n\n'
             + _CTA17 + '\n\n' + _HT7))



# Beitrag 18 (Lauf vom 29.12.2026): FAQ beantworten, Bin ich als absoluter Anfänger richtig?
_CTA18 = 'Das kostenlose Training findest du im Link in meiner Bio.'
_S18 = [
    ('Du brauchst kein Vorwissen.',
     'Jeder fängt bei null an. Ich auch. Mein Wendepunkt kam, als ich Schritt für Schritt selbst verstanden hab, was ich da kaufe.',
     'Was mich stattdessen Geld gekostet hat'),
    ('Du brauchst kein Ja von anderen.',
     'Lange hab ich nach Bestätigung durch andere gesucht. Ein fremdes Ja hat mir nie gesagt, was ich da eigentlich kaufe.',
     'Der Kontakt, vor dem Anfänger sich hüten sollten'),
    ('Du brauchst keinen Helfer, der dich anschreibt.',
     'Ein Betrüger auf Instagram wollte vor der Auszahlung eine „Netzwerkgebühr“. Ich hab gezahlt. Die Auszahlung kam nie.',
     'Was du als Anfänger wirklich brauchst'),
    ('Du brauchst eine Frage vor jedem Schritt.',
     'Kann ich erklären, was ich hier tue? Ja: weiter. Nein: erst verstehen, dann handeln. Aus dieser Frage wurde mein einfaches, langfristiges System.',
     'Dein Merkzettel'),
]
_M18 = ['Null Vorwissen ist der normale Start', 'Ein fremdes Ja ersetzt kein eigenes Verstehen',
        'Wer vor der Auszahlung Geld will, zahlt nie aus', 'Vor jedem Schritt: Kann ich erklären, was ich tue?']
_MC18 = 'Speichere dir das für deinen ersten Kauf.'
POSTS[18] = dict(
    format='FAQ beantworten',
    thema='Bin ich als absoluter Anfänger richtig? Null Vorwissen kostete mich nie Geld, geliehenes Wissen 5.000 $ (Influencer-Coin, Bestätigungssuche, Netzwerkgebühr)',
    slides=lambda: [
        _h('Null Vorwissen hat mich nie Geld gekostet. Geliehenes Wissen schon: <em>5.000\u00a0$</em>.',
           sub='Meine Antwort auf die Frage: „Bin ich als absoluter Anfänger richtig?“', label='HÄUFIGE FRAGE',
           cue='Wohin die 5.000 $ gingen'),
        _pr(big='5.000 $', big_sub='in einen Influencer-Coin. Mein einziger Kaufgrund: ein bekanntes Gesicht. Verstanden hatte ich ihn nie.',
            cue='Warum du als Anfänger kein Vorwissen brauchst'),
    ] + [_pt(i + 1, h, t, cue=c) for i, (h, t, c) in enumerate(_S18)] + [
        _m(_M18, cta=_MC18),
        _c(_CTA18)],
    alt=['FAQ, häufige Frage: Null Vorwissen hat mich nie Geld gekostet. Geliehenes Wissen schon: 5.000 Dollar. Meine Antwort auf die Frage: Bin ich als absoluter Anfänger richtig?',
         'Beleg: 5.000 Dollar in einen Influencer-Coin. Mein einziger Kaufgrund war ein bekanntes Gesicht. Verstanden hatte ich ihn nie'] +
        ['Punkt %d: %s %s' % (i + 1, h, t) for i, (h, t, c) in enumerate(_S18)] +
        ['Merkzettel: ' + '; '.join(_M18) + '. ' + _MC18, _CTA18],
    caption=('„Bin ich als absoluter Anfänger überhaupt richtig?“ Ja. Genau so hab ich auch angefangen.\n\n'
             'Diese Frage bekomme ich oft. Meist von Leuten, die unsicher sind, weil sie bei Krypto, Bitcoin, Wallet und Börse bei null stehen.\n\n'
             'Ich weiß, wie es dir geht. Alle reden, als wüssten sie Bescheid. Und du denkst, du bist zu spät oder zu unwissend.\n\n'
             'Mir ging es genauso. Teuer wurde es bei mir aus einem anderen Grund:\n'
             '– 5.000 $ in einen Influencer-Coin. Mein einziger Kaufgrund war ein bekanntes Gesicht.\n'
             '– Lange hab ich nach Bestätigung durch andere gesucht, statt selbst zu verstehen.\n'
             '– Ein Betrüger auf Instagram wollte vor der Auszahlung eine „Netzwerkgebühr“. Ich hab gezahlt. Die Auszahlung kam nie.\n\n'
             'Null Vorwissen hat mich keinen Cent gekostet. Geliehenes Wissen schon.\n\n'
             'Das habe ich herausgefunden:\n'
             '– Du brauchst kein Vorwissen. Jeder fängt bei null an.\n'
             '– Du brauchst kein Ja von anderen. Ein fremdes Ja sagt dir nie, was du kaufst.\n'
             '– Du brauchst keinen Helfer, der dich anschreibt. Wer vor der Auszahlung Geld will, zahlt nie aus.\n'
             '– Du brauchst eine Frage vor jedem Schritt: Kann ich erklären, was ich hier tue?\n\n'
             'Aus dieser Frage wurde Schritt für Schritt mein einfaches, langfristiges System. Heute bringt es mir jedes Jahr einen fünfstelligen Krypto-Gewinn. Meine Zahl, kein Versprechen für dich.\n\n'
             'Dein Merkzettel:\n' + ''.join('– %s\n' % x for x in _M18) + '\n'
             'Ich bin kein Genie. Wenn ich das nach 70.000 $ Verlust geschafft habe, schaffst du den sicheren Einstieg auch.\n\n'
             'Welche drei Fehlgriffe Anfänger am meisten Geld kosten, zeige ich im Training.\n\n'
             'Keine Coin-Empfehlung, keine Anbieter-Empfehlung, keine Kursprognose. Für jeden Krypto-Anfänger, der Bitcoin kaufen und sich vor Betrug schützen will.\n\n'
             + _CTA18 + '\n\n' + _HT7))


# Beitrag 19 (Lauf vom 30.12.2026): Aufzählung, 4 Warnsignale vor jedem Coin (CoinGecko: 53 % gescheitert)
_CTA19 = 'Speichere dir das, bevor du deinen nächsten Coin kaufst.'
_SRC19 = 'CoinGecko, How Many Cryptocurrencies Have Failed?, Stand 17.04.2026'
_S19 = [
    ('Ein bekanntes Gesicht ist der Kaufgrund.',
     'Ein Influencer zeigte seinen Coin. Ich kaufte für 5.000 $. Was ich da gekauft hatte, hab ich nie verstanden. Das Geld war weg.',
     'Warnsignal 2 sitzt in der Gruppe'),
    ('Das Team bleibt unsichtbar.',
     'Ich war Admin in der Telegram-Gruppe eines Coin-Projekts. Auf meine Fragen nach dem Entwicklerteam kam nie eine Antwort.',
     'Warnsignal 3 fühlt sich gut an'),
    ('Der Kauf macht Herzklopfen.',
     'Mein Memecoin war aufregend. Was dahintersteckte, wusste ich kaum. Am Ende stand ein Verlust.',
     'Warnsignal 4 ist dein Test in 10 Sekunden'),
    ('Du kannst ihn keinem in zwei Sätzen erklären.',
     'Das ist heute meine feste Grenze. Kein Erklären, kein Kauf. An dieser Frage wäre jeder meiner drei Coins oben gescheitert.',
     'Dein Merkzettel'),
]
_M19 = ['Ein Gesicht ist kein Kaufgrund', 'Kein bekanntes Team, kein Kauf',
        'Herzklopfen beim Kauf ist ein Warnsignal', 'In zwei Sätzen erklären oder Finger weg']
POSTS[19] = dict(
    format='Aufzählung',
    thema='4 Warnsignale vor jedem Coin: 53 % aller Coins gescheitert (CoinGecko), 5.000 $ Influencer-Coin, Team ohne Antwort, Memecoin (Bitcoin gegen Altcoins)',
    slides=lambda: [
        _h('<em>53 %</em> aller Coins sind gescheitert. Ich hab 5.000\u00a0$ auf einen gesetzt.',
           sub='4 Warnsignale, die ich heute vor jedem Coin prüfe.', label='AUFZÄHLUNG',
           cue='Die Zahl hinter den 53 %'),
        _pr(big='13,4 Mio.', big_sub='von über 25,2 Mio. gelisteten Coins werden seit Mitte 2021 nie mehr gehandelt.',
            source=_SRC19, cue='Warnsignal 1 hat mich 5.000 $ gekostet'),
    ] + [_pt(i + 1, h, t, cue=c) for i, (h, t, c) in enumerate(_S19)] + [
        _m(_M19, head='4 Warnsignale'),
        _c(_CTA19)],
    alt=['Aufzählung: 53 Prozent aller Coins sind gescheitert. Ich hab 5.000 Dollar auf einen gesetzt. 4 Warnsignale, die ich heute vor jedem Coin prüfe',
         'Beleg: 13,4 Millionen von über 25,2 Millionen gelisteten Coins werden seit Mitte 2021 nie mehr gehandelt. Quelle: CoinGecko, Stand 17.04.2026'] +
        ['Warnsignal %d: %s %s' % (i + 1, h, t) for i, (h, t, c) in enumerate(_S19)] +
        ['Merkzettel, 4 Warnsignale: ' + '; '.join(_M19), _CTA19],
    caption=('Mehr als jeder zweite Coin wird heute von keinem mehr gehandelt.\n\n'
             'CoinGecko hat nachgezählt: Von über 25,2 Mio. Coins, die seit Juli 2021 gelistet wurden, sind 13,4 Mio. gescheitert. '
             'Das sind 53,2 % (Quelle: CoinGecko, How Many Cryptocurrencies Have Failed?, Stand 17.04.2026).\n\n'
             'Ich weiß, wie es dir geht. Ein neuer Coin, alle reden darüber, und du willst früh dabei sein.\n\n'
             'Mir ging es genauso. Diese 4 Warnsignale hatte ich bei meinen eigenen Käufen vor mir:\n\n'
             '1. Ein bekanntes Gesicht ist der Kaufgrund\n'
             '– Ein Influencer zeigte seinen Coin. Ich kaufte für 5.000 $. Verstanden hab ich ihn nie. Das Geld war weg.\n\n'
             '2. Das Team bleibt unsichtbar\n'
             '– Als Admin in der Telegram-Gruppe eines Coin-Projekts fragte ich nach dem Entwicklerteam. Eine Antwort kam nie.\n\n'
             '3. Der Kauf macht Herzklopfen\n'
             '– Mein Memecoin war aufregend. Was dahintersteckte, wusste ich kaum. Am Ende stand ein Verlust.\n\n'
             '4. Du kannst ihn keinem in zwei Sätzen erklären\n'
             '– Das ist heute meine feste Grenze. Kein Erklären, kein Kauf.\n\n'
             'Das habe ich herausgefunden: Langweilig kaufen schützt dein Geld besser als jede heiße Empfehlung.\n\n'
             'Dein Merkzettel:\n' + ''.join('– %s\n' % x for x in _M19) + '\n'
             'Keine Coin-Empfehlung, keine Kursprognose. Für jeden Krypto-Anfänger, der Bitcoin oder einen anderen Coin an einer Börse kaufen will und sich vor Betrug und Fehlgriffen schützen will.\n\n'
             'Wie viele Coins hast du schon gekauft, die du keinem erklären konntest? Schreib die Zahl in die Kommentare.\n\n'
             + _CTA19 + '\n\n' + _HT7))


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


# ---------------- Beitrag 20: Statement-Karussell (31.12.2026 angelegt, Veröffentlichung 07.01.2027)
from gen import s_chat
_CTA20 = 'Schick das jemandem, der in Krypto-Gruppen unterwegs ist.'
_CAP20 = 'Zitat des falschen Supports aus Lenas Chat'
_Q20 = [
    ('Satz 1: Der Screenshot', '„Schicken Sie mir einen Screenshot … damit ich sehen kann.“',
     'Ein Screenshot zeigt einem Fremden, was in deiner Wallet liegt und welche App du nutzt.',
     'Satz 2 setzt dich unter Druck'),
    ('Satz 2: Der Zeitdruck', '„Die Münze steigt jetzt, also ist es zu Ihrem eigenen Vorteil …“',
     'Gewinn plus Eile. Wer drängt, will, dass du handelst, bevor du nachdenkst.',
     'Satz 3 klingt nach Schutz'),
    ('Satz 3: Die fremde App', '„… damit ich Ihnen unsere Dapp senden kann, um die Wallet vor unbekannten internen Hacks zu schützen.“',
     'Eine App von einem Fremden, die deine Wallet schützen soll, ist das stärkste Warnsignal.',
     'Und jetzt die milde Seite'),
]
_M20 = ['Frag öffentlich, antworte privat keinem', 'Kein Screenshot deiner Wallet an Fremde',
        '„Jetzt sofort“ heißt: erst recht warten', 'Keine App und kein Link von einem Helfer',
        'Echter Support schreibt dir nie zuerst']
POSTS[20] = dict(
    format='Statement-Karussell',
    thema='Frag in einer Krypto-Gruppe nie öffentlich nach Hilfe: Lena, rund 1.000 € aus zwei Wallets, 3 Sätze des falschen Supports (falscher Support)',
    slides=lambda: [
        s_hook('Frag in einer Krypto-Gruppe <em>nie</em> öffentlich nach Hilfe.',
               sub='Lena (Name geändert) tat es. Danach fehlten rund 1.000\u00a0€.', label='STATEMENT',
               cue='Was dann passierte'),
        s_proof(head='Lena (Name geändert), aus meiner Community', big='1.000 €',
                big_sub='rund, in wenigen Wochen, aus zwei Wallets. Begonnen hat es mit ihrer Bitte um Hilfe in einer Krypto-Gruppe. Gemeldet hat sich ein „Community Support“.',
                cue='Der Satz, an dem du es zuerst erkennst'),
    ] + [s_chat([('er', q)], tag=t, note=n, cue=c, caption=_CAP20) for (t, q, n, c) in _Q20] + [
        s_point('', 'Fragen darfst du. Nur anders.',
                'Lange hab ich selbst bei anderen nach Bestätigung gesucht. Fragen ist menschlich. Frag ohne Beträge, ohne Screenshot, ohne Wallet-Details. Und antworte keinem, der dich danach privat anschreibt.',
                cue='Dein Merkzettel'),
        s_memo(_M20),
        s_cta(_CTA20)],
    alt=['Statement: Frag in einer Krypto-Gruppe nie öffentlich nach Hilfe. Lena, Name geändert, tat es. Danach fehlten rund 1.000 Euro',
         'Beleg: Lena, Name geändert, aus meiner Community. Rund 1.000 Euro in wenigen Wochen aus zwei Wallets. Begonnen hat es mit ihrer Bitte um Hilfe in einer Krypto-Gruppe, gemeldet hat sich ein Community Support'] +
        ['%s. Chatblase des falschen Supports: %s %s' % (t, q, n) for (t, q, n, c) in _Q20] +
        ['Fragen darfst du, nur anders: ohne Beträge, ohne Screenshot, ohne Wallet-Details, und keinem antworten, der dich danach privat anschreibt',
         'Merkzettel: ' + '; '.join(_M20), _CTA20],
    caption=('Rund 1.000 € in wenigen Wochen. Begonnen hat es mit einer einzigen Frage.\n\n'
             'Meine These: Frag in einer Krypto-Gruppe nie öffentlich nach Hilfe mit deiner Wallet.\n\n'
             'Ich weiß, wie es dir geht. Du steckst fest, die Börse oder die Wallet macht etwas Seltsames, und in der Gruppe sind doch so viele, die sich auskennen.\n\n'
             'Lena (Name geändert) aus meiner Community hat genau das getan. Sie ist anonym und mit ihrer Zustimmung hier.\n'
             '– Sie bat in einer Krypto-Gruppe um Hilfe.\n'
             '– Ein „Community Support“ meldete sich bei ihr.\n'
             '– Sie folgte seinen Anweisungen. Währenddessen wurde ihre Wallet leergeräumt.\n'
             '– In wenigen Wochen fehlten rund 1.000 € aus zwei Wallets.\n\n'
             'Drei Sätze aus ihrem Chat, an denen du den falschen Support erkennst:\n'
             '1. „Schicken Sie mir einen Screenshot … damit ich sehen kann.“ Ein Screenshot zeigt einem Fremden, was in deiner Wallet liegt.\n'
             '2. „Die Münze steigt jetzt, also ist es zu Ihrem eigenen Vorteil …“ Gewinn plus Eile, damit du handelst, bevor du nachdenkst.\n'
             '3. „… damit ich Ihnen unsere Dapp senden kann, um die Wallet vor unbekannten internen Hacks zu schützen.“ Eine fremde App zum Schutz ist das stärkste Warnsignal.\n\n'
             'Auch dieser Satz fiel im Chat: „Sie werden sicherlich Ihr gesamtes Geld zurückbekommen.“\n\n'
             'Lena hat den „Support“ blockiert und sich Hilfe vor Ort gesucht.\n\n'
             'Die milde Seite: Fragen darfst du. Lange hab ich selbst bei anderen nach Bestätigung gesucht. Frag ohne Beträge, ohne Screenshot, ohne Wallet-Details. Und antworte keinem, der dich danach privat anschreibt.\n\n'
             'Dein Merkzettel:\n' + ''.join('– %s\n' % x for x in _M20) + '\n'
             'Keine Coin-Empfehlung, keine Anbieter-Empfehlung. Für jeden Krypto-Anfänger, der in Gruppen zu Bitcoin, Wallet und Börse unterwegs ist und sich vor Betrug schützen will.\n\n'
             'Hat dich nach einer Frage in einer Gruppe schon mal ein „Support“ privat angeschrieben? Schreib Ja oder Nein in die Kommentare.\n\n'
             + _CTA20 + '\n\n' + _HT7))


# ---------------- Beitrag 21: Gegenüberstellung (01.01.2027 angelegt, Veröffentlichung 08.01.2027)
_CTA21 = 'Speichere dir das, bevor du zum ersten Mal mit Krypto bezahlst.'
_SRC21 = 'BTC Map, Global Metrics, Stand 31.08.2026; Mastercard, „Was ist eine Krypto-Karte?“, 13.04.2026'
_L21 = ['Mit Bitcoin kannst du nirgends bezahlen.',
        'Eine Krypto-Karte zahlt an der Kasse in Bitcoin.',
        'Mit Krypto zu bezahlen kostet nichts extra.',
        'Krypto im Alltag gibt es nur im Internet.']
_R21 = ['BTC Map zeigt 26.914 Geschäfte mit Bitcoin.',
        'Die Karte verkauft deine Krypto. Die Kasse bekommt Euro.',
        'Beim Verkauf zahlst du oft einen Aufschlag, den Spread.',
        'In Venezuela, wo ich lebe, ist Krypto Alltag.']
POSTS[21] = dict(
    format='Gegenüberstellung',
    thema='Vorurteil – Was stimmt: Bezahlen mit Bitcoin, 26.914 Geschäfte auf BTC Map, Krypto-Karte verkauft bei jedem Einkauf (Bezahlen im Alltag)',
    slides=lambda: [_vs_mit_quelle('Was viele denken', _L21, 'Was stimmt', _R21,
                                   title='<em>26.914</em> Geschäfte nehmen Bitcoin. Mit der Krypto-Karte verkaufst du bei jedem Einkauf.',
                                   cta=_CTA21, label='BEZAHLEN', source=_SRC21)],
    alt=['Gegenüberstellung: 26.914 Geschäfte nehmen Bitcoin. Mit der Krypto-Karte verkaufst du bei jedem Einkauf. '
         'Was viele denken: Mit Bitcoin kannst du nirgends bezahlen; eine Krypto-Karte zahlt an der Kasse in Bitcoin; '
         'mit Krypto zu bezahlen kostet nichts extra; Krypto im Alltag gibt es nur im Internet. '
         'Was stimmt: BTC Map zeigt 26.914 Geschäfte mit Bitcoin; die Karte verkauft deine Krypto, die Kasse bekommt Euro; '
         'beim Verkauf zahlst du oft einen Aufschlag, den Spread; in Venezuela, wo ich lebe, ist Krypto Alltag. '
         + _CTA21 + ' Quelle: BTC Map, Stand 31.08.2026, und Mastercard, 13.04.2026.'],
    caption=('Bezahlen mit Bitcoin gibt es in zwei Wegen. Nur bei einem kommt an der Kasse Bitcoin an.\n\n'
             'Ich lebe in Venezuela. Hier ist Krypto Alltag. Ein Satz hält sich trotzdem: „Damit kann man doch nirgends bezahlen.“\n\n'
             'Was viele denken – und was stimmt:\n'
             '– „Mit Bitcoin kannst du nirgends bezahlen.“ BTC Map, eine offene Karte, zeigt 26.914 Geschäfte weltweit, die Bitcoin nehmen (Quelle: BTC Map, Global Metrics, Stand 31.08.2026).\n'
             '– „Eine Krypto-Karte zahlt in Bitcoin.“ Die Karte verkauft deine Krypto in Sekunden. Das Geschäft bekommt ganz normal Euro und merkt davon nichts (Quelle: Mastercard, „Was ist eine Krypto-Karte?“, 13.04.2026).\n'
             '– „Bezahlen mit Krypto kostet nichts extra.“ Bei jedem Einkauf mit der Karte wird verkauft. Dabei zahlst du oft einen Aufschlag auf den Kurs, den Spread. Laut Mastercard kann das wie versteckte Kosten wirken (gleiche Quelle).\n'
             '– „Krypto im Alltag gibt es nur im Internet.“ In Venezuela ist das längst anders.\n\n'
             'Heißt für dich: Bei Geschäften auf der BTC Map bezahlst du mit Bitcoin selbst. Mit einer Krypto-Karte zahlst du überall, wo Kartenzahlung geht, und verkaufst dabei jedes Mal.\n\n'
             'Keine Anbieter-Empfehlung, keine Coin-Empfehlung. Für jeden Krypto-Anfänger, der wissen will, was er mit Bitcoin aus Wallet oder Börse im Alltag anfangen kann.\n\n'
             'Hast du schon mal mit Bitcoin bezahlt? Schreib Ja oder Nein in die Kommentare.\n\n'
             + _CTA21 + '\n\n' + _HT7))


# ---------------- Beitrag 22: Nischenmythos entlarven (02.01.2027 angelegt, Veröffentlichung 09.01.2027)
_CTA22 = 'Schick das jemandem, der seine Bitcoin in einer eigenen Wallet hat.'
_SRC22 = 'ESMA, EBA und EIOPA, Factsheet „Crypto-Betrug“, 2025'
_M22 = ['Keine Geldwäsche-Regel will deine 12 Wörter',
        'Wer die 12 Wörter hat, hat dein Geld',
        'Ein Gesetz in der Nachricht ist ein Druckmittel',
        'Seriöse Firmen fragen nie nach Sicherheitscodes',
        'Im Zweifel: Chat zu, Anbieter über eigene Wege fragen']
POSTS[22] = dict(
    format='Nischenmythos entlarven',
    thema='Mythos: Wegen neuer Geldwäscheregeln musst du deine Wallet verifizieren (Elena, Markus, Leon, Sabine, falscher AML-Supporter, ESMA-Factsheet)',
    slides=lambda: [
        s_hook('„Neue Geldwäsche-Regeln: Verifiziere deine Wallet.“', label='MYTHOS',
               sub='4 Menschen aus meiner Community glaubten diesen Satz. Bei <em>allen 4</em> war danach das Geld weg.',
               cue='Was genau die vier erlebt haben'),
        s_proof(big='4 von 4', big_sub='Elena, Markus, Leon und Sabine (Namen geändert) gaben einem „AML-Supporter“ ihre Seed-Phrase. Danach war das Geld weg.',
                cue='Warum die Nachricht so echt klang'),
        s_point(1, 'Das Gesetz als Köder', 'AML heißt Kampf gegen Geldwäsche. Der „Supporter“ schrieb von neuen Regeln. Ein Gesetz im Rücken wirkt amtlich. Genau darum nutzen Betrüger es.',
                cue='Der 2. Punkt entscheidet alles'),
        s_point(2, 'Die 12 Wörter sind der Schlüssel', 'Die Seed-Phrase ist kein Ausweis. Sie ist der Schlüssel zu deiner Wallet. Wer sie kennt, kann dein Geld bewegen. Von überall.',
                source=_SRC22, cue='Der Satz der EU-Aufsicht dazu'),
        s_proof(quote='Seriöse Unternehmen fragen nie nach Ihren Passwörtern oder Sicherheitscodes per E-Mail, SMS oder Telefon.',
                quote_from='ESMA, EBA und EIOPA, Factsheet „Crypto-Betrug“, 2025',
                label='WAS STIMMT', cue='Dein Test in 5 Sekunden'),
        s_point('Ergebnis', 'Mein 5-Sekunden-Test',
                'Will jemand meine 12 Wörter? Dann ist es Betrug. Egal welcher Name, welches Logo, welches Gesetz. Ich antworte nie und schließe den Chat.',
                cue='Dein Merkzettel'),
        s_memo(_M22),
        s_cta(_CTA22)],
    alt=['Mythos: Neue Geldwäsche-Regeln, verifiziere deine Wallet. 4 Menschen aus meiner Community glaubten diesen Satz, bei allen 4 war danach das Geld weg',
         'Beleg: 4 von 4. Elena, Markus, Leon und Sabine, Namen geändert, gaben einem AML-Supporter ihre Seed-Phrase. Danach war das Geld weg',
         'Punkt 1, das Gesetz als Köder: AML heißt Kampf gegen Geldwäsche. Der Supporter schrieb von neuen Regeln. Ein Gesetz im Rücken wirkt amtlich, genau darum nutzen Betrüger es',
         'Punkt 2, die 12 Wörter sind der Schlüssel: Die Seed-Phrase ist kein Ausweis, sie ist der Schlüssel zu deiner Wallet. Wer sie kennt, kann dein Geld bewegen, von überall. Quelle: ESMA, EBA und EIOPA, Factsheet Crypto-Betrug, 2025',
         'Was stimmt: Seriöse Unternehmen fragen nie nach Ihren Passwörtern oder Sicherheitscodes per E-Mail, SMS oder Telefon. ESMA, EBA und EIOPA, Factsheet Crypto-Betrug, 2025',
         'Ergebnis, mein 5-Sekunden-Test: Will jemand meine 12 Wörter, dann ist es Betrug. Egal welcher Name, welches Logo, welches Gesetz. Ich antworte nie und schließe den Chat',
         'Merkzettel: ' + '; '.join(_M22),
         _CTA22],
    caption=('Keine Geldwäsche-Regel der Welt will deine 12 Wörter. Keine einzige. Nie.\n\n'
             'Der Mythos: Wegen neuer Geldwäsche-Regeln musst du deine Wallet aktualisieren und verifizieren.\n\n'
             'Vier Menschen aus meiner Community haben genau das gelesen. Elena, Markus, Leon und Sabine (Namen geändert). Ein angeblicher „AML-Supporter“ schrieb ihnen. AML heißt Kampf gegen Geldwäsche. Er verlangte ihre Seed-Phrase. Alle vier gaben sie heraus. Danach war das Geld weg.\n\n'
             'Warum das so gut funktioniert:\n'
             '– Ein Gesetz in der Nachricht wirkt amtlich. Wer will schon Ärger mit Geldwäsche-Regeln?\n'
             '– Die Seed-Phrase ist kein Ausweis. Sie ist der Schlüssel zu deiner Wallet. Laut EU-Aufsicht kann jeder, der Zugriff auf diese Informationen hat, die Kontrolle über deine Krypto übernehmen (Quelle: ESMA, EBA und EIOPA, Factsheet „Crypto-Betrug“, 2025).\n'
             '– Im selben Factsheet steht: „Seriöse Unternehmen fragen nie nach Ihren Passwörtern oder Sicherheitscodes per E-Mail, SMS oder Telefon.“\n\n'
             'Mein 5-Sekunden-Test: Will jemand meine 12 Wörter? Dann ist es Betrug. Egal welcher Name, welches Logo, welches Gesetz.\n\n'
             'Dein Merkzettel:\n' + ''.join('– %s\n' % x for x in _M22) + '\n'
             'Für jeden Krypto-Anfänger, der Bitcoin in einer eigenen Wallet statt auf der Börse hat und sich vor Betrug schützen will.\n\n'
             'Hat dir schon mal jemand geschrieben, deine Wallet müsse verifiziert werden? Schreib Ja oder Nein in die Kommentare.\n\n'
             + _CTA22 + '\n\n' + _HT7))
