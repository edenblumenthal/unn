# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from gen import *

HT = '#krypto #kryptowährung #kryptowährungen #bitcoindeutschland #bitcoinkaufen #bitcoinfüranfänger #kryptofüranfänger #kryptobetrug #anlagebetrug #onlinebetrug #betrugsmasche #kryptosicherheit #kryptowallet #finanzbildung #geldanlage #vermögensaufbau'

P = {}

# ---------------- Beitrag 1: Aufzählung
cta1 = 'Speichere dir das, bevor dir der nächste „Support“ schreibt.'
P[1] = dict(format='Aufzählung', thema='5 Sätze, nach denen das Geld weg war (Warnsignale aus eigenen Fällen und der Community)',
 slides=[
  s_hook('<em>5 Sätze.</em> Danach war das Geld weg. Den 1. hab ich selbst bezahlt.', sub='Aus meinen eigenen Verlusten und aus Fällen meiner Community.', cue='Satz 1 kam auf Instagram'),
  s_proof(head='Satz 1: die Gebühr vor dem Geld', quote='„Vor der Auszahlung fällt eine Netzwerkgebühr an.“', quote_from='Nachgestellt, so lief es bei mir. Ich hab gezahlt. Die Auszahlung kam nie.', cue='Satz 2 klingt nach Hilfe'),
  s_point(2, '„Schicken Sie mir einen Screenshot … damit ich sehen kann.“', 'Wörtlich an Lena (Name geändert). Ein falscher „Community Support“ aus einer Krypto-Gruppe. In wenigen Wochen waren rund 1.000 € aus zwei Wallets weg.', cue='Satz 3 beruft sich auf ein Gesetz'),
  s_point(3, '„Wegen neuer Geldwäscheregeln müssen Sie Ihre Wallet verifizieren.“', 'Sinngemäß so schrieb ein „AML-Supporter“ an Elena, Markus, Leon und Sabine (Namen geändert). Er wollte die Seed-Phrase. Alle vier gaben sie heraus. Danach war das Geld weg.', cue='Satz 4 kam bei mir am Telefon'),
  s_point(4, '„Ich brauche deine 12 Wörter zum Synchronisieren.“', 'Sinngemäß ein Anrufer in der Community eines Mining-Anbieters. Ich gab ihm zwölf ausgedachte Wörter. Er rastete aus.', cue='Satz 5 kommt nach dem Verlust'),
  s_point(5, '„Zahlung nur bei Erfolg.“', 'So warb eine angebliche Londoner Kanzlei bei Thomas (Name geändert), nach rund 40.000 $ Verlust. Die zweite Welle verspricht, das Geld zurückzuholen.', cue='Dein Merkzettel'),
  s_memo(['Eine Gebühr vor der Auszahlung', 'Ein „Support“, der sich selbst meldet', 'Ein Gesetz als Grund für deine Wörter', 'Jede Frage nach deinen 12 Wörtern', 'Hilfe gegen Geld nach dem Verlust'], head='5 Warnsignale'),
  s_cta(cta1)],
 alt=['Aufzählung: 5 Sätze. Danach war das Geld weg. Den ersten hab ich selbst bezahlt. Aus meinen eigenen Verlusten und aus Fällen meiner Community',
      'Satz 1, die Gebühr vor dem Geld: Vor der Auszahlung fällt eine Netzwerkgebühr an. Nachgestellt, so lief es bei mir. Ich hab gezahlt, die Auszahlung kam nie',
      'Satz 2: Schicken Sie mir einen Screenshot, damit ich sehen kann. Wörtlich an Lena, Name geändert, von einem falschen Community Support aus einer Krypto-Gruppe. In wenigen Wochen rund 1.000 Euro aus zwei Wallets weg',
      'Satz 3: Wegen neuer Geldwäscheregeln müssen Sie Ihre Wallet verifizieren. Sinngemäß von einem AML-Supporter an vier Menschen aus meiner Community, Namen geändert. Er wollte die Seed-Phrase, alle vier gaben sie heraus, danach war das Geld weg',
      'Satz 4: Ich brauche deine 12 Wörter zum Synchronisieren. Sinngemäß ein Anrufer in der Community eines Mining-Anbieters. Ich gab ihm zwölf ausgedachte Wörter, er rastete aus',
      'Satz 5: Zahlung nur bei Erfolg. So warb eine angebliche Londoner Kanzlei bei Thomas, Name geändert, nach rund 40.000 Dollar Verlust. Die zweite Welle verspricht, das Geld zurückzuholen',
      'Merkzettel, 5 Warnsignale: eine Gebühr vor der Auszahlung; ein Support, der sich selbst meldet; ein Gesetz als Grund für deine Wörter; jede Frage nach deinen 12 Wörtern; Hilfe gegen Geld nach dem Verlust',
      cta1],
 caption='''Kein Hacker. Nur ein Satz, im richtigen Moment.

Jeder dieser 5 Sätze klang harmlos. Nach jedem war Geld weg. Den ersten hab ich selbst bezahlt, die anderen stammen aus Fällen meiner Community (anonym und mit Zustimmung, Namen geändert).

1. „Vor der Auszahlung fällt eine Netzwerkgebühr an.“
– Ein Instagram-Kontakt wollte das von mir. Ich hab gezahlt. Die Auszahlung kam nie.

2. „Schicken Sie mir einen Screenshot … damit ich sehen kann.“
– Wörtlich an Lena. Sie bat in einer Krypto-Gruppe um Hilfe, ein falscher „Community Support“ meldete sich.
– In wenigen Wochen waren rund 1.000 € aus zwei Wallets weg.

3. „Wegen neuer Geldwäscheregeln müssen Sie Ihre Wallet verifizieren.“
– Sinngemäß so schrieb ein „AML-Supporter“ an Elena, Markus, Leon und Sabine.
– Er verlangte die Seed-Phrase. Alle vier gaben sie heraus. Danach war das Geld weg.

4. „Ich brauche deine 12 Wörter zum Synchronisieren.“
– Sinngemäß ein Anrufer in der Community eines Mining-Anbieters, bei mir.
– Ich gab ihm zwölf ausgedachte Wörter. Er rastete aus.

5. „Zahlung nur bei Erfolg.“
– So warb eine angebliche Londoner Kanzlei bei Thomas, nach rund 40.000 $ Verlust beim Online-Trading.
– Nach dem ersten Betrug kommt die zweite Welle. Sie verspricht, das Geld zurückzuholen.

Dein Merkzettel:
– Eine Gebühr vor der Auszahlung
– Ein „Support“, der sich selbst meldet
– Ein Gesetz als Grund für deine Wörter
– Jede Frage nach deinen 12 Wörtern
– Hilfe gegen Geld nach dem Verlust

Keine Anbieter-Empfehlung, keine Coin-Empfehlung. Für jeden Krypto-Anfänger, der in Gruppen unterwegs ist, eine Wallet hat oder an einer Börse Bitcoin kauft und sich vor Betrug schützen will.

Welchen der 5 Sätze hast du schon gehört? Schreib die Zahl in die Kommentare.

''' + cta1 + '\n\n' + HT)

