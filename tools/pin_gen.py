# -*- coding: utf-8 -*-
"""Pinterest-Pins (1000x1500, Stil 2, Design System "chrisalcatrez").

Neu aufgebaut am 12.12.2026. Aufbau jedes Pins: grosse Headline oben, ein grosses
zentrales Visual, 3 bis 5 Punkte mit grossen Ziffern, ein kurzer CTA-Balken unten.

    import sys; sys.path.insert(0, '<klon>/tools')
    from pin_gen import *
    build_pin('p-21', pin2(theme='', title='Seed Phrase: <em>12 Wörter</em> schützen dein Geld',
              visual=vz_card('12 Wörter', 'gehören nur dir'),
              points=['Nie fotografieren', 'Nie eintippen', 'Nie weitersagen'],
              cta='Speichern, bevor du die nächste App lädst'))

Ausgabe: <OUT>/<name>/<name>-01.png (Karussell: -01 bis -04); danach nach pinterest/p-N.png kopieren.
"""
import os
from gen import esc, page_html, render, check_text, banned, ROOT, MARK, _fs  # noqa: F401

PW, PH, PPAD = 1000, 1500, 64
FOTO = os.path.join(ROOT, 'pinterest', 'foto-ebene.png')

THEMES = {
    '': dict(bg='#000000', tx='#F5F5F0', sub='#C9C9C2', meta='#9C9C96', acc='#ffab00', bar='#ffab00', bartx='#000000', line='#2b2b28'),
    'light': dict(bg='#F5F5F0', tx='#0B0B0B', sub='#3a3a36', meta='#6b6b66', acc='#c98600', bar='#ffab00', bartx='#000000', line='#cfcfc8'),
    'acc': dict(bg='#ffab00', tx='#000000', sub='#1a1a1a', meta='#3a2a00', acc='#000000', bar='#000000', bartx='#ffab00', line='#000000'),
}

BOOK = ('<svg viewBox="0 0 24 32" style="width:%dpx;height:%dpx"><path d="M3 2h18v27l-9-7-9 7z" fill="none" '
        'stroke="currentColor" stroke-width="3" stroke-linejoin="round"/></svg>')


def vz_bubble(text, note=''):
    """Ein woertlicher Satz in grosser Sprechblase; note z. B. 'Nachgestellt' oder 'Name geändert'."""
    h = ('<div class="chk" style="background:var(--tx);color:var(--bg);border-radius:36px 36px 36px 8px;padding:calc(40px*var(--k)) calc(44px*var(--k));'
         'font-family:\'Libre Baskerville\';font-size:calc(%dpx*var(--k));line-height:1.3">%s</div>' % (_fs(text, 58, 40, 30, 120), esc(text)))
    if note:
        h += '<div class="chk" style="font-size:calc(26px*var(--k));color:var(--meta);margin-top:calc(14px*var(--k))">%s</div>' % esc(note)
    return h


def vz_bars(rows):
    """Zwei bis drei dicke Balken: rows = [('Label', 'Zahl', Anteil 0..1)]."""
    h = ''
    for label, val, frac in rows:
        h += ('<div class="chk" style="margin-top:calc(16px*var(--k))"><div class="m" style="font-weight:700;font-size:calc(30px*var(--k));color:var(--sub)">%s</div>'
              '<div style="display:flex;align-items:center;gap:calc(20px*var(--k));margin-top:calc(6px*var(--k))">'
              '<div style="height:calc(64px*var(--k));width:%d%%;min-width:16px;background:var(--acc);border-radius:10px"></div>'
              '<div class="m" style="font-weight:800;font-size:calc(58px*var(--k));white-space:nowrap">%s</div></div></div>'
              % (esc(label), max(3, int(float(frac) * 62)), esc(val)))
    return h


def vz_curve(sub='', marks=''):
    """Eine Kurve mit Punkten in festem Abstand (Sparplan); marks='x' fuer den Panikverkauf.
    Nie echte Kursverlaeufe, nie Renditen."""
    pts = [(40, 250), (150, 215), (260, 235), (370, 170), (480, 195), (590, 120), (700, 140), (810, 70)]
    path = 'M' + ' L'.join('%d %d' % p for p in pts)
    dots = ''
    for i, (x, y) in enumerate(pts):
        if marks == 'x' and i == 4:
            dots += '<path d="M%d %dl36 36m0-36l-36 36" stroke="var(--tx)" stroke-width="9" stroke-linecap="round"/>' % (x - 18, y - 18)
        else:
            dots += '<circle cx="%d" cy="%d" r="13" fill="var(--acc)"/>' % (x, y)
    h = ('<svg class="chk" viewBox="0 0 850 300" style="width:100%%;height:calc(300px*var(--k))"><path d="%s" fill="none" stroke="var(--tx)" '
         'stroke-width="7" stroke-linejoin="round" stroke-linecap="round" opacity=".55"/>%s</svg>' % (path, dots))
    if sub:
        h += '<div class="chk" style="font-size:calc(28px*var(--k));color:var(--meta);margin-top:calc(8px*var(--k))">%s</div>' % esc(sub)
    return h


