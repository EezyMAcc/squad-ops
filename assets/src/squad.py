#!/usr/bin/env python3
"""The squad: a polished, animated version of logo option 6.

Builds, through Aseprite:
  squad-icon      33x33, static, exported at 31x  (1023 px), for the plugin listing
  squad-banner    192x72, static frame,  exported at 10x (1920x720 PNG)
  squad-banner    192x72, 32 frames,     exported at 10x as an animated GIF (shimmer, glints, bob)
"""
import os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'squad-out')
ASE = os.environ.get('ASEPRITE', '/Applications/Aseprite.app/Contents/MacOS/aseprite')
os.makedirs(OUT, exist_ok=True)
sys.argv = [sys.argv[0], OUT]
sys.path.insert(0, HERE)
from gen import Layer, wordmark, small, disc, rounded  # noqa: E402

PAL = {
    # background, stars
    '0': '17142B', '1': '1A1631', '2': '1E1937', 'J': '241E42', 'I': '2A2350', '3': '3B3560', '4': '8F86C2', '5': 'FFFFFF',
    # outline, helmet, suit, boots, shadow
    'o': '110E1C', 'H': 'F7F8FC', 'h': 'D3D8E4', 'k': '9AA1B5',
    'L': '737A99', 'S': '545A76', 's': '3B3F57', 'd': '2A2639', 'f': '0F0C1A',
    # visors: alpha blue, bravo red, charlie mint, delta yellow, lead amber (base, light, shade)
    'u': '3B7BE0', 'U': '93BEFF', 'j': '21468A',
    'r': 'E2484F', 'R': 'FF9DA3', 'e': '8C2330',
    't': '36CFA0', 'T': 'A8F5DC', 'n': '1C7559',
    'y': 'F4C430', 'Y': 'FFE69A', 'z': 'A47A10',
    'a': 'FF9F3D', 'A': 'FFD39E', 'q': 'A85A12',
    # props
    'm': 'C5CAD8', 'c': '9FE6FF', 'p': 'F2EAD3', 'P': 'B5AB91',
    # wordmark, tagline
    '6': 'E9E3F8', '7': 'CEC4EC', '8': 'A898D8', '9': '5B4B91', 'E': 'F8F5FF', 'G': '8A76C8', 'K': 'A99FCB', 'M': '453D6B', 'N': '8F86C2',
}

DUDE = ['...ooooo...', '..oHHhhko..', '.oHhhhhhko.', 'oHhhhhhhhko', 'oVWWVVVVVvo', 'oVgVVVVVVvo',
        'ovvvvvvvvvo', '.ohhhhhhko.', '..ooooooo..', '.oLSSCSSso.', 'oLLSSCSSsso', 'oLSSSSSSSso',
        '.ooSSSSSoo.', '..obbobbo..', '..ooo.ooo..']
LEAD = ['......o......', '.....oAo.....', '......o......', '....ooooo....', '..ooHHhhhoo..',
        '.oHHhhhhhhko.', '.oHhhhhhhhko.', 'oVWWVVVVVVVvo', 'oVgVVVVVVVVvo', 'ovvvvvvvvvvvo',
        '.ohhhhhhhhko.', '..oaaaaaaao..', '.oLSSSCSSSsaa', 'oLLSSSCSSSsso', 'oLSSSSSSSSSso',
        '.ooSSSSSSSoo.', '..obbbobbbo..', '..oooo.oooo..']
LEAD_FLUTTER = {12: '.oLSSSCSSSso.', 13: 'oLLSSSCSSSsaa'}
MINI = ['..ooooo..', '.oHhhhko.', 'oHhhhhhko', 'oVWVVVVvo', 'oVgVVVVvo', 'ovvvvvvvo', '.ohhhhko.',
        '..ooooo..', '.oLSCSso.', 'oLSSCSSso', '.ooSSSoo.', '..oo.oo..']
PROPS = {
    'magnifier': ['.oo.', 'occo', 'occo', '.oom', '...m'],
    'clipboard': ['.mm.', 'oppo', 'oPPo', 'oppo', 'oooo'],
    'wrench': ['m.m.', 'mmm.', '.m..', '.m..', '.m..'],
    'stopwatch': ['.mm.', 'oooo', 'oppo', 'opmo', '.oo.'],
}
SQUADS = [('u', 'U', 'j', 'magnifier'), ('r', 'R', 'e', 'clipboard'), ('t', 'T', 'n', 'wrench'), ('y', 'Y', 'z', 'stopwatch')]


def paint(layer, rows, x0, y0, visor, flip=False):
    base, light, shade = visor
    m = {'o': 'o', 'H': 'H', 'h': 'h', 'k': 'k', 'V': base, 'W': light, 'v': shade, 'g': '5', 'L': 'L',
         'S': 'S', 's': 's', 'C': base, 'b': 'd', 'A': 'A', 'a': 'a', 'm': 'm', 'c': 'c', 'p': 'p', 'P': 'P'}
    for y, row in enumerate(rows):
        if flip:
            row = row[::-1]
        for x, ch in enumerate(row):
            if ch in m:
                layer.set(x0 + x, y0 + y, m[ch])


