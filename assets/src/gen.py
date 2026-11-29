#!/usr/bin/env python3
"""Draws six squad-ops logo options as pixel art and has Aseprite build and export them.

Each option is a 32x32 icon (exported at 32x = 1024 px) and a 192x48 banner (exported at
10x = 1920x480). Layers are kept in the .aseprite sources so they can be edited by hand.
"""
import math, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'out')
ASE = os.environ.get('ASEPRITE', '/Applications/Aseprite.app/Contents/MacOS/aseprite')
os.makedirs(OUT, exist_ok=True)


# ---------- canvas ----------
class Layer:
    def __init__(s, w, h, name):
        s.w, s.h, s.name = w, h, name
        s.px = [[None] * w for _ in range(h)]

    def set(s, x, y, c):
        if 0 <= x < s.w and 0 <= y < s.h:
            s.px[y][x] = c

    def get(s, x, y):
        return s.px[y][x] if 0 <= x < s.w and 0 <= y < s.h else None

    def rect(s, x, y, w, h, c):
        for yy in range(y, y + h):
            for xx in range(x, x + w):
                s.set(xx, yy, c)

    def mask(s, m, c, ox=0, oy=0):
        for (x, y) in m:
            s.set(x + ox, y + oy, c)

    def line(s, x0, y0, x1, y1, c, dash=0):
        dx, dy = abs(x1 - x0), -abs(y1 - y0)
        sx, sy = (1 if x0 < x1 else -1), (1 if y0 < y1 else -1)
        err, i = dx + dy, 0
        while True:
            if not dash or (i // dash) % 2 == 0:
                s.set(x0, y0, c)
            if x0 == x1 and y0 == y1:
                break
            e2 = 2 * err
            if e2 >= dy:
                err += dy; x0 += sx
            if e2 <= dx:
                err += dx; y0 += sy
            i += 1


class Design:
    def __init__(s, w, h, palette):
        s.w, s.h, s.palette, s.layers = w, h, palette, []

    def layer(s, name):
        l = Layer(s.w, s.h, name)
        s.layers.append(l)
        return l

    def flat(s):
        out = [[None] * s.w for _ in range(s.h)]
        for l in s.layers:
            for y in range(s.h):
                for x in range(s.w):
                    if l.px[y][x] is not None:
                        out[y][x] = l.px[y][x]
        return out

    def write(s, name):
        txt = os.path.join(OUT, name + '.txt')
        with open(txt, 'w') as f:
            f.write(f'{s.w} {s.h}\n')
            f.write(' '.join(f'{k}={v}FF' for k, v in s.palette.items()) + '\n')
            for l in s.layers:
                f.write(f'LAYER {l.name}\n')
                for row in l.px:
                    f.write(''.join(c if c else '.' for c in row) + '\n')
        src = os.path.join(OUT, name + '.aseprite')
        run([ASE, '-b', '--script-param', f'data={txt}', '--script-param', f'out={src}',
             '--script', os.path.join(HERE, 'build.lua')])
        os.remove(txt)
        return src


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        raise SystemExit(f'failed: {cmd}\n{r.stdout}\n{r.stderr}')


def export(src, png, scale):
    run([ASE, '-b', src, '--scale', str(scale), '--save-as', png])


# ---------- shapes ----------
def inside(pts, x, y):
    n, j, c = len(pts), len(pts) - 1, False
    for i in range(n):
        xi, yi = pts[i]; xj, yj = pts[j]
        if (yi > y) != (yj > y) and x < (xj - xi) * (y - yi) / (yj - yi) + xi:
            c = not c
        j = i
    return c


def poly(pts, w, h):
    return {(x, y) for y in range(h) for x in range(w) if inside(pts, x + .5, y + .5)}


def disc(cx, cy, r, w, h):
    return {(x, y) for y in range(h) for x in range(w) if (x + .5 - cx) ** 2 + (y + .5 - cy) ** 2 <= r * r}


def erode(m):
    return {(x, y) for (x, y) in m if all(p in m for p in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)))}


def rounded(w, h, cut):
    """A w x h block with its corners cut by the row pattern `cut` (e.g. [3, 2, 1])."""
    m = set()
    for y in range(h):
        for x in range(w):
            k = cut[y] if y < len(cut) else cut[h - 1 - y] if h - 1 - y < len(cut) else 0
            if x >= k and x < w - k:
                m.add((x, y))
    return m


def shift(m, ox, oy):
    return {(x + ox, y + oy) for (x, y) in m}


