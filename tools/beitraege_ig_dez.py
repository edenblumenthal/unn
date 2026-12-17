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

# ---------------- Beitrag 4: Nischenmythos entlarven (Lauf vom 17.12.2026)
cta4 = 'Speichere dir das für den nächsten roten Tag.'
src4 = 'Börse Express, Oktober 2025'
P[4] = dict(format='Nischenmythos entlarven', thema='Mythos: Fällt der Kurs, schützt Verkaufen dein Geld (Panikverkauf Ende 2024)',
 slides=[
  s_hook('„Kurs fällt? Verkaufen schützt dein Geld.“ Mit diesem Satz hab ich <em>alle meine Bitcoin</em> verkauft.', label='MYTHOS', sub='Ende 2024, in Panik. Die Zahl danach steht auf der nächsten Folie.', cue='Was danach passierte'),
  s_proof(big='126.000 $', big_sub='Über diesem Wert stand ein Bitcoin im Oktober 2025. Meine hatte ich Ende 2024 alle verkauft.', source=src4, cue='Was mein Verkauf wirklich war'),
  s_point(1, 'Panik ist kein Plan.', 'Der Kurs fiel. Für so einen Tag hatte ich keine Regel. Also hat das Gefühl entschieden. Geschützt hat der Verkauf nur meine Nerven, für einen Abend.', cue='Dein Test in 5 Sekunden'),
  s_point(2, 'Der 5-Sekunden-Test', 'Sag den Grund für deinen Verkauf in einem Satz. Ohne das Wort „Kurs“. Schaffst du das nie, verkauft gerade die Angst.', cue='Wann Schutz wirklich entsteht'),
  s_point(3, 'Die Regel steht vor dem Kauf.', 'Wie viel Schwankung halte ich aus? Wie lange darf das Geld liegen? Das beantworte ich heute, bevor ich kaufe. Am roten Tag ist es dafür zu spät.', cue='Und wann Verkaufen richtig ist'),
  s_point(4, 'Verkaufen darf richtig sein.', 'Wenn deine Regel es sagt. Ein rotes Chartbild allein ist kein Grund. Keine Kursprognose, nur meine Regel.', cue='Dein Merkzettel'),
  s_memo(['Panik ist kein Plan', 'Test: der Grund in einem Satz, ohne das Wort „Kurs“', 'Die Regel steht vor dem Kauf', 'Nur Geld, das Jahre liegen kann']),
  s_cta(cta4)],
 alt=['Mythos: Kurs fällt, Verkaufen schützt dein Geld. Mit diesem Satz hab ich alle meine Bitcoin verkauft, Ende 2024, in Panik',
      'Beleg: 126.000 Dollar. Über diesem Wert stand ein Bitcoin im Oktober 2025. Meine hatte ich Ende 2024 alle verkauft. Quelle: Börse Express, Oktober 2025',
      'Punkt 1: Panik ist kein Plan. Der Kurs fiel, für so einen Tag hatte ich keine Regel, also hat das Gefühl entschieden',
      'Punkt 2, der 5-Sekunden-Test: Sag den Grund für deinen Verkauf in einem Satz, ohne das Wort Kurs. Schaffst du das nie, verkauft gerade die Angst',
      'Punkt 3: Die Regel steht vor dem Kauf. Wie viel Schwankung halte ich aus, wie lange darf das Geld liegen? Am roten Tag ist es dafür zu spät',
      'Punkt 4: Verkaufen darf richtig sein, wenn deine Regel es sagt. Ein rotes Chartbild allein ist kein Grund. Keine Kursprognose',
      'Merkzettel: Panik ist kein Plan; Test, der Grund in einem Satz ohne das Wort Kurs; die Regel steht vor dem Kauf; nur Geld, das Jahre liegen kann',
      cta4],
 caption='''Ich dachte, ich schütze mein Geld. Geschützt hab ich nur meine Nerven, für einen Abend.

Der Mythos: Fällt der Kurs, schützt Verkaufen dein Geld.

Was bei mir passierte:
– Ende 2024 fiel der Kurs. Ich hatte für so einen Tag keine Regel.
– Also hab ich alle meine Bitcoin verkauft. In Panik.
– Im Oktober 2025 stand ein Bitcoin über 126.000 $ (Quelle: Börse Express, Oktober 2025).

Die Auflösung:
1. Panik ist kein Plan. Am roten Tag entscheidet das Gefühl, wenn vorher nichts feststeht.
2. Der 5-Sekunden-Test: Sag den Grund für deinen Verkauf in einem Satz, ohne das Wort „Kurs“. Schaffst du das nie, verkauft gerade die Angst.
3. Die Regel steht vor dem Kauf. Wie viel Schwankung halte ich aus? Wie lange darf das Geld liegen? Das beantworte ich heute, bevor ich Bitcoin kaufe.
4. Verkaufen darf richtig sein, wenn deine Regel es sagt. Ein rotes Chartbild allein ist kein Grund.

Dein Merkzettel:
– Panik ist kein Plan
– Test: der Grund in einem Satz, ohne das Wort „Kurs“
– Die Regel steht vor dem Kauf
– Nur Geld, das Jahre liegen kann

Keine Kursprognose, keine Coin-Empfehlung. Für jeden Krypto-Anfänger, der Bitcoin an einer Börse kauft und an roten Tagen ruhig bleiben will.

Hast du schon mal in Panik verkauft? Schreib Ja oder Nein in die Kommentare.

''' + cta4 + '\n\n' + HT)