def sparkle(layer, x, y, size, core='5', arm='4'):
    if size <= 0:
        return
    layer.set(x, y, core)
    for d in range(1, size + 1):
        k = core if d == 1 and size > 1 else arm
        for (dx, dy) in ((d, 0), (-d, 0), (0, d), (0, -d)):
            layer.set(x + dx, y + dy, k)


def glow(layer, cx, cy, rx, ry, dither=True):
    for y in range(layer.h):
        for x in range(layer.w):
            d = ((x + .5 - cx) / rx) ** 2 + ((y + .5 - cy) / ry) ** 2
            if d < 0.45 or (dither and d < 0.6 and (x + y) % 2 == 0):
                layer.set(x, y, 'I')
            elif d < 0.85 or (dither and d < 1 and (x + y) % 2 == 0):
                layer.set(x, y, 'J')


def shadow(layer, cx, y, w):
    for (x, yy) in disc(cx, y + 1, w / 2, 400, 400):
        if y <= yy <= y + 1:
            layer.set(x, yy, 'f')


def background(layer, w, h, rounded_cut=None):
    keep = rounded(w, h, rounded_cut) if rounded_cut else {(x, y) for x in range(w) for y in range(h)}
    b1, b2 = h // 3, 2 * h // 3
    for (x, y) in keep:
        k = '0' if y < b1 else '1' if y < b2 else '2'
        if y in (b1 - 1, b2 - 1) and (x + y) % 2 == 0:
            k = '1' if y == b1 - 1 else '2'
        layer.set(x, y, k)


def styled_wordmark(fill, under, x0, y0, band=None):
    pix, _ = wordmark('SQUAD OPS')
    pix = {(x + x0, y + y0) for (x, y) in pix}
    ext = {(x, y + d) for (x, y) in pix for d in (1, 2)} - pix
    body = pix | ext
    edge = {(x + dx, y + dy) for (x, y) in body for dx in (-1, 0, 1) for dy in (-1, 0, 1)} - body
    under.mask(edge, 'o')

    def lit(x, y):
        if band is None:
            return None
        d = (x - (y - y0) * 0.6) - band
        return 'core' if 0 <= d < 2.5 else 'edge' if (2.5 <= d < 4.5 or -2 <= d < 0) else None

    for (x, y) in ext:
        under.set(x, y, 'G' if lit(x, y) else '9')
    for (x, y) in pix:
        r = y - y0
        k = '6' if r < 6 else '7' if r < 11 else '8'
        k = {'core': '5', 'edge': 'E'}.get(lit(x, y), k)
        fill.set(x, y, k)


def tagline(layer, cx, y):
    pix, w = small('AGENT SQUADS FOR CLAUDE CODE')
    x0 = cx - w // 2
    layer.mask(pix, 'K', x0, y)
    for side in (-1, 1):
        a = x0 - 6 if side < 0 else x0 + w + 5
        for i in range(16):
            layer.set(a + side * i, y + 2, 'M')
        sparkle(layer, a + side * -1 + side, y + 2, 1, core='N', arm='N')


# ---------- banner ----------
BW, BH, FRAMES, MS = 192, 72, 32, 70
STARS = [(9, 7), (31, 22), (44, 6), (19, 41), (6, 60), (37, 67), (63, 3), (150, 5), (176, 12), (186, 33), (161, 47),
         (182, 64), (141, 68), (120, 4), (80, 66), (104, 69), (13, 25), (171, 27)]
BRIGHT = [(26, 14), (167, 8), (178, 52), (14, 52)]
SPARKLES = [((22, 30), 0), ((169, 21), 10), ((156, 60), 20), ((34, 56), 5)]
DUDE_X, LEAD_X, BASE, LEAD_BASE = [57, 73, 107, 123], 89, 26, 28


