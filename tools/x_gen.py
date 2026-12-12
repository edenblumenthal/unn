# -*- coding: utf-8 -*-
"""Bilder fuer X, Threads und Facebook (1600x900, Design System "chrisalcatrez").

Neu aufgebaut am 12.12.2026. Nutzung:

    import sys; sys.path.insert(0, '<klon>/tools')
    from x_gen import *
    build_x('x-12', x_meme('Er schreibt', '...', 'Er meint', '...'))

Ausgabe: <OUT>/<name>/<name>-01.png; danach nach x/x-N.png, threads/t-N.png
oder facebook/f-N.png kopieren. Nur Schrift und einfache Formen.
"""
from gen import esc, page_html, render, check_text, banned, _fs  # noqa: F401

XW, XH, XPAD = 1600, 900, 90


def _card(inner):
    return dict(inner=inner, w=XW, h=XH)


def _title(t, big=78, small=56):
    return ('<div class="h1 chk" style="font-size:calc(%dpx*var(--k));margin-bottom:calc(36px*var(--k))">%s</div>'
            % (_fs(t, big, small, 24, 90), esc(t))) if t else ''


def x_card(title, sub='', label=''):
    """Aussage gross, darunter eine Zeile."""
    inner = ''
    if label:
        inner += '<div class="label chk">%s</div>' % esc(label)
    inner += '<div class="grow">%s' % _title(title, 96, 62)
    if sub:
        inner += '<div class="p chk" style="font-size:calc(40px*var(--k))">%s</div>' % esc(sub)
    return _card(inner + '</div>')


def x_vs(left_head, left_items, right_head, right_items, title=''):
    """Zwei Spalten: Mythos / Realitaet, Damals / Heute."""
    def col(h, items, on):
        rows = ''.join('<div style="font-size:calc(34px*var(--k));line-height:1.3;margin-top:calc(22px*var(--k));color:%s">%s</div>'
                       % ('var(--tx)' if on else 'var(--sub)', esc(x)) for x in items)
        return ('<div class="chk" style="flex:1;padding:calc(34px*var(--k));border-radius:22px;border:2px solid %s">'
                '<div class="m" style="font-weight:800;font-size:calc(42px*var(--k));color:%s">%s</div>%s</div>'
                % ('#ffab00' if on else '#2b2b28', 'var(--acc)' if on else 'var(--meta)', esc(h), rows))
    return _card('<div class="grow">%s<div style="display:flex;gap:calc(30px*var(--k))">%s%s</div></div>'
                 % (_title(title), col(left_head, left_items, False), col(right_head, right_items, True)))


def x_chat(lines, note='Nachgestellt', title=''):
    """Chat-Bild: lines = [('er', 'Text'), ('ich', 'Text')]. Beschriftung Nachgestellt."""
    inner = '<div class="grow">' + _title(title, 60, 48)
    for who, text in lines:
        me = who in ('ich', 'me')
        inner += ('<div class="chk" style="align-self:%s;max-width:70%%;margin-top:calc(16px*var(--k));padding:calc(22px*var(--k)) calc(32px*var(--k));'
                  'border-radius:28px;font-size:calc(36px*var(--k));line-height:1.35;%s">%s</div>'
                  % ('flex-end' if me else 'flex-start',
                     'background:#ffab00;color:#000' if me else 'background:#1b1b19;color:var(--tx)', esc(text)))
    if note:
        inner += '<div class="src chk">%s</div>' % esc(note)
    return _card(inner + '</div>')


def x_meme(top_label, top_text, bottom_label, bottom_text, title=''):
    """Text-Meme in zwei Feldern: Er schreibt / Er meint, Erwartung / Realitaet."""
    def box(l, t, on):
        return ('<div class="chk" style="flex:1;display:flex;flex-direction:column;justify-content:center;padding:calc(36px*var(--k));'
                'border-radius:22px;border:2px solid %s"><div class="m" style="font-weight:700;letter-spacing:.1em;text-transform:uppercase;'
                'font-size:calc(26px*var(--k));color:%s">%s</div><div class="h2" style="font-size:calc(%dpx*var(--k));margin-top:calc(18px*var(--k))">%s</div></div>'
                % ('#ffab00' if on else '#2b2b28', 'var(--acc)' if on else 'var(--meta)', esc(l), _fs(t, 54, 38, 30, 120), esc(t)))
    return _card('<div class="grow">%s<div style="display:flex;gap:calc(30px*var(--k));flex:1;max-height:560px">%s%s</div></div>'
                 % (_title(title, 60, 48), box(top_label, top_text, False), box(bottom_label, bottom_text, True)))


def x_list(title, items, mark='num'):
    """Nummerierte Liste (3 bis 5 Punkte); mark='warn' setzt Warnzeichen statt Ziffern."""
    rows = ''
    for i, x in enumerate(items, 1):
        m = '!' if mark == 'warn' else str(i)
        rows += ('<div class="chk" style="display:flex;gap:calc(28px*var(--k));margin-top:calc(22px*var(--k));align-items:baseline">'
                 '<div class="m" style="font-weight:800;color:var(--acc);font-size:calc(50px*var(--k));min-width:calc(56px*var(--k))">%s</div>'
                 '<div style="font-size:calc(38px*var(--k));line-height:1.3;color:var(--tx)">%s</div></div>' % (m, esc(x)))
    return _card('<div class="grow">%s%s</div>' % (_title(title), rows))


def build_x(name, card):
    """Rendert und prueft Schrift, Ueberlauf und Lage. Ausgabe <OUT>/<name>/<name>-01.png."""
    cards = card if isinstance(card, list) else [card]
    return render(name, [dict(html=page_html(c['inner'], c['w'], c['h'], XPAD), w=c['w'], h=c['h']) for c in cards])
