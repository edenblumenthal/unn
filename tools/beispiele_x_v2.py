# -*- coding: utf-8 -*-
"""X-Beispiele nach dem Bauplan HOOK -> BEWEIS -> ERKENNTNIS -> FRAGE.

MUSTER: je ein Text fuer die 14 Formate. FAELLE: oeffentliche Faelle mit Kernzahlen,
Quelle und Rechtsstand vom 07.10.2026 (vor jeder Verwendung per WebSearch bestaetigen).
Neu geschrieben am 12.12.2026. Pruefen: python3 tools/beispiele_x_v2.py
"""
from gen import check_text


def x_len(text):
    """Zeichenzahl nach X-Regeln: URLs 23, bestimmte Bereiche 1, alle anderen 2."""
    import re
    n = 0
    for part in re.split(r'(https?://\S+)', text):
        if part.startswith('http'):
            n += 23
            continue
        for ch in part:
            c = ord(ch)
            n += 1 if (c <= 0x10FF or 0x2000 <= c <= 0x200D or 0x2010 <= c <= 0x201F or 0x2032 <= c <= 0x2037) else 2
    return n


MUSTER = {
    '1 Thread': [
        'Fast 80.000 $ weg. Geblieben sind 5 Regeln.\n\nJede hat eine Narbe.',
        '1. App nur vom Anbieter selbst.\n\n70.000 $ gingen an eine gefälschte Wallet-App. Sie sah echt aus. Den Anbieter gab es als Handy-App nie.',
        '2. Keine Gebühr vor der Auszahlung.\n\nIch hab eine „Netzwerkgebühr“ gezahlt. Die Auszahlung kam nie.',
        '3. Die 12 Wörter bleiben bei mir.\n\nAm Telefon wollte einer sie zum „Synchronisieren“. Er bekam zwölf ausgedachte und rastete aus.',
        '4. Feste Rendite heißt für mich Abstand.\n\n4.000 bis 5.000 $ in ein Cloud-Mining. Mehr muss ich dazu kaum sagen.',
        '5. Verstehen vor Kaufen. Wie daraus mein System mit vier Schritten wurde, zeige ich im kostenlosen Training: https://chrisalcatrez.de',
        'Welche der fünf Regeln hättest du am ehesten gebrochen?',
    ],
    '2 Mythos → Realität': 'Zu spät für Bitcoin war ich nie. Zu hastig schon.\n\nEnde 2024 hab ich alle Bitcoin in Panik verkauft.\n\nDer Zeitpunkt kostet selten Geld. Die Hast fast immer.\n\nWas hat dich mehr gekostet: zu spät oder zu schnell?',
    '3 Persönliche Case Study': 'Ich hab 70.000 $ verloren. Mein größter Fehlgriff war nie Bitcoin.\n\nEs war eine Wallet-App, die echt aussah. Den Anbieter gab es als Handy-App nie.\n\nEine App ist nur so echt wie ihre Quelle.\n\nPrüfst du, woher deine Apps kommen?',
    '5 Contrarian Take + Beweis': 'Du brauchst keine 10.000 €, um mit Krypto anzufangen.\n\nIch hatte mehr. 5.000 $ davon gingen in einen Influencer-Coin. Rug Pull.\n\nViel Geld ohne Wissen verliert nur schneller.\n\nMit wie viel würdest du starten?',
    '6 1 Begriff in 60 Sekunden': 'Rug Pull in einem Satz: Die Macher verkaufen alles auf einmal.\n\nBei mir waren danach 5.000 $ weg. Der Coin kam von einem Influencer.\n\nWer den Großteil hält, bestimmt den Kurs.\n\nHast du je geprüft, wem ein Coin gehört?',
    '7 Scam-Teardown kurz': '„Der Bot verlangt eine Gebühr.“ (nachgestellt)\n\nIch hab gezahlt. Dann kam die nächste Begründung.\n\nEine Gebühr, die zweimal fällig wird, ist keine Gebühr.\n\nBei welcher Begründung wärst du ausgestiegen?',
    '8 Red Flags': '3 Warnzeichen für eine Köder-Wallet:\n\n1. Die Seed-Phrase steht öffentlich im Kommentar.\n2. Guthaben fünfstellig, nur die Gebühr fehlt.\n3. Dein TRX ist nach Minuten weg.\n\nIch hab zweimal rund 10 $ eingezahlt.\n\nHättest du es probiert?',
    '9 A gegen B': 'Börse oder eigene Wallet?\n\nMeine 70.000 $ gingen über eine gefälschte Wallet-App verloren. Die Schlüssel halte ich heute trotzdem selbst.\n\nEin Schlüssel schützt nur, wenn die App echt ist.\n\nA oder B?',
    '10 Was ich heute anders machen würde': 'Wenn ich heute mit 500 € anfangen würde, wären das meine 4 Regeln.\n\nVerstehen. Sichern. Regelmäßig. Liegen lassen.\n\nJede davon hab ich früher gebrochen und bezahlt.\n\nWelche fällt dir am schwersten?',
    '11 Damals–Heute': 'Damals: fast 80.000 $ an fünf Maschen verloren.\n\nHeute: Venezuela, ein System mit vier Schritten, jedes Jahr ein fünfstelliger Gewinn. Meine Zahl, kein Versprechen für dich.\n\nWas dazwischen lag, zeige ich im kostenlosen Training, Link im Profil.',
    '12 Meme': 'Er schreibt: „Nur eine kleine Netzwerkgebühr.“\nEr meint: Zahl, solange du zahlst.\n\nIch hab gezahlt.\n\nWie oft hättest du gezahlt?',
    '13 Freigegebener Fall': '83.000 € standen auf seinem Handelskonto. Ausgezahlt wurden 5 €.\n\nPeter (Name geändert) zahlte 250 € für die „Aktivierung“. Schaden laut Anzeige: rund 62.000 €.\n\nEin Kontostand auf einer fremden Seite ist nur ein Bild.\n\nWärst du bei 250 € eingestiegen?',
    '14 Frage an die Zielgruppe': 'Hand aufs Herz.\n\nEin Fremder am Telefon will deine 12 Wörter zum „Synchronisieren“. Ich hab ihm zwölf ausgedachte gegeben.\n\nAufgelegt oder mitgespielt?',
}