def banner_frame(layers, f, animated):
    bg, fx, back, front, word_under, word, text = layers
    background(bg, BW, BH)
    glow(bg, 95.5, 20, 58, 19)
    for (x, y) in STARS:
        bg.set(x, y, '3')
    for (x, y) in BRIGHT:
        bg.set(x, y, '4')
    for ((x, y), phase) in SPARKLES:
        size = [0, 1, 2, 1][((f + phase) // 4) % 4] if animated else 2
        sparkle(fx, x, y, size)
    # the squad
    for i, (x, (b, l, s, prop)) in enumerate(zip(DUDE_X, SQUADS)):
        bob = 1 if animated and ((f + i * 4) // 8) % 2 == 0 else 0
        top = BASE - 14 - bob
        shadow(bg, x + 5.5, BASE + 1, 9)
        paint(back, DUDE, x, top, (b, l, s))
        right = i < 2
        paint(back, PROPS[prop], x + 10 if right else x - 3, top + 9, (b, l, s), flip=not right)
        if animated and f in (2 + i * 6, 3 + i * 6):
            sparkle(fx, x + 2, top + 5, 1)
    bob = 1 if animated and (f // 8) % 2 == 1 else 0
    top = LEAD_BASE - 17 - bob
    shadow(bg, LEAD_X + 6.5, LEAD_BASE + 1, 11)
    rows = list(LEAD)
    if animated and (f // 4) % 2 == 1:
        for r, row in LEAD_FLUTTER.items():
            rows[r] = row
    paint(front, rows, LEAD_X, top, ('a', 'A', 'q'))
    if animated and (f // 6) % 2 == 1:
        front.set(LEAD_X + 6, top + 1, 'a')
    if animated and f in (26, 27):
        sparkle(fx, LEAD_X + 2, top + 8, 1)
    # type
    band = None
    if animated and 4 <= f < 22:
        band = -16 + (f - 4) * 9 + 42
    styled_wordmark(word, word_under, 42, 35, band)
    tagline(text, BW // 2, 57)


def write_anim(name, w, h, frames, ms, cels):
    txt = os.path.join(OUT, name + '.txt')
    with open(txt, 'w') as fh:
        fh.write(f'{w} {h} {frames} {ms}\n')
        fh.write(' '.join(f'{k}={v}FF' for k, v in PAL.items()) + '\n')
        for (lname, fi, layer) in cels:
            fh.write(f'CEL {lname} {fi}\n')
            for row in layer.px:
                fh.write(''.join(c if c else '.' for c in row) + '\n')
    src = os.path.join(OUT, name + '.aseprite')
    run([ASE, '-b', '--script-param', f'data={txt}', '--script-param', f'out={src}',
         '--script', os.path.join(HERE, 'build_anim.lua')])
    os.remove(txt)
    return src


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        raise SystemExit(f'failed: {cmd}\n{r.stdout}\n{r.stderr}')


NAMES = ['background', 'sparkles', 'squad', 'lead', 'wordmark-shade', 'wordmark', 'tagline']


def make_banner(animated):
    frames = FRAMES if animated else 1
    cels = []
    for f in range(frames):
        layers = [Layer(BW, BH, n) for n in NAMES]
        banner_frame(layers, f, animated)
        cels += [(n, f + 1, l) for n, l in zip(NAMES, layers)]
    return write_anim('squad-banner-animated' if animated else 'squad-banner', BW, BH, frames, MS, cels)


def make_icon():
    S = 33
    names = ['background', 'sparkles', 'squad', 'lead']
    bg, fx, sq, front = [Layer(S, S, n) for n in names]
    background(bg, S, S, [3, 2, 1])
    keep = rounded(S, S, [3, 2, 1])
    g = Layer(S, S, 'g'); glow(g, 16.5, 19, 15, 14, dither=False)
    for (x, y) in keep:
        if g.get(x, y):
            bg.set(x, y, g.get(x, y))
    for (x, y) in ((6, 16), (27, 16), (2, 6), (31, 7), (11, 30), (22, 30)):
        bg.set(x, y, '3')
    sparkle(fx, 16, 5, 2)
    # the lead in the middle, the four squads around it: Alpha and Delta above, Bravo and Charlie below
    for (x, y, i) in ((3, 2, 0), (21, 2, 3), (1, 17, 1), (23, 17, 2)):
        shadow(bg, x + 4.5, y + 12, 7)
        paint(sq, MINI, x, y, SQUADS[i][:3])
    shadow(bg, 16.5, 29, 11)
    paint(front, LEAD, 10, 11, ('a', 'A', 'q'))
    return write_anim('squad-icon', S, S, 1, MS, [(n, 1, l) for n, l in zip(names, (bg, fx, sq, front))])


if __name__ == '__main__':
    icon = make_icon()
    run([ASE, '-b', icon, '--scale', '31', '--save-as', os.path.join(OUT, 'squad-icon.png')])
    still = make_banner(False)
    run([ASE, '-b', still, '--scale', '10', '--save-as', os.path.join(OUT, 'squad-banner.png')])
    run([ASE, '-b', still, '--scale', '3', '--save-as', os.path.join(OUT, 'preview-banner.png')])
    run([ASE, '-b', icon, '--scale', '8', '--save-as', os.path.join(OUT, 'preview-icon.png')])
    anim = make_banner(True)
    run([ASE, '-b', anim, '--scale', '10', '--save-as', os.path.join(OUT, 'squad-banner.gif')])
    run([ASE, '-b', anim, '--scale', '3', '--frame-range', '10,10', '--save-as', os.path.join(OUT, 'preview-frame10.png')])
    print('done')