# ---------------- Beitrag 5: Erfolgsgeschichte
cta5 = 'Das kostenlose Training findest du im Link in meiner Bio.'
P[5] = dict(format='Erfolgsgeschichte', thema='Damals – Heute: fast 80.000 $ Verlust, heute ein einfaches System (Wendepunkt selbst verstehen)',
 slides=[
  s_hook('Fast <em>80.000 $</em> verloren. Heute steht bei mir jedes Jahr ein fünfstelliger Gewinn.', sub='Meine Zahl, kein Versprechen für dich. Dazwischen lag eine Entscheidung.', cue='Erst die Rechnung'),
  s_proof(head='Meine Rechnung', shot=['70.000 $ · gefälschte Wallet-App', '5.000 $ · Influencer-Coin', '4.000 bis 5.000 $ · Cloud-Mining mit festen Renditen'], cue='Was alle drei gemeinsam hatten'),
  s_point('Damals', 'Ich kaufte, was andere gut fanden.', 'Ein bekanntes Gesicht. Eine App, die echt aussah. Eine feste Zahl pro Monat. Verstanden hatte ich keins davon.', cue='Der Wendepunkt'),
  s_point('Wendepunkt', 'Ich hab angefangen, selbst zu verstehen.', 'Schritt für Schritt. Was kaufe ich da? Wer verdient daran? Wo liegt der Schlüssel? Daraus wurde ein einfaches, langfristiges System.', cue='Was daraus wurde'),
  s_point('Heute', 'Jedes Jahr ein fünfstelliger Gewinn.', 'Meine Zahl, kein Versprechen für dich. Dazu über 250 Kunden. Ich bin kein Genie. Wenn ich das nach 70.000 $ Verlust geschafft habe, schaffst du den sicheren Einstieg auch.', cue='Dein Merkzettel'),
  s_memo(['Ein bekanntes Gesicht ist kein Kaufgrund', 'Echt aussehen beweist nichts', 'Feste Rendite ist ein Warnsignal', 'Kaufen erst, wenn du es erklären kannst'], cta='Speichere dir das für deinen ersten Kauf.'),
  s_cta(cta5)],
 alt=['Erfolgsgeschichte: Fast 80.000 Dollar verloren. Heute steht bei mir jedes Jahr ein fünfstelliger Gewinn. Meine Zahl, kein Versprechen für dich',
      'Meine Rechnung: 70.000 Dollar an eine gefälschte Wallet-App, 5.000 Dollar in einen Influencer-Coin, 4.000 bis 5.000 Dollar in ein Cloud-Mining mit festen Renditen',
      'Damals: Ich kaufte, was andere gut fanden. Ein bekanntes Gesicht, eine App, die echt aussah, eine feste Zahl pro Monat. Verstanden hatte ich keins davon',
      'Wendepunkt: Ich hab angefangen, selbst zu verstehen. Was kaufe ich, wer verdient daran, wo liegt der Schlüssel. Daraus wurde ein einfaches, langfristiges System',
      'Heute: jedes Jahr ein fünfstelliger Gewinn, meine Zahl, kein Versprechen für dich. Dazu über 250 Kunden. Ich bin kein Genie, wenn ich das nach 70.000 Dollar Verlust geschafft habe, schaffst du den sicheren Einstieg auch',
      'Merkzettel: ein bekanntes Gesicht ist kein Kaufgrund; echt aussehen beweist nichts; feste Rendite ist ein Warnsignal; kaufen erst, wenn du es erklären kannst. Speichere dir das für deinen ersten Kauf',
      cta5],
 caption='''Mein Wendepunkt war kein Geheimtipp. Er war eine Frage: Was kaufe ich da eigentlich?

Ich weiß, wie es dir geht. Du willst mit Krypto anfangen, siehst überall Gewinne und hast Angst, an den Falschen zu geraten.

Mir ging es genauso. Meine Rechnung:
– 70.000 $ an eine gefälschte Wallet-App. Geladen hab ich sie, weil sie echt aussah.
– 5.000 $ in einen Influencer-Coin.
– 4.000 bis 5.000 $ in ein Cloud-Mining mit festen Renditen.

Damals hab ich gekauft, was andere gut fanden. Verstanden hatte ich keins davon.

Das habe ich herausgefunden: Schritt für Schritt selbst verstehen, was ich kaufe. Wer daran verdient. Wo der Schlüssel liegt. Daraus wurde ein einfaches, langfristiges System.

Heute steht bei mir jedes Jahr ein fünfstelliger Krypto-Gewinn. Meine Zahl, kein Versprechen für dich. Dazu über 250 Kunden.

Dein Merkzettel:
– Ein bekanntes Gesicht ist kein Kaufgrund
– Echt aussehen beweist nichts
– Feste Rendite ist ein Warnsignal
– Kaufen erst, wenn du es erklären kannst

Ich bin kein Genie. Wenn ich das nach 70.000 $ Verlust geschafft habe, schaffst du den sicheren Einstieg auch.

Keine Coin-Empfehlung, keine Anbieter-Empfehlung, keine Kursprognose. Für jeden Krypto-Anfänger, der Bitcoin kaufen und sich vor Betrug schützen will.

''' + cta5 + '\n\n' + HT)

