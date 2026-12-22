#!/usr/bin/env python3
"""Programm-, Dokument- und Werkzeugsymbole von GeoGrundriss, in den
16 GEOS-Farben auf durchsichtigem Grund.

Programmsymbol: ein Grundriss (schwarze Waende, Tuer mit Schwenkbogen,
blaues Fenster, braunes Sofa) auf einem weissen Blatt.
Dokumentsymbol: derselbe Grundriss kleiner auf einem Blatt mit Eselsohr
und zwei Blaettern dahinter.
Werkzeuge: 19x15-Bilder, unten als Zeichenbild (ein Buchstabe je Punkt).

Erzeugt GeoGrundriss/gicon.goh und Vorschaubilder in icon/.
Aufruf:  python3 make_icon.py"""
import math
import os
from PIL import Image

here = os.path.dirname(os.path.abspath(__file__))
GEOS = [(0,0,0),(0,0,170),(0,170,0),(0,170,170),(170,0,0),(170,0,170),(170,85,0),
        (170,170,170),(85,85,85),(85,85,255),(85,255,85),(85,255,255),(255,85,85),
        (255,85,255),(255,255,85),(255,255,255)]
T = -1
BLACK, BROWN, LGRAY, DGRAY, LBLUE, LCYAN, YELLOW, WHITE = 0, 6, 7, 8, 9, 11, 14, 15


def new(w, h):
    return [[T] * w for _ in range(h)]


def rect(img, x0, y0, x1, y1, c):
    """Rechteck fuellen; x1/y1 gehoeren nicht mehr dazu"""
    for y in range(max(0, y0), min(len(img), y1)):
        for x in range(max(0, x0), min(len(img[0]), x1)):
            img[y][x] = c


