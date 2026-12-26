# -*- coding: utf-8 -*-
"""Generator fuer Instagram-Bilder (Design System "chrisalcatrez").

Neu aufgebaut am 12.12.2026 nach den Beschreibungen in den geplanten Aufgaben.
Nutzung (im Scratch-Verzeichnis mit node_modules):

    import sys; sys.path.insert(0, '<klon>/tools')
    from gen import *
    build('beitrag-7', [s_hook(...), s_proof(...), s_point(...), s_memo(...), s_cta(...)])
    sheet('beitrag-7')
    check_text('Caption', caption)

Umgebung: NM = Pfad zu node_modules (Standard ./node_modules),
          OUT = Ausgabeordner (Standard ./out). Ausgabe: <OUT>/<name>/<name>-01.png
build() meldet je Bild over=..., overlap=..., bad=[...]; alles muss false bzw. leer sein.
"""
import os, re, json, glob, html, base64, subprocess

BG, TX, SUB, META, ACC = '#000000', '#F5F5F0', '#C9C9C2', '#9C9C96', '#ffab00'
MARK = '@_chrisalcatrez_'
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# ---------------------------------------------------------------- gestrichene Woerter
_B64 = "WyJhYmVyIiwgImplZG9jaCIsICJub2NoIiwgIm5pY2h0IiwgImFsbGVyZGluZ3MiLCAiamFqYSIsICJkYW5lYmVuIiwgInZvcndbdcO8XXJmXFx3KiIsICJnYW56IGVocmxpY2giLCAiZGlyZWt0IGdlc2FndCIsICJvZmZlbiBnZXNhZ3QiLCAiXFx3KmVocmxpY2hcXHcqIiwgIlxcdypkaXJla3RcXHcqIiwgIlxcdyprbGFyKD86ZVtyc25tXT8pPyIsICJmZWluanVzdGllcnVuZ1xcdyoiLCAiZmVpbnNjaGxpZmZcXHcqIiwgImZlaW5qdXN0YWdlXFx3KiIsICJcXHcqZmVobGVyXFx3KiIsICJcXHcqcHJvYmxlbVxcdyoiLCAiXFx3Kmxlcm4oPzplbnxlfHN0fHR8dGV8dGVufGVuZFxcdyopPyIsICJnZWxlcm50XFx3KiIsICJcXHcqbGVybnVuZ1xcdyoiLCAibGVpZGVyIiwgIlxcdyp0aGVyYXBpZVxcdyoiLCAiXFx3KnRoZXJhcGV1dFxcdyoiLCAicHJvZmVzc2lvbmVsbGVbcm5tc10/IGhpbGZlIiwgIlxcdyprYWxpYnJcXHcqIiwgIlxcdypwcsOkemlzXFx3KiIsICJcXHcqcHJhZXppc1xcdyoiLCAiYnV0IiwgImhvd2V2ZXIiLCAibm90IiwgImhvbmVzdFxcdyoiLCAiZnJhbmtseSIsICJkaXJlY3RseSIsICJjbGVhcmx5IiwgInVuZm9ydHVuYXRlbHkiLCAibWlzdGFrZVxcdyoiLCAiZXJyb3JcXHcqIiwgInRoZXJhcHkiLCAibGVhcm5cXHcqIiwgImNhbGlicmF0XFx3KiIsICJwcmVjaXNcXHcqIiwgInBlcm8iLCAic2luIGVtYmFyZ28iLCAidG9kYXZbacOtXWEiLCAibGFtZW50YWJsZW1lbnRlIiwgImRlc2dyYWNpYWRhbWVudGUiLCAiaG9uZXN0YW1lbnRlIiwgInNpbmNlcmFtZW50ZSIsICJkaXJlY3RhbWVudGUiLCAiY2xhcmFtZW50ZSIsICJlcnJvcmVzIiwgImFwcmVuZFxcdyoiLCAidGVyYXBpYSJd"


def banned():
    """Liste der gestrichenen Woerter (regulaere Ausdruecke, ohne Gross/Klein)."""
    return json.loads(base64.b64decode(_B64).decode('utf-8'))