def vz_num(big, sub=''):
    """Eine grosse Zahl mit einer Zeile Einordnung."""
    h = ('<div class="m chk nowrap" style="font-weight:900;color:var(--acc);line-height:1;white-space:nowrap;font-size:calc(%dpx*var(--k))">%s</div>'
         % (_fs(big, 190, 110, 5, 14), esc(big)))
    if sub:
        h += '<div class="chk" style="font-size:calc(32px*var(--k));color:var(--sub);margin-top:calc(14px*var(--k))">%s</div>' % esc(sub)
    return h


def vz_card(text, sub=''):
    """Ein Begriff gross auf einer Karte, etwa '12 Wörter'."""
    return ('<div class="chk" style="border:5px solid var(--acc);border-radius:28px;padding:calc(44px*var(--k));text-align:center">'
            '<div class="m" style="font-weight:900;font-size:calc(%dpx*var(--k));line-height:1.05">%s</div>%s</div>'
            % (_fs(text, 120, 70, 6, 24), esc(text),
               '<div style="font-size:calc(30px*var(--k));color:var(--sub);margin-top:calc(14px*var(--k))">%s</div>' % esc(sub) if sub else ''))


def vz_stamp(text, sub=''):
    """Ein Wort schraeg im Rahmen (Stempel): 'Betrug', 'Vorkasse', 'Fake'."""
    h = ('<div class="chk" style="display:flex;justify-content:center;padding:calc(34px*var(--k)) 0"><div class="m" style="transform:rotate(-7deg);'
         'border:9px solid var(--acc);color:var(--acc);border-radius:18px;padding:calc(10px*var(--k)) calc(40px*var(--k));font-weight:900;'
         'letter-spacing:.06em;text-transform:uppercase;font-size:calc(%dpx*var(--k));line-height:1.1">%s</div></div>' % (_fs(text, 120, 76, 5, 14), esc(text)))
    if sub:
        h += '<div class="chk" style="font-size:calc(30px*var(--k));color:var(--sub);text-align:center;margin-top:calc(18px*var(--k))">%s</div>' % esc(sub)
    return h


def vz_flow(questions, end=''):
    """Entscheidungsbaum: drei Fragen von oben nach unten, JA = Betrug, NEIN weiter."""
    h = ''
    for q in questions:
        h += ('<div class="chk" style="display:flex;gap:calc(16px*var(--k));align-items:stretch;margin-top:calc(14px*var(--k))">'
              '<div style="flex:1;border:3px solid var(--line);border-radius:18px;padding:calc(20px*var(--k)) calc(24px*var(--k));'
              'font-family:Montserrat;font-weight:700;font-size:calc(32px*var(--k));line-height:1.2">%s</div>'
              '<div class="m" style="display:flex;align-items:center;background:var(--acc);color:var(--bg);border-radius:18px;'
              'padding:0 calc(20px*var(--k));font-weight:800;font-size:calc(26px*var(--k));white-space:nowrap">JA = Betrug</div></div>'
              '<div class="m chk" style="font-weight:700;font-size:calc(24px*var(--k));color:var(--meta);margin:calc(8px*var(--k)) 0 0 calc(26px*var(--k))">NEIN ↓</div>'
              % esc(q))
    if end:
        h += '<div class="chk" style="font-size:calc(32px*var(--k));margin-top:calc(12px*var(--k))">%s</div>' % esc(end)
    return h


def vz_vs2(left_head, left_rows, right_head, right_rows, stamp='', note=''):
    """Echt gegen Fake: links echt mit Haken, rechts Fake mit Kreuzen und kleinem Stempel. Nachgestellt, keine Marken."""
    def col(head, rows, ok):
        r = ''.join('<div style="display:flex;gap:calc(12px*var(--k));margin-top:calc(16px*var(--k));font-size:calc(28px*var(--k));line-height:1.25">'
                    '<span class="m" style="font-weight:900;color:var(--acc)">%s</span><span>%s</span></div>' % ('✓' if ok else '✕', esc(x)) for x in rows)
        st = ('<div class="m" style="position:absolute;right:calc(14px*var(--k));top:calc(-18px*var(--k));transform:rotate(8deg);border:5px solid var(--acc);color:var(--acc);'
              'background:var(--bg);border-radius:10px;padding:2px calc(14px*var(--k));font-weight:900;font-size:calc(26px*var(--k));text-transform:uppercase">%s</div>' % esc(stamp)
              ) if (stamp and not ok) else ''
        return ('<div class="chk" style="position:relative;flex:1;border:3px solid %s;border-radius:20px;padding:calc(24px*var(--k))">%s'
                '<div class="m" style="font-weight:800;font-size:calc(34px*var(--k))">%s</div>%s</div>'
                % ('var(--line)' if ok else 'var(--acc)', st, esc(head), r))
    h = '<div style="display:flex;gap:calc(18px*var(--k));margin-top:calc(14px*var(--k))">%s%s</div>' % (col(left_head, left_rows, True), col(right_head, right_rows, False))
    if note:
        h += '<div class="chk" style="font-size:calc(26px*var(--k));color:var(--meta);margin-top:calc(14px*var(--k))">%s</div>' % esc(note)
    return h