# ---------------- Beitrag 6: Visueller Post (Bingo)
cta6 = 'Speichere dir das, bevor du ein Feld selbst ankreuzt.'
cells6 = ['Coin vom Influencer gekauft', 'Gebühr vor der Auszahlung gezahlt', 'App geladen, weil sie echt aussah',
          'Alles verkauft, als es rot wurde', 'Feste Rendite pro Monat geglaubt', 'Memecoin gekauft',
          'In der Gruppe nach einem Ja gefragt', 'Anrufer wollte die 12 Wörter', 'Fake-Account mit meinem Namen']
P[6] = dict(format='Visueller Post', thema='Krypto-Bingo: 9 Felder, die ich alle erlebt hab (fast 80.000 $)',
 slides=[s_bingo('Krypto-Bingo. Ich hatte alle 9 Felder. Preis: fast <em>80.000 $</em>.', cells6, cta=cta6)],
 alt=['Krypto-Bingo: Ich hatte alle 9 Felder, Preis fast 80.000 Dollar. Felder: ' + '; '.join(cells6) + '. ' + cta6],
 caption='''Neun Felder. Ich hab jedes einzelne erlebt.

Das Bingo der Krypto-Anfänger, aus meinen eigenen Jahren:
– Coin vom Influencer gekauft: 5.000 $ weg.
– Gebühr vor der Auszahlung gezahlt: Die Auszahlung kam nie.
– Wallet-App geladen, weil sie echt aussah: 70.000 $ weg.
– Alles verkauft, als es rot wurde: Ende 2024, in Panik.
– Feste Rendite pro Monat geglaubt: 4.000 bis 5.000 $ in ein Cloud-Mining.
– Memecoin gekauft: Geld weg.
– In der Gruppe nach einem Ja gefragt: lange Zeit mein Standard.
– Anrufer wollte die 12 Wörter: Er bekam zwölf ausgedachte.
– Fake-Account mit meinem Namen: In der Telegram-Gruppe eines Coin-Projekts schrieb er Mitglieder an.

Zusammen fast 80.000 $. Heute kreuze ich keins davon mehr an, weil ich vor jedem Schritt selbst verstehe, was ich tue.

Keine Coin-Empfehlung, keine Anbieter-Empfehlung. Für jeden Krypto-Anfänger, der Bitcoin kaufen will und sich vor Betrug schützen möchte.

Wie viele Felder hattest du schon? Schreib die Zahl in die Kommentare.

''' + cta6 + '\n\n' + HT)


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