_EMOJI = re.compile('[\U0001F000-\U0001FAFF\U00002600-\U000027BF\U0001F1E6-\U0001F1FF️]')


def check_text(label, text=None):
    """Prueft einen Text. Gibt die Treffer zurueck; druckt OK oder VERBOTEN."""
    if text is None:
        label, text = 'Text', label
    hits = []
    for pat in banned():
        for m in re.finditer(r'(?<![\wäöüÄÖÜß])(?:' + pat + r')(?![\wäöüÄÖÜß])', text, re.I):
            hits.append(m.group(0))
    if _EMOJI.search(text):
        hits.append('Emoji')
    if hits:
        print('VERBOTEN %s: %s' % (label, sorted(set(hits))))
    else:
        print('OK %s' % label)
    return hits


# ---------------------------------------------------------------- Grundlagen
def _nm():
    for p in (os.environ.get('NM'), os.path.join(os.getcwd(), 'node_modules')):
        if p and os.path.isdir(p):
            return os.path.abspath(p)
    raise RuntimeError('node_modules fehlt: erst "npm i @fontsource/montserrat '
                       '@fontsource/libre-baskerville playwright", dann NM setzen.')


def _out():
    return os.path.abspath(os.environ.get('OUT') or os.path.join(os.getcwd(), 'out'))