# ---------- type ----------
def big_glyph(ch, W=11, H=15, sw=3, sh=3, chf=2, stencil=False):
    P = set()
    top, mid, bot = 0, (H - sh) // 2, H - sh
    L, R = 0, W - sw

    def bar(r0):
        for r in range(r0, r0 + sh):
            for c in range(W):
                P.add((c, r))

    def stem(c0, r0, r1):
        for r in range(r0, r1 + 1):
            for c in range(c0, c0 + sw):
                P.add((c, r))

    def cham(cx, cy, dx, dy):
        for i in range(chf):
            for j in range(chf - i):
                P.discard((cx + dx * i, cy + dy * j))

    def gap(r0):
        for r in range(r0, r0 + sh):
            P.discard((W // 2, r))

    TL, TR, BL, BR = (0, 0, 1, 1), (W - 1, 0, -1, 1), (0, H - 1, 1, -1), (W - 1, H - 1, -1, -1)
    extra, width = set(), W
    if ch == 'O':
        bar(top); bar(bot); stem(L, 0, H - 1); stem(R, 0, H - 1); cs = [TL, TR, BL, BR]; gs = [top, bot]
    elif ch == 'Q':
        bar(top); bar(bot); stem(L, 0, H - 1); stem(R, 0, H - 1); cs = [TL, TR, BL]; gs = [top, bot]
        extra = {(W, H - 2), (W + 1, H - 2), (W, H - 1), (W + 1, H - 1)}; width = W + 2
    elif ch == 'U':
        bar(bot); stem(L, 0, H - 1); stem(R, 0, H - 1); cs = [BL, BR]; gs = [bot]
    elif ch == 'D':
        bar(top); bar(bot); stem(L, 0, H - 1); stem(R, 0, H - 1); cs = [TR, BR]; gs = [top, bot]
    elif ch == 'A':
        bar(top); bar(mid); stem(L, 0, H - 1); stem(R, 0, H - 1); cs = [TL, TR]; gs = [top]
    elif ch == 'P':
        bar(top); bar(mid); stem(L, 0, H - 1); stem(R, 0, mid + sh - 1)
        cs = [TR, (W - 1, mid + sh - 1, -1, -1)]; gs = [top]
    elif ch == 'S':
        bar(top); bar(mid); bar(bot); stem(L, 0, mid + sh - 1); stem(R, mid, H - 1)
        cs = [TL, (W - 1, mid, -1, 1), (0, mid + sh - 1, 1, -1), BR]; gs = [mid]
    else:
        raise ValueError(ch)
    for c in cs:
        cham(*c)
    if stencil:
        for g in gs:
            gap(g)
    return P | extra, width


def wordmark(text, stencil=False, **kw):
    pix, x = set(), 0
    for ch in text:
        if ch == ' ':
            x += 6; continue
        g, gw = big_glyph(ch, stencil=stencil, **kw)
        pix |= shift(g, x, 0)
        x += gw + 2
    return pix, x - 2


SMALL = {
    'A': ['.#.', '#.#', '###', '#.#', '#.#'], 'C': ['.##', '#..', '#..', '#..', '.##'],
    'D': ['##.', '#.#', '#.#', '#.#', '##.'], 'E': ['###', '#..', '##.', '#..', '###'],
    'F': ['###', '#..', '##.', '#..', '#..'], 'G': ['.##', '#..', '#.#', '#.#', '.##'],
    'L': ['#..', '#..', '#..', '#..', '###'], 'N': ['#..#', '##.#', '#.##', '#..#', '#..#'],
    'O': ['###', '#.#', '#.#', '#.#', '###'], 'P': ['##.', '#.#', '##.', '#..', '#..'],
    'Q': ['.##.', '#..#', '#..#', '#.#.', '.#.#'], 'R': ['##.', '#.#', '##.', '#.#', '#.#'],
    'S': ['.##', '#..', '.#.', '..#', '##.'], 'T': ['###', '.#.', '.#.', '.#.', '.#.'],
    'U': ['#.#', '#.#', '#.#', '#.#', '###'],
}


def small(text):
    pix, x = set(), 0
    for ch in text:
        if ch == ' ':
            x += 3; continue
        rows = SMALL[ch]
        for y, row in enumerate(rows):
            for i, c in enumerate(row):
                if c == '#':
                    pix.add((x + i, y))
        x += len(rows[0]) + 1
    return pix, x - 1


TAGLINE = 'AGENT SQUADS FOR CLAUDE CODE'


# ---------- the six marks (each draws a 32x32 mark at ox, oy) ----------
def mark_flags(L, ox, oy):
    sh, fl, pole = L['shadow'], L['flags'], L['poles']

    def notch(r):
        return max(0, 3 - abs(r - 4))

    def flag(kind, fx, fy):
        for r in range(9):
            for c in range(11):
                if kind in 'AB' and c >= 11 - notch(r):
                    continue
                if kind == 'A':
                    k = 'w' if c < 5 else 'u'
                elif kind == 'B':
                    k = 'r'
                elif kind == 'C':
                    k = 'u' if r in (0, 1, 7, 8) else 'w' if r in (2, 6) else 'r'
                else:
                    k = 'y' if r in (0, 1, 7, 8) else 'u'
                if r == 8:
                    k = k.upper()
                fl.set(fx + c, fy + r, k)
                sh.set(fx + c + 1, fy + r + 1, 'n')
        for r in range(-1, 10):
            pole.set(fx - 1, fy + r, 'g')

    for kind, (fx, fy) in zip('ABCD', ((4, 6), (18, 6), (4, 18), (18, 18))):
        flag(kind, ox + fx, oy + fy)


def mark_insignia(L, ox, oy):
    W, H = 25, 29
    insets = []
    for r in range(H):
        inset = 0 if r < 13 else round(12 * ((r - 13) / (H - 13)) ** 1.7)
        insets.append(1 if r == 0 else inset)
    shield = {(x, y) for y in range(H) for x in range(insets[y], W - insets[y])}
    e1 = erode(shield); e3 = erode(erode(e1))
    sx, sy = ox + 3, oy + 1
    L['shield'].mask(shield - e1, 'k', sx, sy)
    L['shield'].mask(e1 - e3, 'G', sx, sy)
    L['shield'].mask(e3, 'f', sx, sy)
    star = ['...#...', '..###..', '#######', '.#####.', '..###..', '.##.##.', '.#...#.']
    for y, row in enumerate(star):
        for x, c in enumerate(row):
            if c == '#':
                L['emblem'].set(sx + 9 + x, sy + 3 + y, 'Y')
    for k in range(4):
        half, a = 5, 11 + 3 * k
        for x in range(-half, half + 1):
            y = a + (half - abs(x))
            for t in range(2):
                if (x + 12, y + t) in e3:
                    L['emblem'].set(sx + 12 + x, sy + y + t, 'G')


def mark_formation(L, ox, oy):
    node = {(1, 0), (2, 0), (0, 1), (1, 1), (2, 1), (3, 1), (0, 2), (1, 2), (2, 2), (3, 2), (1, 3), (2, 3)}
    hole = {(1, 1), (2, 1), (1, 2), (2, 2)}
    lead, sq = (14, 7), [(8, 15), (20, 15), (2, 23), (26, 23)]
    c = lambda p: (ox + p[0] + 1, oy + p[1] + 1)
    links = [(lead, sq[0]), (lead, sq[1]), (sq[0], sq[2]), (sq[1], sq[3])]
    for a, b in links:
        L['links'].line(*c(a), *c(b), 'l')
    L['links'].line(*c(sq[0]), *c(sq[1]), 'l', dash=1)
    L['nodes'].mask(node, 'a', ox + lead[0], oy + lead[1])
    L['nodes'].mask(hole, 'A', ox + lead[0], oy + lead[1])
    for p in sq:
        L['nodes'].mask(node, 't', ox + p[0], oy + p[1])
        L['nodes'].mask(hole, 'b', ox + p[0], oy + p[1])


def mark_monogram(L, ox, oy):
    ring = disc(16, 16, 14.6, 32, 32) - disc(16, 16, 12.6, 32, 32)
    L['badge'].mask(ring, 's', ox, oy)
    pix, w = wordmark('SO', stencil=True, W=9, H=12, sw=3, sh=2, chf=2)
    L['letters'].mask(pix, 's', ox + 16 - (w + 1) // 2 + 1, oy + 9)
    L['letters'].rect(ox + 13, oy + 23, 6, 1, 'r')


def mark_tags(L, ox, oy):
    def tag(x0, y0, w, h, base, hi, lo, layer):
        m = rounded(w, h, [3, 1, 1])
        inner = erode(m)
        layer.mask(m, 'o', ox + x0, oy + y0)
        for (x, y) in inner:
            k = base
            if (x, y - 1) not in inner or (x - 1, y) not in inner:
                k = hi
            elif (x, y + 1) not in inner or (x + 1, y) not in inner:
                k = lo
            layer.set(ox + x0 + x, oy + y0 + y, k)
        for (x, y) in ((3, h // 2 - 1), (4, h // 2 - 1), (3, h // 2), (4, h // 2)):
            layer.set(ox + x0 + x, oy + y0 + y, 'o')

    tag(5, 6, 26, 15, 'm', 'M', 'd', L['back'])
    tag(1, 13, 28, 16, 's', 'h', 'd', L['front'])
    for i, (x, y) in enumerate([(4, 19), (4, 17), (3, 15), (3, 13), (2, 11), (2, 9), (2, 7), (2, 5), (3, 3), (4, 1)]):
        if i:
            L['chain'].set(ox + x, oy + y, 'c')
    for line, (tx, ty) in (('SQUAD', (8, 16)), ('OPS', (8, 22))):
        pix, _ = small(line)
        for (x, y) in pix:
            L['stamp'].set(ox + tx + x, oy + ty + y, 'e')
        for (x, y) in pix:
            if (x, y + 1) not in pix:
                L['stamp'].set(ox + tx + x, oy + ty + y + 1, 'h')


AGENT = ['..ooo..', '.oHHHo.', 'oHHHHSo', 'oiVVVVo', 'oHHHHSo', '.ooooo.', 'oBBBBso', 'oBBBBso', '.oBoso.', '.oo.oo.']
LEAD = ['...oooo...', '..oHHHHo..', '.oHHHHHSo.', 'oiVVVVVVVo', 'oHHHHHHHSo', '.oooooooo.', 'oBBBBBBBso',
        'oBBBBBBBso', 'oBBBBBBBso', 'oBBBBBBBso', '.oBBo.oBso', '.oBBo.oBso', '.oooo.oooo']


def mark_agents(L, ox, oy):
    def sprite(rows, x0, y0, visor, head, hshade, body, bshade, layer):
        for y, row in enumerate(rows):
            for x, c in enumerate(row):
                k = {'o': 'o', 'V': visor, 'H': head, 'S': hshade, 'B': body, 's': bshade, 'i': 'i'}.get(c)
                if k:
                    layer.set(ox + x0 + x, oy + y0 + y, k)

    shadow = {(x, y) for (x, y) in disc(16, 29.5, 7.5, 32, 32) if 28 <= y <= 30}
    L['ground'].mask(shadow, 'g', ox, oy)
    for (x, visor) in ((1, 'u'), (8, 'r'), (17, 'w'), (24, 'y')):
        sprite(AGENT, x, 7, visor, 'h', 'k', 'q', 'z', L['squad'])
    sprite(LEAD, 11, 16, 'a', 'H', 'K', 'Q', 'Z', L['lead'])


OPTIONS = [
    dict(key='flags', name='Signal flags',
         note='The four signal flags for Alpha, Bravo, Charlie and Delta. Colourful, nautical rather than military, and the phonetic link is real.',
         pal=dict(b='14233B', n='0C1626', g='7E8FAB', w='F1EEE4', W='C9CDD6', u='2463C4', U='1A4C99',
                  r='D2343C', R='A32830', y='F4C430', Y='C99A1E', t='8FA3C2', x='F1EEE4'),
         layers=['shadow', 'poles', 'flags'], draw=mark_flags, word='x', tag='t', stencil=False,
         strip=['u', 'r', 'w', 'y']),
    dict(key='insignia', name='Insignia',
         note='A shield with a star for the lead and four chevrons for the squads. Reads as a badge or patch; the most "special forces".',
         pal=dict(b='2E3A2B', k='161D15', G='D9A441', f='222C20', Y='F3D27C', x='D9A441', t='C2BD9B'),
         layers=['shield', 'emblem'], draw=mark_insignia, word='x', tag='t', stencil=True),
    dict(key='formation', name='Formation',
         note='A lead and four squads in a wedge on a map grid. Calm, technical, closest to a developer tool.',
         pal=dict(b='0E1B20', d='1A3138', l='2F6E74', a='FFB547', A='FFE3A8', t='45D4CC', x='E4F2EF', T='45D4CC'),
         layers=['links', 'nodes'], draw=mark_formation, word='x', tag='T', stencil=False, grid=True),
    dict(key='monogram', name='Stencil monogram',
         note='"SO" in stencil letters in a ring, one red bar. Minimal and typographic; the most corporate.',
         pal=dict(b='15171B', s='E6DCC3', r='E2483A', t='8C9098', x='E6DCC3'),
         layers=['badge', 'letters'], draw=mark_monogram, word='x', tag='t', stencil=True),
    dict(key='tags', name='Dog tags',
         note='A pair of stamped tags on a bead chain. An object rather than a symbol, with a crafted, tactile feel.',
         pal=dict(b='1C2633', o='0E141C', m='77828F', M='9AA4B0', d='6A7581', s='B9C2CC', h='E5EAEF',
                  e='5E6976', c='A9B3BE', x='DDE4EA', t='8A97A6'),
         layers=['back', 'chain', 'front', 'stamp'], draw=mark_tags, word='x', tag='t', stencil=False),
    dict(key='agents', name='The squad',
         note='Five little agents: the lead in front with an amber visor, the squads behind with visors in the flag colours. A mascot; the friendliest.',
         pal=dict(b='1E1A2B', g='2A2440', o='0F0C18', h='B9BFCB', k='949BAA', q='8C93A3', z='6B7283', H='F2F4F7', K='C9CED7', Q='D7DBE2', Z='A9AFBB', i='FFFFFF',
                  u='3B7BE0', r='E2484F', w='F1EEE4', y='F4C430', a='FFB547', s='3E3858', x='F1EEE4', t='A79FC0'),
         layers=['ground', 'squad', 'lead'], draw=mark_agents, word='x', tag='t', stencil=False, stars=True),
]


def build(opt):
    pal = opt['pal']
    # icon
    d = Design(32, 32, pal)
    bg = d.layer('background')
    bg.mask(rounded(32, 32, [3, 2, 1]), 'b')
    if opt.get('grid'):
        for (x, y) in rounded(32, 32, [3, 2, 1]):
            if x % 4 == 2 and y % 4 == 2:
                bg.set(x, y, 'd')
    L = {n: d.layer(n) for n in opt['layers']}
    opt['draw'](L, 0, 0)
    icon_src = d.write(f"{opt['key']}-icon")
    export(icon_src, os.path.join(OUT, f"{opt['key']}-icon.png"), 32)
    # banner
    BW, BH = 192, 48
    b = Design(BW, BH, pal)
    bg = b.layer('background')
    bg.rect(0, 0, BW, BH, 'b')
    if opt.get('grid'):
        for y in range(BH):
            for x in range(BW):
                if x % 4 == 2 and y % 4 == 2:
                    bg.set(x, y, 'd')
    if opt.get('stars'):
        for (x, y) in ((70, 5), (101, 41), (150, 9), (171, 37), (183, 15), (9, 40), (128, 3), (160, 44)):
            bg.set(x, y, 's')
    word, ww = wordmark('SQUAD OPS', stencil=opt['stencil'])
    tag, tw = small(TAGLINE)
    total = 32 + 10 + max(ww, tw)
    x0 = (BW - total) // 2
    L = {n: b.layer(n) for n in opt['layers']}
    opt['draw'](L, x0, 8)
    text = b.layer('wordmark')
    text.mask(word, opt['word'], x0 + 42, 11)
    text.mask(tag, opt['tag'], x0 + 42, 31)
    if opt.get('strip'):
        seg = BW // len(opt['strip'])
        for i, k in enumerate(opt['strip']):
            bg.rect(i * seg, BH - 2, seg, 2, k)
    banner_src = b.write(f"{opt['key']}-banner")
    export(banner_src, os.path.join(OUT, f"{opt['key']}-banner.png"), 10)
    return d, b


def sheet(results):
    W, H = 192 + 8 + 32, len(results) * 52
    pal = {}
    s = Design(W, H, {})
    lay = s.layer('sheet')
    keys = iter('ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789!#$%&*+-/:;<>?@^_~')
    cmap = {}
    for i, (opt, (icon, banner)) in enumerate(results):
        for (src, ox) in ((banner, 0), (icon, 200)):
            for y, row in enumerate(src.flat()):
                for x, k in enumerate(row):
                    if k is None:
                        continue
                    hexv = opt['pal'][k]
                    if hexv not in cmap:
                        cmap[hexv] = next(keys)
                        pal[cmap[hexv]] = hexv
                    lay.set(ox + x, i * 52 + y, cmap[hexv])
    s.palette = pal
    src = s.write('sheet')
    export(src, os.path.join(OUT, 'sheet.png'), 3)


if __name__ == '__main__':
    results = [(o, build(o)) for o in OPTIONS]
    sheet(results)
    print('done:', OUT)