def pin2(theme='', title='', visual='', points=None, cta='', size='', marks='num', quote=False,
         photo=False, start=1, dense=False, bookmark=True):
    """Ein Pin im Stil 2.
    theme '' schwarz | 'light' hell | 'acc' Akzent; size 'hero' | '' | 'sm' | 'xs' (Headline);
    marks 'num' | 'warn' | 'x' | 'check'; quote=True setzt Punkte als woertliche Saetze;
    start=2, wenn das Visual Punkt 1 ist; dense=True bei fuenf Punkten; photo=True nutzt pinterest/foto-ebene.png."""
    points = points or []
    if photo:
        theme = ''
        if not os.path.exists(FOTO):
            raise FileNotFoundError('pinterest/foto-ebene.png fehlt im Repository. Foto-Pin auslassen und das naechste Format nehmen.')
    hs = {'hero': 150, '': 96, 'sm': 82, 'xs': 70}[size]
    inner = ''
    if bookmark:
        inner += '<div class="chk" style="position:absolute;right:%dpx;top:%dpx;color:var(--acc)">%s</div>' % (PPAD, PPAD, BOOK % (44, 58))
    inner += ('<div class="h1 chk" style="font-size:calc(%dpx*var(--k));padding-right:70px;line-height:1.04">%s</div>' % (hs, esc(title)))
    if photo:
        inner += ('<img class="chk" src="file://%s" style="position:absolute;left:0;right:0;bottom:150px;width:100%%;max-height:55%%;object-fit:contain;object-position:bottom;z-index:0">' % FOTO)
    elif visual:
        inner += '<div style="margin-top:calc(%dpx*var(--k));display:flex;flex-direction:column">%s</div>' % (30 if dense else 44, visual)
    fs = 40 if dense else 44
    rows = ''
    for i, p in enumerate(points, start):
        m = {'num': str(i), 'warn': '!', 'x': '✕', 'check': '✓'}[marks]
        txt = '„%s“' % p if quote else p
        rows += ('<div class="chk" style="display:flex;gap:calc(22px*var(--k));align-items:baseline;margin-top:calc(%dpx*var(--k))">'
                 '<div class="m" style="font-weight:900;color:var(--acc);font-size:calc(%dpx*var(--k));min-width:calc(50px*var(--k));text-align:center">%s</div>'
                 '<div class="m" style="font-weight:700;font-size:calc(%dpx*var(--k));line-height:1.18;%s">%s</div></div>'
                 % (14 if dense else 22, fs + 14, m, fs, "font-family:'Libre Baskerville';font-weight:400" if quote else '', esc(txt)))
    if rows:
        inner += '<div style="margin-top:calc(%dpx*var(--k));position:relative;z-index:1">%s</div>' % (20 if dense else 34, rows)
    bar = ('<div class="chk bar" style="position:absolute;left:0;right:0;bottom:0;height:150px;background:var(--bar);color:var(--bartx);display:flex;'
           'align-items:center;gap:22px;padding:0 %dpx;z-index:2"><span>%s</span><span class="m" style="font-weight:800;font-size:30px;line-height:1.15;flex:1">%s</span>'
           '<span class="m" style="font-weight:500;font-size:22px;opacity:.85">%s</span></div>' % (PPAD, BOOK % (30, 40), esc(cta), MARK))
    return dict(inner=inner, bar=bar, theme=THEMES[theme], w=PW, h=PH)


_PIN_CSS = '.page{padding-bottom:170px}.pad{display:none}'


def build_pin(name, pins):
    """Rendert einen Pin oder ein Karussell (Liste von vier pin2) und prueft Schrift, Ueberlauf und Lage."""
    pins = pins if isinstance(pins, list) else [pins]
    pages = []
    for p in pins:
        # Der CTA-Balken liegt in der Fusszone: als .foot markiert, damit Ueberlappung gemeldet wird.
        bar = p['bar'].replace('class="chk bar"', 'class="foot chk bar"')
        pages.append(dict(html=page_html(p['inner'] + bar, p['w'], p['h'], PPAD, theme=p['theme'], extra_css=_PIN_CSS, mark=False),
                          w=p['w'], h=p['h']))
    return render(name, pages)


def pin_link(n):
    return 'https://chrisalcatrez.de/?utm_source=pinterest&utm_medium=pin&utm_content=p-%s' % n