def _chrome():
    c = sorted(glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome'))
    return c[-1] if c else ''


ARROW = ('<svg class="arw" viewBox="0 0 40 24"><path d="M2 12h32M24 3l10 9-10 9" fill="none" '
         'stroke="currentColor" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>')


def esc(t):
    """Text -> HTML. Erlaubt: <em>..</em> (Akzent), Zeilenumbruch, Pfeil."""
    t = html.escape(str(t), quote=False)
    t = t.replace('&lt;em&gt;', '<em>').replace('&lt;/em&gt;', '</em>')
    t = t.replace('→', ARROW).replace('\n', '<br>')
    return t


def _fonts(nm):
    out = []
    for fam, pkg, ws in (('Montserrat', 'montserrat', (500, 700, 800, 900)),
                         ('Libre Baskerville', 'libre-baskerville', (400, 700))):
        for w in ws:
            for sub in ('latin', 'latin-ext'):
                f = '%s/@fontsource/%s/files/%s-%s-%d-normal.woff2' % (nm, pkg, pkg, sub, w)
                if os.path.exists(f):
                    rng = ('U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,'
                           'U+2000-206F,U+20AC,U+2122,U+2212,U+2215' if sub == 'latin'
                           else 'U+0100-02AF,U+1E00-1EFF,U+20A0-20AB,U+20AD-20C0')
                    out.append("@font-face{font-family:'%s';font-weight:%d;font-style:normal;"
                               "src:url('file://%s') format('woff2');unicode-range:%s}" % (fam, w, f, rng))
    return ''.join(out)


CSS = """
*{box-sizing:border-box;margin:0;padding:0}
html,body{background:var(--bg)}
.page{--k:1;position:relative;width:__W__px;height:__H__px;background:var(--bg);color:var(--tx);
 padding:__P__px;display:flex;flex-direction:column;overflow:hidden;font-family:'Libre Baskerville',serif}
.m{font-family:'Montserrat',sans-serif}
em{font-style:normal;color:var(--acc)}
.arw{display:inline-block;width:.95em;height:.6em;vertical-align:baseline;margin-left:.15em}
.label{font-family:'Montserrat';font-weight:700;letter-spacing:.14em;text-transform:uppercase;
 font-size:calc(26px*var(--k));color:var(--meta);margin-bottom:calc(36px*var(--k))}
.h1{font-family:'Montserrat';font-weight:800;line-height:1.08;letter-spacing:-.01em}
.h2{font-family:'Montserrat';font-weight:700;line-height:1.15}
.p{line-height:1.42;color:var(--sub)}
.grow{flex:1;display:flex;flex-direction:column;justify-content:center;min-height:0}
.foot{position:absolute;left:__P__px;right:__P__px;bottom:calc(__P__px*.62);display:flex;
 justify-content:space-between;align-items:baseline;font-family:'Montserrat';font-weight:500;
 font-size:26px;color:var(--meta)}
.cue{font-family:'Montserrat';font-weight:700;color:var(--acc);font-size:calc(34px*var(--k));
 margin-top:calc(34px*var(--k))}
.pad{height:calc(__P__px*.75);flex:none}
.card{border:2px solid #2b2b28;border-radius:22px;padding:calc(40px*var(--k));background:#0d0d0c}
.src{font-family:'Montserrat';font-weight:500;font-size:calc(22px*var(--k));color:var(--meta);
 margin-top:calc(22px*var(--k))}
"""


def page_html(inner, w, h, pad, theme=None, extra_css='', foot_left='', mark=True):
    v = dict(bg=BG, tx=TX, sub=SUB, meta=META, acc=ACC)
    v.update(theme or {})
    root = ':root{' + ''.join('--%s:%s;' % kv for kv in v.items()) + '}'
    css = CSS.replace('__W__', str(w)).replace('__H__', str(h)).replace('__P__', str(pad))
    foot = ''
    if mark or foot_left:
        foot = ('<div class="foot chk"><span>%s</span><span>%s</span></div>'
                % (esc(foot_left), MARK if mark else ''))
    return ('<!doctype html><html><head><meta charset="utf-8"><style>%s%s%s%s</style></head>'
            '<body><div class="page">%s<div class="pad"></div>%s</div></body></html>'
            % (_fonts(_nm()), root, css, extra_css, inner, foot))


_JS = r"""
const {chromium} = require(process.env.NM + '/playwright');
(async () => {
  const jobs = JSON.parse(require('fs').readFileSync(process.argv[2], 'utf8'));
  const opt = {args: ['--no-sandbox', '--allow-file-access-from-files']};
  if (process.env.CHROME) opt.executablePath = process.env.CHROME;
  const b = await chromium.launch(opt);
  const res = [];
  for (const j of jobs) {
    const p = await b.newPage({viewport: {width: j.w, height: j.h}, deviceScaleFactor: 1});
    await p.goto('file://' + j.html);
    await p.evaluate(() => document.fonts.ready);
    const r = await p.evaluate(async (fit) => {
      const pg = document.querySelector('.page');
      const W = pg.clientWidth, H = pg.clientHeight;
      const probe = () => {
        let over = pg.scrollHeight > H + 1 || pg.scrollWidth > W + 1, overlap = false;
        const foot = pg.querySelector('.foot');
        const fr = foot ? foot.getBoundingClientRect() : null;
        for (const e of pg.querySelectorAll('.chk')) {
          const q = e.getBoundingClientRect();
          if (q.bottom > H + 1 || q.right > W + 1 || q.left < -1 || q.top < -1) over = true;
          if (fr && e !== foot && q.bottom > fr.top + 1 && q.top < fr.bottom && q.height > 0) overlap = true;
        }
        for (const e of pg.querySelectorAll('.nowrap')) if (e.scrollWidth > e.clientWidth + 1) over = true;
        return {over, overlap};
      };
      let k = 1, s = probe();
      while (fit && (s.over || s.overlap) && k > 0.62) {
        k = Math.round((k - 0.04) * 100) / 100; pg.style.setProperty('--k', k); s = probe();
      }
      const bad = [];
      for (const f of ['800 20px Montserrat', '700 20px Montserrat', "400 20px 'Libre Baskerville'"]) {
        try { await document.fonts.load(f); } catch (e) {}
        if (!document.fonts.check(f)) bad.push(f);
      }
      return {over: s.over, overlap: s.overlap, bad, k};
    }, j.fit !== false);
    await p.screenshot({path: j.png, clip: {x: 0, y: 0, width: j.w, height: j.h}});
    await p.close();
    res.push(Object.assign({png: j.png}, r));
  }
  await b.close();
  console.log(JSON.stringify(res));
})().catch(e => { console.error(e); process.exit(1); });
"""


def render(name, pages, quiet=False):
    """pages: Liste von dicts {html, w, h}. Schreibt <OUT>/<name>/<name>-NN.png."""
    d = os.path.join(_out(), name)
    name = os.path.basename(name)
    os.makedirs(d, exist_ok=True)
    jobs = []
    for i, pg in enumerate(pages, 1):
        hp = os.path.join(d, '%s-%02d.html' % (name, i))
        with open(hp, 'w', encoding='utf-8') as f:
            f.write(pg['html'])
        jobs.append(dict(html=hp, png=os.path.join(d, '%s-%02d.png' % (name, i)),
                         w=pg['w'], h=pg['h'], fit=pg.get('fit', True)))
    jp = os.path.join(d, 'jobs.json')
    with open(jp, 'w') as f:
        json.dump(jobs, f)
    js = os.path.join(d, 'render.js')
    with open(js, 'w') as f:
        f.write(_JS)
    env = dict(os.environ, NM=_nm())
    if _chrome():
        env['CHROME'] = _chrome()
    r = subprocess.run(['node', js, jp], capture_output=True, text=True, env=env)
    if r.returncode:
        raise RuntimeError('Rendern gescheitert: ' + r.stderr[-800:])
    res = json.loads(r.stdout.strip().splitlines()[-1])
    for x in ([] if quiet else res):
        print('%s over=%s overlap=%s bad=%s k=%s' % (os.path.basename(x['png']),
              str(x['over']).lower(), str(x['overlap']).lower(), x['bad'], x['k']))
    for p in [jp, js] + [j['html'] for j in jobs]:
        os.remove(p)
    return res


# ---------------------------------------------------------------- Instagram-Vorlagen
W, H, PAD = 1080, 1350, 88


def _slide(inner, kind, css='', w=W, h=H):
    return dict(kind=kind, inner=inner, css=css, w=w, h=h)


def _fs(text, big, small, lo=28, hi=110):
    """Schriftgroesse nach Textlaenge zwischen small und big."""
    n = len(re.sub(r'<[^>]+>', '', str(text)))
    t = min(1.0, max(0.0, (n - lo) / float(hi - lo)))
    return int(round(big - (big - small) * t))


def _cue(cue):
    return '<div class="cue chk">%s</div>' % esc(cue if '→' in cue else cue + ' →') if cue else ''


def _label(label):
    return '<div class="label chk">%s</div>' % esc(label) if label else ''


def s_hook(title, sub='', label='', cue=''):
    """Folie 1: Hook gross. <em>..</em> setzt den Akzent (ein Wort oder eine Zeile)."""
    fs = _fs(title, 104, 68)
    inner = (_label(label) + '<div class="grow"><div class="h1 chk" style="font-size:calc(%dpx*var(--k))">%s</div>'
             % (fs, esc(title)))
    if sub:
        inner += '<div class="p chk" style="font-size:calc(38px*var(--k));margin-top:calc(40px*var(--k))">%s</div>' % esc(sub)
    return _slide(inner + _cue(cue) + '</div>', 'hook')


def s_point(num, head, text='', cue='', label='', source=''):
    """Ein Punkt pro Folie: Nummer, Ueberschrift, kurzer Text, Sog-Satz."""
    inner = _label(label) + '<div class="grow">'
    if num not in (None, ''):
        inner += '<div class="m chk" style="font-weight:800;color:var(--acc);font-size:calc(120px*var(--k));line-height:1">%s</div>' % esc(num)
    inner += '<div class="h1 chk" style="font-size:calc(%dpx*var(--k));margin-top:calc(24px*var(--k))">%s</div>' % (_fs(head, 74, 54, 20, 80), esc(head))
    if text:
        inner += '<div class="p chk" style="font-size:calc(%dpx*var(--k));margin-top:calc(36px*var(--k))">%s</div>' % (_fs(text, 42, 34, 80, 260), esc(text))
    if source:
        inner += '<div class="src chk">Quelle: %s</div>' % esc(source)
    return _slide(inner + _cue(cue) + '</div>', 'point')


def s_proof(head='', big='', big_sub='', quote='', quote_from='', shot=None, cue='', label='BELEG', source=''):
    """Beleg: grosse Zahl (big, big_sub), Zitatkarte (quote, quote_from) oder Screenshot-Karte (shot=[Zeilen])."""
    inner = _label(label) + '<div class="grow">'
    if head:
        inner += '<div class="h2 chk" style="font-size:calc(50px*var(--k));margin-bottom:calc(40px*var(--k))">%s</div>' % esc(head)
    if big:
        inner += ('<div class="m chk nowrap" style="font-weight:900;color:var(--acc);line-height:1;white-space:nowrap;'
                  'font-size:calc(%dpx*var(--k))">%s</div>' % (_fs(big, 210, 120, 5, 14), esc(big)))
        if big_sub:
            inner += '<div class="p chk" style="font-size:calc(40px*var(--k));margin-top:calc(30px*var(--k))">%s</div>' % esc(big_sub)
    if quote:
        inner += ('<div class="chk" style="border-left:8px solid var(--acc);padding:calc(8px*var(--k)) 0 calc(8px*var(--k)) calc(40px*var(--k))">'
                  '<div style="font-size:calc(%dpx*var(--k));line-height:1.4;color:var(--tx)">%s</div>'
                  '<div class="m" style="font-weight:500;font-size:calc(26px*var(--k));color:var(--meta);margin-top:calc(26px*var(--k))">%s</div></div>'
                  % (_fs(quote, 52, 38, 60, 240), esc(quote), esc(quote_from)))
    if shot:
        rows = ''.join('<div style="padding:calc(14px*var(--k)) 0;border-bottom:1px solid #2b2b28;font-size:calc(34px*var(--k));color:var(--tx)">%s</div>' % esc(x) for x in shot)
        inner += '<div class="card chk m" style="font-weight:500">%s</div>' % rows
    if source:
        inner += '<div class="src chk">Quelle: %s</div>' % esc(source)
    return _slide(inner + _cue(cue) + '</div>', 'proof')


_CHECK = ('<svg viewBox="0 0 40 40" style="width:calc(46px*var(--k));height:calc(46px*var(--k));flex:none;margin-top:calc(4px*var(--k))">'
          '<path d="M6 21l10 10L34 9" fill="none" stroke="#ffab00" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg>')


def s_memo(lines, head='Dein Merkzettel', label='ZUM SPEICHERN', cta=''):
    """Merkzettel-Folie mit Haekchenzeilen (3 bis 5). Kein Sog-Satz."""
    rows = ''.join('<div class="chk" style="display:flex;gap:calc(28px*var(--k));margin-top:calc(34px*var(--k));'
                   'font-size:calc(40px*var(--k));line-height:1.3;color:var(--tx)">%s<div>%s</div></div>' % (_CHECK, esc(x)) for x in lines)
    inner = (_label(label) + '<div class="grow"><div class="h1 chk" style="font-size:calc(72px*var(--k))">%s</div>%s' % (esc(head), rows))
    if cta:
        inner += '<div class="m chk" style="font-weight:700;color:var(--acc);font-size:calc(34px*var(--k));margin-top:calc(48px*var(--k))">%s</div>' % esc(cta)
    return _slide(inner + '</div>', 'memo')


def s_mail(sender, subject, body, tag='', note='', cue='', label=''):
    """Betrugsmail als Karte: Absender, Betreff, Text; tag = Schlagwort, note = Einordnung."""
    inner = _label(label) + '<div class="grow">'
    if tag:
        inner += '<div class="m chk" style="font-weight:800;color:var(--acc);font-size:calc(44px*var(--k));margin-bottom:calc(28px*var(--k))">%s</div>' % esc(tag)
    inner += ('<div class="card chk"><div class="m" style="font-weight:700;font-size:calc(30px*var(--k));color:var(--tx)">%s</div>'
              '<div class="m" style="font-weight:500;font-size:calc(28px*var(--k));color:var(--meta);margin-top:calc(8px*var(--k));'
              'padding-bottom:calc(22px*var(--k));border-bottom:1px solid #2b2b28">%s</div>'
              '<div style="font-size:calc(%dpx*var(--k));line-height:1.45;color:var(--sub);margin-top:calc(24px*var(--k))">%s</div></div>'
              % (esc(sender), esc(subject), _fs(body, 36, 30, 120, 360), esc(body)))
    if note:
        inner += '<div class="p chk" style="font-size:calc(34px*var(--k));margin-top:calc(30px*var(--k));color:var(--tx)">%s</div>' % esc(note)
    return _slide(inner + _cue(cue) + '</div>', 'mail')


def s_chat(lines, tag='', note='', cue='', label='', caption='Nachgestellt, so lief es'):
    """Chat: lines = [('er', 'Text'), ('ich', 'Text')]; tag = Schlagwort, note = Einordnung."""
    inner = _label(label) + '<div class="grow">'
    if tag:
        inner += '<div class="m chk" style="font-weight:800;color:var(--acc);font-size:calc(44px*var(--k));margin-bottom:calc(26px*var(--k))">%s</div>' % esc(tag)
    for who, text in lines:
        me = who in ('ich', 'me')
        inner += ('<div class="chk" style="align-self:%s;max-width:82%%;margin-top:calc(18px*var(--k));padding:calc(24px*var(--k)) calc(32px*var(--k));'
                  'border-radius:28px;font-size:calc(36px*var(--k));line-height:1.35;%s">%s</div>'
                  % ('flex-end' if me else 'flex-start',
                     'background:#ffab00;color:#000' if me else 'background:#1b1b19;color:var(--tx)', esc(text)))
    if caption:
        inner += '<div class="src chk">%s</div>' % esc(caption)
    if note:
        inner += '<div class="p chk" style="font-size:calc(36px*var(--k));margin-top:calc(30px*var(--k));color:var(--tx)">%s</div>' % esc(note)
    return _slide(inner + _cue(cue) + '</div>', 'chat')


def s_list(head, items, label='', cta='', source=''):
    """Nummerierte Liste (Einzelbild oder Folie)."""
    rows = ''.join('<div class="chk" style="display:flex;gap:calc(30px*var(--k));margin-top:calc(30px*var(--k));align-items:baseline">'
                   '<div class="m" style="font-weight:800;color:var(--acc);font-size:calc(54px*var(--k));min-width:calc(62px*var(--k))">%d</div>'
                   '<div style="font-size:calc(38px*var(--k));line-height:1.3;color:var(--tx)">%s</div></div>' % (i, esc(x))
                   for i, x in enumerate(items, 1))
    inner = _label(label) + '<div class="grow"><div class="h1 chk" style="font-size:calc(%dpx*var(--k))">%s</div>%s' % (_fs(head, 72, 54, 20, 70), esc(head), rows)
    if source:
        inner += '<div class="src chk">Quelle: %s</div>' % esc(source)
    if cta:
        inner += '<div class="m chk" style="font-weight:700;color:var(--acc);font-size:calc(34px*var(--k));margin-top:calc(44px*var(--k))">%s</div>' % esc(cta)
    return _slide(inner + '</div>', 'list')


def s_vs(left_head, left_items, right_head, right_items, title='', cta='', label=''):
    """Gegenueberstellung in zwei Spalten (Frueher ich / Heute ich)."""
    def col(h, items, on):
        rows = ''.join('<div style="font-size:calc(34px*var(--k));line-height:1.3;margin-top:calc(26px*var(--k));color:%s">%s</div>'
                       % ('var(--tx)' if on else 'var(--sub)', esc(x)) for x in items)
        return ('<div class="chk" style="flex:1;padding:calc(34px*var(--k));border-radius:22px;border:2px solid %s">'
                '<div class="m" style="font-weight:800;font-size:calc(40px*var(--k));color:%s">%s</div>%s</div>'
                % ('#ffab00' if on else '#2b2b28', 'var(--acc)' if on else 'var(--meta)', esc(h), rows))
    inner = _label(label) + '<div class="grow">'
    if title:
        inner += '<div class="h1 chk" style="font-size:calc(%dpx*var(--k));margin-bottom:calc(40px*var(--k))">%s</div>' % (_fs(title, 68, 52, 20, 70), esc(title))
    inner += '<div style="display:flex;gap:calc(26px*var(--k))">%s%s</div>' % (col(left_head, left_items, False), col(right_head, right_items, True))
    if cta:
        inner += '<div class="m chk" style="font-weight:700;color:var(--acc);font-size:calc(34px*var(--k));margin-top:calc(44px*var(--k))">%s</div>' % esc(cta)
    return _slide(inner + '</div>', 'vs')


def s_bingo(title, cells, cta='', label='', cols=3):
    """Bingo-Raster (9 oder 16 Felder), kurze Saetze je Feld."""
    grid = ''.join('<div style="border:2px solid #2b2b28;border-radius:16px;display:flex;align-items:center;justify-content:center;'
                   'text-align:center;padding:calc(14px*var(--k));font-family:Montserrat;font-weight:700;'
                   'font-size:calc(%dpx*var(--k));line-height:1.2;color:var(--tx);aspect-ratio:1">%s</div>' % (30 if cols == 3 else 23, esc(c))
                   for c in cells)
    inner = (_label(label) + '<div class="grow"><div class="h1 chk" style="font-size:calc(%dpx*var(--k));margin-bottom:calc(36px*var(--k))">%s</div>'
             '<div class="chk" style="display:grid;grid-template-columns:repeat(%d,1fr);gap:calc(14px*var(--k))">%s</div>'
             % (_fs(title, 66, 50, 20, 70), esc(title), cols, grid))
    if cta:
        inner += '<div class="m chk" style="font-weight:700;color:var(--acc);font-size:calc(34px*var(--k));margin-top:calc(36px*var(--k))">%s</div>' % esc(cta)
    return _slide(inner + '</div>', 'bingo')


_DOWN = ('<svg viewBox="0 0 24 40" style="width:calc(22px*var(--k));height:calc(30px*var(--k));display:block;flex:none;'
         'margin:calc(8px*var(--k)) 0 calc(8px*var(--k)) calc(29px*var(--k))"><path d="M12 2v32M4 26l8 9 8-9" fill="none" '
         'stroke="#9C9C96" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/></svg>')


def s_flow(title, steps, foot='', cta='', label='', source=''):
    """Ablauf mit Pfeilen (Visueller Post): steps = [(Schritt, Warnsignal), ...], 4 bis 6 Schritte.
    Schritt in Montserrat, Warnsignal klein in Libre Baskerville darunter; Pfeile zwischen den Schritten."""
    rows = []
    for i, (st, warn) in enumerate(steps, 1):
        r = ('<div class="chk" style="display:flex;gap:calc(26px*var(--k));align-items:flex-start">'
             '<div class="m" style="flex:none;width:calc(80px*var(--k));height:calc(80px*var(--k));border:2px solid #2b2b28;'
             'border-radius:50%%;display:flex;align-items:center;justify-content:center;font-weight:800;'
             'font-size:calc(36px*var(--k));color:var(--tx)">%d</div><div style="flex:1">'
             '<div class="m" style="font-weight:700;font-size:calc(34px*var(--k));line-height:1.22;color:var(--tx)">%s</div>'
             % (i, re.sub(r'(\d) (€|\$)', '\\1\u00a0\\2', esc(st))))
        if warn:
            r += ('<div style="font-size:calc(27px*var(--k));line-height:1.35;color:var(--sub);margin-top:calc(8px*var(--k))">'
                  'Warnsignal: %s</div>' % esc(warn))
        rows.append(r + '</div></div>')
    inner = (_label(label) + '<div class="grow"><div class="h1 chk" style="font-size:calc(%dpx*var(--k));margin-bottom:calc(40px*var(--k))">%s</div>'
             % (_fs(title, 66, 50, 20, 70), esc(title)) + _DOWN.join(rows))
    if foot:
        inner += '<div class="p chk" style="font-size:calc(32px*var(--k));margin-top:calc(34px*var(--k));color:var(--tx)">%s</div>' % esc(foot)
    if source:
        inner += '<div class="src chk">%s</div>' % esc(source)
    if cta:
        inner += '<div class="m chk" style="font-weight:700;color:var(--acc);font-size:calc(32px*var(--k));margin-top:calc(30px*var(--k))">%s</div>' % esc(cta)
    return _slide(inner + '</div>', 'flow')


def s_question(question, kicker='Hand aufs Herz', cta='', label=''):
    """Frage an die Zielgruppe als Einzelbild."""
    inner = (_label(label) + '<div class="grow"><div class="m chk" style="font-weight:800;color:var(--acc);font-size:calc(46px*var(--k));'
             'margin-bottom:calc(34px*var(--k))">%s</div><div class="h1 chk" style="font-size:calc(%dpx*var(--k))">%s</div>'
             % (esc(kicker), _fs(question, 92, 62, 30, 120), esc(question)))
    if cta:
        inner += '<div class="p chk" style="font-size:calc(38px*var(--k));margin-top:calc(48px*var(--k));color:var(--tx)">%s</div>' % esc(cta)
    return _slide(inner + '</div>', 'question')


def s_cta(text, sub='', label=''):
    """Letzte Folie: genau ein CTA, wortgleich mit dem Ende der Caption."""
    inner = _label(label) + '<div class="grow"><div class="h1 chk" style="font-size:calc(%dpx*var(--k))">%s</div>' % (_fs(text, 84, 60, 30, 110), esc(text))
    if sub:
        inner += '<div class="p chk" style="font-size:calc(38px*var(--k));margin-top:calc(40px*var(--k))">%s</div>' % esc(sub)
    return _slide(inner + '</div>', 'cta')


def s_story(head, text='', cta='', label=''):
    """Story 1080x1920."""
    inner = _label(label) + '<div class="grow"><div class="h1 chk" style="font-size:calc(%dpx*var(--k))">%s</div>' % (_fs(head, 108, 76, 30, 110), esc(head))
    if text:
        inner += '<div class="p chk" style="font-size:calc(46px*var(--k));margin-top:calc(50px*var(--k))">%s</div>' % esc(text)
    if cta:
        inner += '<div class="m chk" style="font-weight:700;color:var(--acc);font-size:calc(44px*var(--k));margin-top:calc(70px*var(--k))">%s</div>' % esc(cta)
    return _slide(inner + '</div>', 'story', w=1080, h=1920)


def build(name, slides, numbers=True):
    """Rendert Folien nach <OUT>/<name>/<name>-01.png ... und prueft Schrift, Ueberlauf und Lage."""
    if isinstance(slides, dict):
        slides = [slides]
    n = len(slides)
    pages = []
    for i, s in enumerate(slides, 1):
        pad = PAD if s['h'] <= 1350 else 110
        left = '%d/%d' % (i, n) if (numbers and n > 1) else ''
        pages.append(dict(html=page_html(s['inner'], s['w'], s['h'], pad, extra_css=s.get('css', ''), foot_left=left),
                          w=s['w'], h=s['h']))
    return render(name, pages)


def sheet(name, cols=4):
    """Baut eine Uebersicht aller Bilder von <name>: <OUT>/<name>/<name>-sheet.png."""
    d = os.path.join(_out(), name)
    pngs = sorted(p for p in glob.glob(os.path.join(d, name + '-[0-9][0-9].png')))
    if not pngs:
        raise RuntimeError('Keine Bilder fuer %s gefunden.' % name)
    rows = (len(pngs) + cols - 1) // cols
    tw, th = 400, 500
    w, h = cols * (tw + 20) + 20, rows * (th + 20) + 20
    imgs = ''.join('<img src="file://%s" style="width:%dpx;height:%dpx;object-fit:contain;margin:10px;background:#111">' % (p, tw, th) for p in pngs)
    doc = ('<!doctype html><html><body style="margin:0;background:#222"><div class="page" style="width:%dpx;height:%dpx;'
           'padding:10px;display:flex;flex-wrap:wrap;align-content:flex-start">%s</div></body></html>' % (w, h, imgs))
    out = os.path.join(d, name + '-sheet')
    os.makedirs(out, exist_ok=True)
    res = render(os.path.join(name, name + '-sheet'), [dict(html=doc, w=w, h=h, fit=False)], quiet=True)
    final = os.path.join(d, name + '-sheet.png')
    os.replace(res[0]['png'], final)
    for f in glob.glob(os.path.join(out, '*')):
        os.remove(f)
    os.rmdir(out)
    print('Uebersicht:', final)
    return final