def plan(img, x0, y0, w, h, t):
    """Grundriss in das Feld x0,y0,w,h; t = Wanddicke"""
    x1, y1 = x0 + w, y0 + h
    rect(img, x0, y0, x1, y1, BLACK)
    rect(img, x0 + t, y0 + t, x1 - t, y1 - t, WHITE)
    mx = x0 + w * 55 // 100                      # Innenwand
    my = y0 + h * 52 // 100
    it = max(1, t - 1)
    rect(img, mx, y0, mx + it, y1, BLACK)
    rect(img, mx, my, x1, my + it, BLACK)
    # Fenster oben links und rechts unten
    a, b = x0 + w * 14 // 100, x0 + w * 40 // 100
    rect(img, a, y0, b, y0 + t, LCYAN)
    if t > 1:
        rect(img, a, y0, b, y0 + 1, LBLUE)
    rect(img, x1 - t, my + h * 14 // 100, x1, y1 - h * 14 // 100, LCYAN)
    # Tuer in der Innenwand mit Schwenkbogen nach links
    r = h * 30 // 100
    ty = y1 - t - 1 - r
    rect(img, mx, ty, mx + it, ty + r, WHITE)
    for i in range(0, 91, 3):
        x = mx - r * math.cos(math.radians(i))
        y = ty + r - r * math.sin(math.radians(i))
        img[int(round(y))][int(round(x))] = DGRAY
    rect(img, mx - r, ty + r, mx, ty + r + 1, DGRAY)
    # Sofa links, Tisch oben rechts
    if w > 24:
        rect(img, x0 + t + 1, my - h // 8, x0 + t + 1 + max(3, w // 10), y1 - t - 2, BROWN)
        rect(img, mx + it + w // 9, y0 + t + h // 8, x1 - t - w // 9, my - h // 8, YELLOW)


def page(img, x, y, w, h, ear):
    """Blatt Papier mit grauem Rand und Eselsohr"""
    rect(img, x, y, x + w, y + h, DGRAY)
    rect(img, x + 1, y + 1, x + w - 1, y + h - 1, WHITE)
    for i in range(ear):
        rect(img, x + w - ear + i, y + i, x + w, y + i + 1, T)
        img[y + i][x + w - ear + i] = DGRAY
        img[y + ear - 1][x + w - ear + i] = DGRAY


def app_icon(W, H):
    img = new(W, H)
    if W >= 64:
        plan(img, 6, 2, 52, 36, 3)
    elif W >= 48:
        plan(img, 4, 1, 40, 28, 3)
    elif W >= 32:
        plan(img, 3, 1, 26, 18, 2)
    else:
        plan(img, 0, 1, 15, 13, 1)
    return img


def doc_icon(W, H):
    img = new(W, H)
    fx, fy, fw, fh, d, ear, t = {
        64: (4, 8, 48, 31, 4, 6, 2), 48: (3, 6, 36, 23, 3, 5, 2),
        32: (2, 4, 25, 15, 2, 4, 1), 15: (0, 4, 11, 11, 2, 3, 1)}[W]
    for i in (2, 1):
        page(img, fx + d * i, fy - d * i * 3 // 4 if W > 15 else fy - 2 * i, fw, fh, 0)
    page(img, fx, fy, fw, fh, ear)
    if W > 15:
        m = ear // 2 + 1
        plan(img, fx + m, fy + ear, fw - 2 * m - 1, fh - ear - m + 1, t)
    else:
        rect(img, 2, 8, 9, 13, BLACK)
        rect(img, 3, 9, 8, 12, WHITE)
        rect(img, 5, 9, 6, 11, BLACK)
    return img


# Werkzeugbilder: . durchsichtig, # schwarz, g dunkelgrau, h hellgrau,
# b blau, c hellblau, r rot, o braun, w weiss, y gelb
CH = {'.': T, '#': BLACK, 'g': DGRAY, 'h': LGRAY, 'b': LBLUE, 'c': LCYAN,
      'r': 4, 'o': BROWN, 'w': WHITE, 'y': YELLOW}
TOOLS = {
 'GToolWall': """
...................
...................
.######............
.######............
.######............
.######............
.#################.
.#################.
.#################.
.#################.
...................
.r...............r.
.rrrrrrrrrrrrrrrrr.
.r...............r.
...................""",
 'GToolRoom': """
...................
.#################.
.#################.
.##wwwwwwwwwwwww##.
.##wwwwwwwwwwwww##.
.##wwwwwwwwwwwww##.
.##wwwwwwwwwwwww##.
.##wwwwwwwwwwwww##.
.##wwwwwwwwwwwww##.
.##wwwwwwwwwwwww##.
.##wwwwwwwwwwwww##.
.##wwwwwwwwwwwww##.
.#################.
.#################.
...................""",
 'GToolDoor': """
.....o.............
.....oogg..........
.....o...gg........
.....o.....g.......
.....o......g......
.....o.......g.....
.....o.......g.....
.....o........g....
.....o........g....
.....o........g....
######........#####
######........#####
######........#####
...................
...................""",
 'GToolWindow': """
...................
...................
...................
...................
.....#.......#.....
######bbbbbbb######
######ccccccc######
######bbbbbbb######
######ccccccc######
######bbbbbbb######
.....#.......#.....
...................
...................
...................
...................""",
 'GToolSymbol': """
...................
..ooooooooooooooo..
..oyyyyyyyyyyyyyo..
.ooooooooooooooooo.
.oyoyyyyyyoyyyyyoo.
.oyoyyyyyyoyyyyyoo.
.oyoyyyyyyoyyyyyoo.
.oyoyyyyyyoyyyyyoo.
.oyoyyyyyyoyyyyyoo.
.oyoyyyyyyoyyyyyoo.
.ooooooooooooooooo.
...................
...................
...................
...................""",
 'GToolDim': """
...................
.g...............g.
.g...............g.
.g...............g.
.g.....#..###....g.
.g....##..#......g.
.g.....#..##.....g.
.g.....#....#....g.
.g.....#.#.#.....g.
.gr.............rg.
.rrrrrrrrrrrrrrrrr.
rg.............r.g.
.g...............g.
...................
...................""",
 'GToolArea': """
...................
.#################.
.#ccccccccccccccc#.
.#ccccccccccc##cc#.
.#cc#######cc.#cc#.
.#cc##c##c##c#ccc#.
.#cc##c##c##c###c#.
.#cc##c##c##ccccc#.
.#cc##c##c##ccccc#.
.#cc##c##c##ccccc#.
.#cc##c##c##ccccc#.
.#ccccccccccccccc#.
.#ccccccccccccccc#.
.#################.
..................."""}


def tool(txt):
    rows = txt.strip('\n').split('\n')
    assert len(rows) == 15 and all(len(r) == 19 for r in rows), [len(r) for r in rows]
    return [[CH[c] if c != '.' else T for c in r] for r in rows]


def bitmap(img):
    """je Zeile erst die Maske, dann 4 Bit je Punkt"""
    w = len(img[0])
    out = []
    for row in img:
        for x in range(0, w, 8):
            out.append(sum(0x80 >> k for k in range(8) if x + k < w and row[x + k] != T))
        for x in range(0, w, 2):
            a = max(row[x], 0)
            b = max(row[x + 1], 0) if x + 1 < w else 0
            out.append((a << 4) | b)
    return out


def moniker(name, size, style, img):
    d = bitmap(img)
    w, h = len(img[0]), len(img)
    data = ',\n'.join('\t\t' + ', '.join('0x%02x' % v for v in d[i:i + 16])
                      for i in range(0, len(d), 16))
    return ('@visMoniker %s = {\n    size = %s;\n    style = %s;\n    aspectRatio = normal;\n'
            '    color = color4;\n    cachedSize = %d, %d;\n    gstring {\n'
            '\tGSDrawBitmapAtCP(%d),\n\tBitmap(%d, %d, BMC_UNCOMPACTED, (BMF_4BIT | BMT_MASK)),\n'
            '%s,\n\tGSEndString()\n    }\n}\n\n' % (name, size, style, w, h, len(d) + 6, w, h, data))


SIZES = [('Large', 'large', 'icon', 64, 40), ('Small', 'standard', 'icon', 48, 30),
         ('Tiny', 'tiny', 'icon', 32, 20), ('Mini', 'tiny', 'tool', 15, 15)]
out = ['/* Erzeugt von tools/make_icon.py - Programm-, Dokument- und\n'
       ' * Werkzeugsymbole von GeoGrundriss (durchsichtig) */\n\n']
imgs = []
for pre, fn in (('G', app_icon), ('GDoc', doc_icon)):
    for name, size, style, w, h in SIZES:
        img = fn(w, h)
        imgs.append(img)
        out.append(moniker('%s%sIconMoniker' % (pre, name), size, style, img))
for name, txt in TOOLS.items():
    img = tool(txt)
    imgs.append(img)
    out.append(moniker(name + 'Moniker', 'tiny', 'tool', img))
with open(os.path.join(here, '..', 'GeoGrundriss', 'gicon.goh'), 'w', newline='\n') as f:
    f.write(''.join(out))

# Vorschau auf Weiss und Grau, vierfach vergroessert
W = sum(len(i[0]) * 4 + 12 for i in imgs)
prev = Image.new('RGB', (W, 360))
for r, bg in enumerate(((255, 255, 255), (170, 170, 170))):
    prev.paste(bg, (0, r * 180, W, r * 180 + 180))
    x = 6
    for i in imgs:
        im = Image.new('RGB', (len(i[0]), len(i)), bg)
        for yy, rw in enumerate(i):
            for xx, v in enumerate(rw):
                if v != T:
                    im.putpixel((xx, yy), GEOS[v])
        prev.paste(im.resize((im.width * 4, im.height * 4), Image.NEAREST), (x, r * 180 + 8))
        x += im.width * 4 + 12
prev.save(os.path.join(here, '..', 'icon', 'vorschau.png'))

# Programmsymbol zum Nachbearbeiten im Icon-Editor
pal = Image.new('P', (64, 40))
pal.putpalette([v for c in GEOS for v in c] + [0] * (768 - 48))
pal.putdata([LGRAY if v == T else v for row in imgs[0] for v in row])
pal.save(os.path.join(here, '..', 'icon', 'grundriss-64x40.pcx'))