# ---------------- Beitrag 2: Statement-Karussell
cta2 = 'Schick das jemandem, dem gerade jemand feste Renditen verspricht.'
src2 = 'EBA, EIOPA, ESMA, Factsheet zu Krypto-Betrug'
P[2] = dict(format='Statement-Karussell', thema='Feste Rendite ist gefährlicher als jeder Kurssturz (Cloud-Mining, Schneeballsystem)',
 slides=[
  s_hook('Eine <em>feste Rendite</em> ist gefährlicher als jeder Kurssturz.', sub='Mich hat sie 4.000 bis 5.000 $ gekostet.', cue='Die Rechnung dahinter'),
  s_proof(head='Rechenbeispiel: 1 % am Tag', big='37.800 €', big_sub='würden in einem Jahr aus 1.000 €, mit Zinseszins. Wer das wirklich kann, braucht dein Geld nie.', label='DIE RECHNUNG', cue='Warum das kein Markt schafft'),
  s_point(1, 'Ein Kurs schwankt. Eine feste Zahl nie.', 'Echte Märkte gehen rauf und runter. Wer dir jeden Monat dieselbe Zahl verspricht, rechnet mit etwas anderem als dem Markt.', cue='Hier wird es gefährlich'),
  s_point(2, 'Die ersten Auszahlungen kommen oft von Neuen.', 'Beim Schneeballsystem stammt das Geld für frühe Teilnehmer aus den Einzahlungen neuer. Bleiben die Neuen aus, verlieren die meisten ihr Geld.', source=src2, cue='So war es bei mir'),
  s_point(3, 'Mein Cloud-Mining hatte feste Renditen.', '4.000 bis 5.000 $ hab ich eingezahlt. Die feste Zahl hat mich beruhigt. Genau dafür war sie da.', cue='Und jetzt die gute Nachricht'),
  s_point(4, 'Schwankungen gehören dazu.', 'Ein roter Monat ist kein Betrug. Ich nehme heute lieber einen Kurs, der schwankt, als eine Zahl, die lügt. Keine Kursprognose, nur meine Regel.', cue='Dein Merkzettel'),
  s_memo(['Feste Rendite: Warnsignal, kein Vorteil', 'Zu gut, um wahr zu sein? Dann ist es das meist.', 'Frag: Woher kommt das Geld für meine Auszahlung?', 'Schwankung ist normal, eine Garantie nie']),
  s_cta(cta2)],
 alt=['Statement: Eine feste Rendite ist gefährlicher als jeder Kurssturz. Mich hat sie 4.000 bis 5.000 Dollar gekostet',
      'Die Rechnung, Rechenbeispiel 1 Prozent am Tag: Aus 1.000 Euro würden in einem Jahr mit Zinseszins rund 37.800 Euro. Wer das wirklich kann, braucht dein Geld nie',
      'Punkt 1: Ein Kurs schwankt, eine feste Zahl nie. Echte Märkte gehen rauf und runter. Wer jeden Monat dieselbe Zahl verspricht, rechnet mit etwas anderem als dem Markt',
      'Punkt 2: Die ersten Auszahlungen kommen oft von Neuen. Beim Schneeballsystem stammt das Geld für frühe Teilnehmer aus den Einzahlungen neuer. Quelle: EBA, EIOPA, ESMA, Factsheet zu Krypto-Betrug',
      'Punkt 3: Mein Cloud-Mining hatte feste Renditen. 4.000 bis 5.000 Dollar hab ich eingezahlt. Die feste Zahl hat mich beruhigt, genau dafür war sie da',
      'Punkt 4: Schwankungen gehören dazu. Ein roter Monat ist kein Betrug. Lieber ein Kurs, der schwankt, als eine Zahl, die lügt. Keine Kursprognose',
      'Merkzettel: feste Rendite ist ein Warnsignal, kein Vorteil; zu gut, um wahr zu sein, dann ist es das meist; frag, woher das Geld für deine Auszahlung kommt; Schwankung ist normal, eine Garantie nie',
      cta2],
 caption='''Der Kurssturz hat mir Angst gemacht. Die feste Zahl hat mich beruhigt. Teuer wurde die feste Zahl.

Meine These: Eine feste Rendite ist bei Krypto gefährlicher als jeder Kurssturz.

Die Rechnung (Rechenbeispiel, kein echtes Angebot):
– 1 % am Tag klingt klein.
– Mit Zinseszins würden aus 1.000 € in einem Jahr rund 37.800 €.
– Wer das wirklich könnte, bräuchte dein Geld nie.

Warum ich so denke:
– Ein Kurs schwankt. Eine feste Zahl nie. Wer dir jeden Monat dieselbe Zahl verspricht, rechnet mit etwas anderem als dem Markt.
– Beim Schneeballsystem kommt das Geld für frühe Teilnehmer aus den Einzahlungen neuer. Bleiben die Neuen aus, verlieren die meisten ihr Geld. Ein Angebot mit garantierter schneller und hoher Rendite nennen die EU-Aufsichtsbehörden ein Warnsignal (Quelle: EBA, EIOPA, ESMA, Factsheet zu Krypto-Betrug).
– Mein eigenes Cloud-Mining hatte feste Renditen. 4.000 bis 5.000 $ hab ich eingezahlt. Die feste Zahl hat mich beruhigt. Genau dafür war sie da.

Die milde Seite: Schwankungen gehören zu Bitcoin dazu. Ein roter Monat ist kein Betrug. Ich nehme heute lieber einen Kurs, der schwankt, als eine Zahl, die lügt.

Dein Merkzettel:
– Feste Rendite: Warnsignal, kein Vorteil
– Zu gut, um wahr zu sein? Dann ist es das meist.
– Frag: Woher kommt das Geld für meine Auszahlung?
– Schwankung ist normal, eine Garantie nie

Keine Kursprognose, keine Coin-Empfehlung, keine Anbieter-Empfehlung. Für jeden Krypto-Anfänger, dem Cloud-Mining, Trading-Bots oder „sichere“ Monatsrenditen angeboten werden und der sich vor Betrug schützen will.

Hat dir schon mal jemand eine feste Rendite angeboten? Schreib Ja oder Nein in die Kommentare.

''' + cta2 + '\n\n' + HT)

