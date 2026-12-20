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

RESERVE = [
    dict(thema='Köder-Wallet mit öffentlicher Seed-Phrase', feld='Betrug', var='These', frei_ab='2027-01-02', verwendet=None,
         text='Wer eine Seed-Phrase verschenkt, verschenkt kein Geld.\n\nIn zwei fremden Wallets lag fünfstellig USDT. Ich zahlte jeweils rund 10 $ in TRX ein. Nach Minuten weg, mehrmals.\n\nGeschenktes Guthaben ist der Köder, die Gebühr die Beute.\n\nWürdest du in eine fremde Wallet einzahlen?'),
    dict(thema='Köder-Wallet mit öffentlicher Seed-Phrase', feld='Betrug', var='Story', frei_ab='2027-01-02', verwendet=None,
         text='Ein Kommentar unter meinem Video: „Hier die Seed-Phrase.“ Ich hab sie eingegeben.\n\nFünfstellig USDT, nur das TRX zum Abheben fehlte. Rund 10 $ rein. Minuten später leer.\n\nFremdes Guthaben hat immer einen fremden Besitzer.\n\nHast du so einen Kommentar schon mal gesehen?'),
    dict(thema='Rückhol-Betrug nach Verlust (Thomas)', feld='Betrug', var='These', frei_ab='2027-01-02', verwendet=None,
         text='Nach dem ersten Betrug kommt der zweite, als Hilfe verkleidet.\n\nThomas (Name geändert) verlor rund 40.000 $. Danach schrieben ihm eine Kanzlei, ein „BaFin Team“ und ein „Blockchain Support“.\n\nWer Geld zurückverspricht, will zuerst neues.\n\nKennst du jemanden, dem das passiert ist?'),
    dict(thema='Rückhol-Betrug nach Verlust (Thomas)', feld='Betrug', var='Story', frei_ab='2027-01-02', verwendet=None,
         text='2,08 BTC, angeblich ausgesetzt. Gefordert: Ausweis und Stromrechnung.\n\nDiese Mail bekam Thomas (Name geändert) nach rund 40.000 $ Verlust. Er schickte sie mir mit einem Wort: echt?\n\nWer dir unbekanntes Geld meldet, will dein bekanntes.\n\nWas hättest du ihm geantwortet?'),
    dict(thema='Geldentwertung in Venezuela', feld='Geldentwertung', var='These', frei_ab='2027-01-03', verwendet=None,
         text='Sparen in einer schwachen Währung ist langsames Verlieren.\n\nIn Venezuela lag die Inflation 2025 bei 475 % (Quelle: ORF). Die Preise stehen hier in Dollar.\n\nEine Währung, der keiner traut, verschwindet von den Preisschildern.\n\nIn welcher Währung würdest du sparen, wenn du hier lebtest?'),
    dict(thema='Geldentwertung in Venezuela', feld='Geldentwertung', var='Story', frei_ab='2027-01-03', verwendet=None,
         text='Preisschild in Dollar, Zahlung per Krypto übers Internet. Mein Alltag in Venezuela.\n\n475 % Inflation im Jahr 2025 (Quelle: ORF). Wer hier in Bolívar spart, sieht es schrumpfen.\n\nGeldentwertung merkt man zuerst beim Einkaufen.\n\nWie viel kostet bei dir heute ein Brot?'),
    dict(thema='Fake-Admin mit meinem Namen in Telegram', feld='Betrug', var='These', frei_ab='2027-01-03', verwendet=None,
         text='In jeder Krypto-Gruppe gibt es zwei Admins. Einer davon ist falsch.\n\nIn meiner Gruppe schrieb ein Fake-Account mit meinem Namen Mitglieder an. Geschätzt 4.000 bis 5.000 € weg.\n\nEchte Admins schreiben in die Gruppe, falsche ins Private.\n\nPrüfst du den Namen oder das Profil dahinter?'),
    dict(thema='Fake-Admin mit meinem Namen in Telegram', feld='Betrug', var='Story', frei_ab='2027-01-03', verwendet=None,
         text='Mein Name, mein Bild, ein anderer Account. Wallets leer.\n\nIch war Admin der Telegram-Gruppe eines Coin-Projekts. Ein Doppelgänger schrieb Mitglieder privat an. Auf meine Fragen nach dem Entwicklerteam: keine Antwort.\n\nEin bekannter Name im Chat beweist null.\n\nWas hättest du dem Doppelgänger geantwortet?'),
    dict(thema='AML-Verifizierung mit Seed-Phrase (Elena, Markus, Leon, Sabine)', feld='Betrug', var='These', frei_ab='2027-01-04', verwendet=None,
         text='Geldwäscheregeln verlangen nie deine 12 Wörter. Betrüger schon.\n\nEin „AML-Supporter“ wollte von vier Leuten aus meiner Community die Seed-Phrase. Alle vier gaben sie heraus. Danach war das Geld weg.\n\nWer verifizieren will, sollte nie Zugriff bekommen.\n\nWürdest du bei „neue Regeln“ zuerst nachfragen oder zuerst gehorchen?'),
    dict(thema='AML-Verifizierung mit Seed-Phrase (Elena, Markus, Leon, Sabine)', feld='Betrug', var='Story', frei_ab='2027-01-04', verwendet=None,
         text='Vier Nachrichten, ein Wortlaut. Vier Wallets leer.\n\nElena, Markus, Leon und Sabine (Namen geändert) sollten ihre Wallet wegen Geldwäsche verifizieren. Der „AML-Supporter“ wollte die Seed-Phrase. Sie gaben sie heraus.\n\nAmtliche Wörter machen aus einer Bitte einen Befehl.\n\nHättest du die Nachricht für echt gehalten?'),
    dict(thema='Memecoin-Verlust, heute langweiliges System', feld='Psychologie', var='Fall', frei_ab='2027-01-04', verwendet=None,
         text='Ein Memecoin, null Verständnis. Das Geld war weg.\n\nGekauft hab ich, ohne zu wissen, was ich kaufe. Heute kaufe ich nur nach vier festen Schritten. Jedes Jahr fünfstellig. Meine Zahl, kein Versprechen für dich.\n\nAufregung kostet, Wiederholung zahlt.\n\nWas hast du schon mal gekauft, ohne zu wissen, was es ist?'),
    dict(thema='Memecoin-Verlust, heute langweiliges System', feld='Psychologie', var='These', frei_ab='2027-01-04', verwendet=None,
         text='Wer beim Kaufen Herzklopfen hat, kauft zu teuer.\n\nMein Memecoin war aufregend. Das Geld war danach weg. Mein System heute ist langweilig: vier Schritte, immer gleich. Jedes Jahr fünfstellig, meine Zahl, kein Versprechen für dich.\n\nLangeweile ist beim Ersparten ein gutes Zeichen.\n\nKaufst du lieber aufregend oder langweilig?'),
    dict(thema='Influencer-Coins mit Rug Pull', feld='Betrug', var='Fall', frei_ab='2027-01-05', verwendet=None,
         text='5.000 $ für einen Coin aus dem Feed. Kurs danach: senkrecht runter.\n\nEin Influencer zeigte ihn, ich kaufte. Die Macher verkauften ihre Coins auf einmal. Zwei bis drei solcher Coins hab ich gekauft. Keiner überlebte.\n\nFollower sind keine Prüfung.\n\nWie viele Follower bräuchte jemand, damit du kaufst?'),
    dict(thema='Influencer-Coins mit Rug Pull', feld='Betrug', var='Story', frei_ab='2027-01-05', verwendet=None,
         text='Ich hab einem Gesicht vertraut. Kosten: 5.000 $.\n\nEs war ein Influencer-Coin. Eines Tages verkauften die Macher alles auf einmal. Der Kurs fiel senkrecht. Ich hielt den Rest.\n\nBekannte Gesichter senken die Vorsicht, nie das Risiko.\n\nWem aus deinem Feed würdest du Geld anvertrauen?'),
    dict(thema='Panikverkauf Ende 2024', feld='Psychologie', var='These', frei_ab='2027-01-05', verwendet=None,
         text='Der gefährlichste Verkäufer im Depot bist du selbst.\n\nEnde 2024 hab ich alle meine Bitcoin verkauft. In Panik. Kein Betrüger war daran beteiligt.\n\nEin Plan für rote Tage entsteht an grünen.\n\nHast du eine Regel für den Tag, an dem alles fällt?'),
    dict(thema='Panikverkauf Ende 2024', feld='Psychologie', var='Story', frei_ab='2027-01-05', verwendet=None,
         text='Ein Klick, alle Bitcoin weg. Gedrückt hab ich selbst.\n\nEnde 2024, Panik, Verkaufen. Heute kaufe ich nach festen Schritten und schaue seltener auf den Kurs.\n\nWer täglich auf den Kurs schaut, verkauft öfter.\n\nWie oft am Tag schaust du auf den Kurs?'),
    dict(thema='Selbstgebaute Token USDTS und USDCF', feld='Betrug', var='These', frei_ab='2027-01-06', verwendet=None,
         text='Der Kontostand in deiner Wallet ist eine Behauptung.\n\nEin Teilnehmer wollte an seine Coins. In der Wallet lagen USDTS und USDCF. Gelistet auf keiner Börse, Marktwert null.\n\nWas keiner kaufen kann, zählt in keiner Rechnung.\n\nPrüfst du, ob deine Coins irgendwo handelbar sind?'),
    dict(thema='Selbstgebaute Token USDTS und USDCF', feld='Betrug', var='Story', frei_ab='2027-01-06', verwendet=None,
         text='Zwei Dollar-Coins in der Wallet. Verkaufbar: keiner.\n\nIch hab einem Teilnehmer geholfen, der an seine Coins wollte. Ich hab gesucht und gesucht. USDTS und USDCF gab es auf keiner Börse.\n\nEin bekannter Name mit einem Buchstaben extra ist ein fremder Coin.\n\nHättest du das S am Ende bemerkt?'),
    dict(thema='Anrufer will Seed-Phrase zum Synchronisieren', feld='Sicherheit', var='Fall', frei_ab='2027-01-06', verwendet=None,
         text='Ein Anruf, eine Bitte, 12 Wörter. Alle 12 von mir erfunden.\n\nCommunity eines Mining-Anbieters. Der Anrufer wollte meine Seed-Phrase, um die Wallet zu „synchronisieren“. Ich las ihm ausgedachte Wörter vor. Er rastete aus.\n\nKeine Wallet der Welt synchronisiert sich per Telefon.\n\nWürdest du am Telefon auflegen oder mitspielen?'),
    dict(thema='Anrufer will Seed-Phrase zum Synchronisieren', feld='Sicherheit', var='These', frei_ab='2027-01-06', verwendet=None,
         text='Jeder, der deine Seed-Phrase hören will, ist ein Dieb.\n\nMich rief einer an, angeblich zum „Synchronisieren“. Er bekam zwölf ausgedachte Wörter und rastete aus.\n\nDie 12 Wörter gehören in keinen Anruf.\n\nGibt es für dich eine Ausnahme?'),
    dict(thema='Bestätigungssuche vor dem Kauf', feld='Psychologie', var='These', frei_ab='2027-01-07', verwendet=None,
         text='Ein Ja aus dem Internet kostet den Absender null Euro.\n\nLange hab ich vor Käufen andere gefragt. Ihr Ja hat sich sicher angefühlt. Das Risiko trug ich allein.\n\nZustimmung von Fremden ist gratis, weil sie nichts riskiert.\n\nWessen Meinung zählt bei dir vor einem Kauf?'),
    dict(thema='Bestätigungssuche vor dem Kauf', feld='Psychologie', var='Fall', frei_ab='2027-01-07', verwendet=None,
         text='Viele fremde Meinungen, null eigene. Heute: vier Schritte.\n\nLange hab ich Bestätigung gesucht. Erst als ich selbst verstand, was ich kaufe, kam Ruhe rein. Heute jedes Jahr fünfstellig. Meine Zahl, kein Versprechen für dich.\n\nEigene Gründe halten länger als fremde Zustimmung.\n\nKaufst du nach eigenen Gründen oder nach fremden?'),
    dict(thema='Mit Krypto bezahlen in Venezuela', feld='Einstieg', var='Fall', frei_ab='2027-01-07', verwendet=None,
         text='Preise in Dollar, Krypto im Alltag. Die Ladenkasse sieht davon null.\n\nIn Venezuela bezahle ich digital mit Krypto, übers Internet. Im Geschäft zahle ich damit nie sichtbar.\n\nWas unsichtbar läuft, hält man schnell für ungenutzt.\n\nWo würdest du als Erstes mit Krypto bezahlen?'),
    dict(thema='Mit Krypto bezahlen in Venezuela', feld='Einstieg', var='Story', frei_ab='2027-01-07', verwendet=None,
         text='Venezuela, Preise in Dollar. Mein Krypto geht online raus.\n\nHier ist Krypto Alltag. Ich bezahle damit digital, übers Internet. An der Kasse im Laden sieht man davon bei mir nie etwas.\n\nAlltag ist meistens leise.\n\nKennst du jemanden, der mit Krypto bezahlt?'),
    dict(thema='Vier Fragen vor dem Kauf', feld='Einstieg', var='Fall', frei_ab='2027-01-08', verwendet=None,
         text='Zwei Token, null Käufer. USDTS und USDCF hießen sie.\n\nEin Teilnehmer wollte an seine Coins. Auf keiner Börse waren sie handelbar.\n\nEine Frage hätte gereicht: Wo verkaufe ich das wieder?\n\nWer keinen Käufer findet, hält kein Geld.\n\nHast du schon mal einen Coin gekauft, den du nirgends verkaufen konntest?'),
    dict(thema='Vier Fragen vor dem Kauf', feld='Einstieg', var='These', frei_ab='2027-01-08', verwendet=None,
         text='Wer vor dem Kauf fragt, zahlt seltener danach.\n\nMeine 5.000 $ im Influencer-Coin: Wer die meisten Coins hielt, hab ich nie geprüft. Die Macher verkauften auf einmal.\n\nEine Frage kostet Sekunden, ein Rug Pull alles.\n\nWelche Frage stellst du vor jedem Kauf?'),
    dict(thema='Wie viel Geld zum Start', feld='Einstieg', var='Fall', frei_ab='2027-01-08', verwendet=None,
         text='Startbetrag egal, Verlust 70.000 $.\n\nDie Wallet-App sah echt aus. Den Anbieter gab es als Handy-App nie.\n\nDie Summe am Anfang entscheidet weniger als das Wissen dazu.\n\nWie viel hast du beim ersten Kauf eingesetzt?'),
    dict(thema='Wie viel Geld zum Start', feld='Einstieg', var='Story', frei_ab='2027-01-08', verwendet=None,
         text='Lange dachte ich, mehr Geld macht sicherer. 70.000 $ später wusste ich es besser.\n\nEine gefälschte Wallet-App, geladen, weil sie echt aussah.\n\nSicherheit kauft man mit Verstehen, mit Geld kaum.\n\nWas hat dich vor deinem ersten Kauf am meisten gebremst?'),
    dict(thema='Netzwerkgebühr beim Fake-Trader auf Instagram', feld='Betrug', var='Fall', frei_ab='2027-01-09', verwendet=None,
         text='Eine Solana-Adresse, zwei, drei Zahlungen, null Auszahlung.\n\nDer Fake-Account eines bekannten Traders verkaufte mir einen Trading-Bot. Jede Gebühr bekam eine neue Begründung.\n\nAuszahlungen, die Geld kosten, zahlen nie aus.\n\nHat dir schon mal jemand vor der Auszahlung eine Gebühr berechnet?'),
    dict(thema='Netzwerkgebühr beim Fake-Trader auf Instagram', feld='Betrug', var='These', frei_ab='2027-01-09', verwendet=None,
         text='Wer vor der Auszahlung kassiert, zahlt nie aus.\n\nMeine Begründungen damals: „Netzwerkschwankungen“, „Internetstörung“, „der Bot verlangt eine Gebühr“. Ich zahlte zwei-, dreimal.\n\nJede neue Ausrede ist eine neue Rechnung.\n\nBei welchem Satz wärst du raus gewesen?'),
    dict(thema='Cloud-Mining mit festen Renditen', feld='Betrug', var='Fall', frei_ab='2027-01-09', verwendet=None,
         text='4.000 bis 5.000 $ in Cloud-Mining. Versprochen war eine feste Rendite.\n\nWoher sie kommen sollte, hab ich nie gefragt.\n\nFeste Renditen passen zu Krypto wie Garantien zum Wetter.\n\nWie hoch war das beste Angebot, das man dir je gemacht hat?'),
    dict(thema='Cloud-Mining mit festen Renditen', feld='Betrug', var='These', frei_ab='2027-01-09', verwendet=None,
         text='Feste Renditen in Krypto sind ein Verkaufsargument, kein Ertrag.\n\nIch hab 4.000 bis 5.000 $ in ein Cloud-Mining mit fester Rendite gesteckt. Gefragt hab ich nur nach der Zahl.\n\nWer die Rendite festlegt, legt auch den Verlust fest.\n\nWürdest du auf eine feste Monatsrendite vertrauen?'),
    dict(thema='Verdoppeln gegen Einsendung mit falschen Promis', feld='Betrug', var='Fall', frei_ab='2027-01-10', verwendet=None,
         text='Coins einschicken, doppelt zurück. So beschreiben EU-Aufseher eine eigene Masche.\n\nEBA, EIOPA und ESMA warnen in ihrem Merkblatt vor Werbegeschenken, die eingeschickte Krypto verdoppeln sollen. Oft mit falschen Promis.\n\nWer verdoppeln will, will nur deine erste Hälfte.\n\nWem in deiner Familie würdest du das zuerst zeigen?'),
    dict(thema='Verdoppeln gegen Einsendung mit falschen Promis', feld='Betrug', var='Story', frei_ab='2027-01-10', verwendet=None,
         text='Ein bekanntes Gesicht kostete mich Geld. Es war gefälscht.\n\nDer falsche Trader auf Instagram wollte vor der Auszahlung eine Gebühr. Ich zahlte zwei-, dreimal. Gekommen ist nichts.\n\nEin berühmter Name ersetzt keine Prüfung.\n\nHättest du einem bekannten Gesicht schneller vertraut?'),
    dict(thema='Wo liegen deine 12 Wörter', feld='Sicherheit', var='Fall', frei_ab='2027-01-10', verwendet=None,
         text='12 Wörter unter einem Video. Zwei Wallets standen mir offen.\n\nIch hab mich eingeloggt. Fünfstellig USDT, sichtbar für jeden mit den Wörtern.\n\nWer die 12 Wörter kennt, braucht kein Passwort mehr.\n\nWo hast du deine 12 Wörter aufgeschrieben?'),
    dict(thema='Wo liegen deine 12 Wörter', feld='Sicherheit', var='These', frei_ab='2027-01-10', verwendet=None,
         text='Deine 12 Wörter gehören auf kein Display.\n\nIch hab zwei fremde Wallets geöffnet, nur mit Wörtern aus Kommentaren. Mehr brauchte es dafür nie.\n\nWas fotografiert ist, kann jemand anderes lesen.\n\nWürdest du deine 12 Wörter je in eine Notiz-App tippen?'),
]

if __name__ == '__main__':
    for m in MUSTER:
        for i, t in enumerate([m['text']] + m.get('antworten', [])):
            check_text('%s/%d' % (m['format'], i), t)
            print('   Zeichen:', len(t), 'OK' if len(t) <= 500 else 'ZU LANG')
