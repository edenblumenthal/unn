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
]

if __name__ == '__main__':
    for m in MUSTER:
        for i, t in enumerate([m['text']] + m.get('antworten', [])):
            check_text('%s/%d' % (m['format'], i), t)
            print('   Zeichen:', len(t), 'OK' if len(t) <= 500 else 'ZU LANG')