# ---------------- Beitrag 3: Gegenüberstellung
cta3 = 'Schick das jemandem, der gerade mit Krypto anfängt.'
P[3] = dict(format='Gegenüberstellung', thema='Früher ich – Heute ich: Bestätigung bei anderen suchen statt selbst verstehen',
 slides=[
  s_vs('Früher ich', ['Ein bekanntes Gesicht war mein Ja. 5.000 $ weg.', 'Ich fragte andere, ob mein Kauf passt.', 'Die App sah echt aus. Also lud ich sie. 70.000 $ weg.', 'Ich kaufte, ohne es erklären zu können.'],
       'Heute ich', ['Ich frage: Wer verdient daran, wenn ich kaufe?', 'Ich frage mich selbst: Kann ich es in zwei Sätzen erklären?', 'Ich prüfe, wer die App gebaut hat, bevor ich lade.', 'Ohne zwei Sätze bleibt mein Geld liegen.'],
       title='Ein Gesicht kostete mich <em>5.000\u00a0$</em>. Das frage ich heute stattdessen.', cta=cta3)],
 alt=['Gegenüberstellung: Ein Gesicht kostete mich 5.000 Dollar. Das frage ich heute stattdessen. Früher ich: Ein bekanntes Gesicht war mein Ja, 5.000 Dollar weg; ich fragte andere, ob mein Kauf passt; die App sah echt aus, also lud ich sie, 70.000 Dollar weg; ich kaufte, ohne es erklären zu können. Heute ich: Ich frage, wer daran verdient, wenn ich kaufe; ich frage mich selbst, ob ich es in zwei Sätzen erklären kann; ich prüfe, wer die App gebaut hat, bevor ich lade; ohne zwei Sätze bleibt mein Geld liegen. ' + cta3],
 caption='''Lange hab ich bei anderen nach einem Ja gesucht. Heute frage ich zuerst mich selbst.

Ich weiß, wie es dir geht. Du willst mit Krypto anfangen und fragst erst mal rum. In der Gruppe, im Chat, bei dem, der so sicher klingt.

Mir ging es genauso:
– Ein bekanntes Gesicht hat einen Coin vorgestellt. Das war mein Ja. 5.000 $ weg.
– Ich hab lange andere gefragt, ob mein Kauf passt.
– Eine Wallet-App sah echt aus, also hab ich sie geladen. Sie war gefälscht. 70.000 $ weg.

Das habe ich herausgefunden: Ein Ja von anderen ersetzt kein eigenes Verstehen. Schritt für Schritt hab ich selbst verstanden, was ich kaufe. Heute frage ich zuerst mich:
– Wer verdient daran, wenn ich kaufe?
– Kann ich in zwei Sätzen erklären, was ich da kaufe?
– Wer hat die App gebaut, bevor ich sie lade?
– Ohne zwei Sätze bleibt mein Geld liegen.

Ich bin kein Genie. Wenn ich das nach 70.000 $ Verlust geschafft habe, schaffst du den sicheren Einstieg auch.

Keine Coin-Empfehlung, keine Anbieter-Empfehlung. Für jeden Krypto-Anfänger, der Bitcoin kaufen will und sich vor Betrug schützen möchte.

Hast du schon mal in einer Gruppe gefragt, ob dein Kauf passt? Schreib Ja oder Nein in die Kommentare.

''' + cta3 + '\n\n' + HT)

if __name__ == '__main__':
    ns = [int(a) for a in sys.argv[1:]] or sorted(P)
    for n in ns:
        p = P[n]
        assert len(p['alt']) == len(p['slides'])
        check_text('B%d thema' % n, p['thema'])
        check_text('B%d caption' % n, p['caption'])
        check_text('B%d alt' % n, ' '.join(p['alt']))
        build('beitrag-%d' % n, p['slides'])
        sheet('beitrag-%d' % n)