# Format 4 (Datenpunkt -> Bedeutung) braucht eine frisch per WebSearch belegte Zahl aus FAELLE oder einer Behoerde.

FAELLE = {
    'verurteilt': [
        dict(name='FTX', person='Sam Bankman-Fried', fakt='25 Jahre Haft, Berufung im Juni 2026 abgewiesen, Loch von rund 8 Mrd. $ Kundengeld'),
        dict(name='Terra/Luna', person='Do Kwon', fakt='15 Jahre Haft (Dezember 2025), rund 40 Mrd. $ Wert ausgelöscht'),
        dict(name='Celsius', person='Alex Mashinsky', fakt='12 Jahre Haft (Mai 2025)'),
        dict(name='Thodex', person='Faruk Fatih Özer', fakt='türkische Börse 2021 über Nacht offline, Gründer geflohen, 2023 verurteilt'),
        dict(name='OneCoin', person='Karl Sebastian Greenwood', fakt='20 Jahre Haft 2023; laut US-Justiz nie eine Blockchain, rund 4 Mrd. $'),
        dict(name='BitConnect', person='Glenn Arcaro', fakt='Promoter, 38 Monate'),
        dict(name='PlusToken', person='', fakt='chinesische Urteile 2020'),
    ],
    'angeklagt_oder_fluechtig': [
        dict(name='OneCoin', person='Ruja Ignatova', fakt='seit Oktober 2017 verschwunden, FBI-Liste der zehn meistgesuchten Flüchtigen, 5 Mio. $ Belohnung'),
        dict(name='BitConnect', person='Satish Kumbhani', fakt='2022 angeklagt, flüchtig'),
    ],
    'verfahren_laeuft': [
        dict(name='LIBRA', person='', fakt='Argentinien, 14.02.2025, von 0,01 $ auf rund 5 $ und binnen vier Stunden abgestürzt, über 44.000 Betroffene laut Buenos Aires Times; Verfahren in Buenos Aires und New York'),
    ],
    'kein_verfahren_nur_zahlen': [
        dict(name='TRUMP-Memecoin', fakt='Start Januar 2025; laut Chainalysis/CNBC (Mai 2025) rund 2 Mio. Käuferkonten, 764.000 mit Verlust, 58 Wallets mit je über 10 Mio. $ Gewinn'),
        dict(name='MELANIA-Coin', fakt='nur mit frisch belegten Zahlen'),
        dict(name='WLFI', fakt='Handel seit 01.09.2025; Frühkäufer zahlten laut Wall Street Journal 1,5 Cent, Eröffnung 24 Cent; Trump-Familie hält rund 22,5 Mrd. Token'),
        dict(name='HAWK', fakt='Dezember 2024, Marktwert binnen Stunden um über 90 % gefallen; 2025 keine Anklage der US-Börsenaufsicht gegen Haliey Welch'),
        dict(name='LAPTOP', fakt='Start 09.09.2026 auf Base, laut Coin360 binnen Stunden um über 90 % gefallen; das Team bestreitet einen Rug Pull'),
        dict(name='EthereumMax', fakt='Kim Kardashian, 1,26 Mio. $ Vergleich mit der SEC 2022, ohne Schuldeingeständnis'),
        dict(name='CryptoZoo', fakt='Logan Paul, Rückzahlungsangebot 2,3 Mio. $ 2024, Zivilklage'),
    ],
    'ohne_taeter': [
        dict(name='Mt. Gox', fakt='2014, 850.000 Bitcoin verschwunden, Rückzahlungen seit 2024'),
        dict(name='QuadrigaCX', fakt='Gründer starb 2018 angeblich als einziger Schlüsselinhaber; laut OSC 2020 ein Schneeballsystem'),
        dict(name='Squid-Token', fakt='01.11.2021, von 2.861 $ in Minuten auf null, keine Verkaufsfunktion, rund 3,4 Mio. $ laut BBC'),
    ],
}
RECHT = ('verurteilt: „Betrüger“ und „Betrug“ erlaubt. angeklagt_oder_fluechtig: nur „angeklagt“, „gesucht“, „laut Anklage“. '
         'verfahren_laeuft: nur „Verfahren läuft“, „Verdacht“. kein_verfahren_nur_zahlen: nur belegte Zahlen, keine Bewertung der Person, '
         'das Wort „Betrug“ nie bei diesen Namen. ohne_taeter: nur als Ereignis. Opfer nie namentlich, jede Zahl mit „laut <Medium>“.')

if __name__ == '__main__':
    for k, v in MUSTER.items():
        for i, t in enumerate(v if isinstance(v, list) else [v], 1):
            check_text('%s/%d' % (k, i), t)
            print('   Zeichen:', x_len(t), 'OK' if x_len(t) <= 280 else 'ZU LANG')
