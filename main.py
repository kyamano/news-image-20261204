#!/usr/bin/env python3
"""news-image-20261204: one image summing up Friday 4 December 2026.

Draws a newspaper front page (1024x1024 PNG) with pure Python 3.13
standard library only: no network, no files read, no randomness.
The image is drawn fresh on every run, so two runs are byte-identical.
"""
import math
import os
import struct
import sys
import zlib

W = 1024
H = 1024

# ---------------------------------------------------------------- font: 5x7
# Each glyph is 7 rows of 5 pixels, '#' = on, '.' = off.
FONT = {
    ' ': (".....", ".....", ".....", ".....", ".....", ".....", "....."),
    '!': ("..#..", "..#..", "..#..", "..#..", "..#..", ".....", "..#.."),
    '"': (".#.#.", ".#.#.", ".#.#.", ".....", ".....", ".....", "....."),
    '#': (".#.#.", ".#.#.", "#####", ".#.#.", "#####", ".#.#.", ".#.#."),
    '$': ("..#..", ".####.", "#.#.#.", ".###..", "..#.#.", ".####.", "..#.."),
    '%': ("##..#", "##.#.", "....#", "...#.", "..#..", ".#.##", "#..##"),
    '&': (".###.", "#...#", "#...#", ".#.#.", "#.#.#", "#..#.", ".##.#"),
    "'": ("..#..", "..#..", ".#...", ".....", ".....", ".....", "....."),
    '(': ("...##", "..#..", ".#...", ".#...", ".#...", "..#..", "...##"),
    ')': ("##...", "..#..", "...#.", "...#.", "...#.", "..#..", "##..."),
    '*': (".....", ".#.#.", "..#..", "#####", "..#..", ".#.#.", "....."),
    '+': (".....", "..#..", "..#..", "#####", "..#..", "..#..", "....."),
    ',': (".....", ".....", ".....", ".....", "..#..", "..#..", ".#..."),
    '-': (".....", ".....", ".....", "#####", ".....", ".....", "....."),
    '.': (".....", ".....", ".....", ".....", ".....", ".##..", ".##.."),
    '/': ("....#", "...#.", "...#.", "..#..", "..#..", ".#...", ".#..."),
    '0': (".###.", "#...#", "#..##", "#.#.#", "##..#", "#...#", ".###."),
    '1': ("..#..", ".##..", "..#..", "..#..", "..#..", "..#..", ".###."),
    '2': (".###.", "#...#", "....#", "...#.", "..#..", ".#...", "#####"),
    '3': ("####.", "....#", "....#", ".###.", "....#", "....#", "####."),
    '4': ("...#.", "..##.", ".#.#.", "#..#.", "#####", "...#.", "...#."),
    '5': ("#####", "#....", "####.", "....#", "....#", "#...#", ".###."),
    '6': (".###.", "#....", "#....", "####.", "#...#", "#...#", ".###."),
    '7': ("#####", "....#", "...#.", "..#..", "..#..", "..#..", "..#.."),
    '8': (".###.", "#...#", "#...#", ".###.", "#...#", "#...#", ".###."),
    '9': (".###.", "#...#", "#...#", ".####", "....#", "....#", ".###."),
    ':': (".....", ".##..", ".##..", ".....", ".##..", ".##..", "....."),
    ';': (".....", ".##..", ".##..", ".....", ".##..", ".##..", ".#..."),
    '<': ("...#.", "..#..", ".#...", "#....", ".#...", "..#..", "...#."),
    '=': (".....", ".....", "#####", ".....", "#####", ".....", "....."),
    '>': (".#...", "..#..", "...#.", "....#", "...#.", "..#..", ".#..."),
    '?': (".###.", "#...#", "....#", "...#.", "..#..", ".....", "..#.."),
    '@': (".###.", "#...#", "#.###", "#.#.#", "#.#.#", "#....", ".###."),
    'A': (".###.", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"),
    'B': ("####.", "#...#", "#...#", "####.", "#...#", "#...#", "####."),
    'C': (".###.", "#...#", "#....", "#....", "#....", "#...#", ".###."),
    'D': ("###..", "#..#.", "#...#", "#...#", "#...#", "#..#.", "###.."),
    'E': ("#####", "#....", "#....", "####.", "#....", "#....", "#####"),
    'F': ("#####", "#....", "#....", "####.", "#....", "#....", "#...."),
    'G': (".###.", "#...#", "#....", "#.###", "#...#", "#...#", ".###."),
    'H': ("#...#", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"),
    'I': (".###.", "..#..", "..#..", "..#..", "..#..", "..#..", ".###."),
    'J': ("..###", "...#.", "...#.", "...#.", "...#.", "#..#.", ".##.."),
    'K': ("#...#", "#..#.", "#.#..", "##...", "#.#..", "#..#.", "#...#"),
    'L': ("#....", "#....", "#....", "#....", "#....", "#....", "#####"),
    'M': ("#...#", "##.##", "#.#.#", "#.#.#", "#...#", "#...#", "#...#"),
    'N': ("#...#", "##..#", "##..#", "#.#.#", "#..##", "#..##", "#...#"),
    'O': (".###.", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."),
    'P': ("####.", "#...#", "#...#", "####.", "#....", "#....", "#...."),
    'Q': (".###.", "#...#", "#...#", "#...#", "#.#.#", "#..#.", ".##.#"),
    'R': ("####.", "#...#", "#...#", "####.", "#.#..", "#..#.", "#...#"),
    'S': (".####", "#....", "#....", ".###.", "....#", "....#", "####."),
    'T': ("#####", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."),
    'U': ("#...#", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."),
    'V': ("#...#", "#...#", "#...#", "#...#", "#...#", ".#.#.", "..#.."),
    'W': ("#...#", "#...#", "#...#", "#.#.#", "#.#.#", "##.##", "#...#"),
    'X': ("#...#", "#...#", ".#.#.", "..#..", ".#.#.", "#...#", "#...#"),
    'Y': ("#...#", "#...#", ".#.#.", "..#..", "..#..", "..#..", "..#.."),
    'Z': ("#####", "....#", "...#.", "..#..", ".#...", "#....", "#####"),
    '[': (".###.", ".#...", ".#...", ".#...", ".#...", ".#...", ".###."),
    '\\': ("#....", "#....", ".#...", ".#...", "..#..", "..#..", "...#."),
    ']': (".###.", "...#.", "...#.", "...#.", "...#.", "...#.", ".###."),
    '^': ("..#..", ".#.#.", ".....", ".....", ".....", ".....", "....."),
    '_': (".....", ".....", ".....", ".....", ".....", ".....", "#####"),
    '`': ("..#..", "..#..", ".#...", ".....", ".....", ".....", "....."),
    'a': (".....", ".....", ".####", "....#", ".####", "#...#", ".###."),
    'b': ("#....", "#....", "####.", "#...#", "#...#", "#...#", "####."),
    'c': (".....", ".....", ".###.", "#...#", "#....", "#...#", ".###."),
    'd': ("....#", "....#", ".####", "#...#", "#...#", "#...#", ".####"),
    'e': (".....", ".....", ".###.", "#...#", "#####", "#....", ".###."),
    'f': ("..##.", ".#..#", ".#...", "####.", ".#...", ".#...", ".#..."),
    'g': (".....", ".####", "#...#", "#...#", ".####", "....#", ".###."),
    'h': ("#....", "#....", "####.", "#...#", "#...#", "#...#", "#...#"),
    'i': ("..#..", ".....", ".##..", "..#..", "..#..", "..#..", ".###."),
    'j': ("...#.", ".....", "..##.", "...#.", "...#.", "...#.", ".##.."),
    'k': ("#....", "#....", "#..#.", "#.#..", "##...", "#.#..", "#..#."),
    'l': (".##..", "..#..", "..#..", "..#..", "..#..", "..#..", ".###."),
    'm': (".....", ".....", "##.#.", "#.#.#", "#.#.#", "#.#.#", "#.#.#"),
    'n': (".....", ".....", "####.", "#...#", "#...#", "#...#", "#...#"),
    'o': (".....", ".....", ".###.", "#...#", "#...#", "#...#", ".###."),
    'p': (".....", ".....", "####.", "#...#", "#...#", "####.", "#...."),
    'q': (".....", ".....", ".####", "#...#", "#...#", ".####", "....#"),
    'r': (".....", ".....", "#.##.", "##..#", "#....", "#....", "#...."),
    's': (".....", ".....", ".####", "#....", ".###.", "....#", "####."),
    't': (".#...", ".#...", "####.", ".#...", ".#...", ".#...", "..##."),
    'u': (".....", ".....", "#...#", "#...#", "#...#", "#..##", ".##.#"),
    'v': (".....", ".....", "#...#", "#...#", "#...#", ".#.#.", "..#.."),
    'w': (".....", ".....", "#...#", "#.#.#", "#.#.#", "#.#.#", ".#.#."),
    'x': (".....", ".....", "#...#", ".#.#.", "..#..", ".#.#.", "#...#"),
    'y': (".....", ".....", "#...#", "#...#", ".####", "....#", ".###."),
    'z': (".....", ".....", "#####", "...#.", "..#..", ".#...", "#####"),
    '{': ("...##", "..#..", "..#..", ".##..", "..#..", "..#..", "...##"),
    '|': ("..#..", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."),
    '}': ("##...", "..#..", "..#..", "..##.", "..#..", "..#..", "##..."),
    '~': (".....", ".....", ".##.#", "#.#.#", ".....", ".....", "....."),
}

# ---------------------------------------------------------------- palette
PAPER = (246, 241, 231)
INK = (26, 26, 26)
NAVY = (22, 35, 63)
NAVY_LT = (38, 56, 92)
RED = (179, 38, 30)
GOLD = (201, 162, 39)
CARD = (255, 255, 255)
BORDER = (216, 210, 196)
MUTED = (90, 86, 76)
TEAL = (15, 118, 110)
BLUE = (29, 78, 216)
PURPLE = (109, 40, 217)
GREEN = (21, 128, 61)
ORANGE = (194, 65, 12)
DARK = (20, 20, 24)
FLAME = (232, 116, 23)
EMBER = (214, 69, 26)
SMOKE = (120, 118, 112)


class Canvas:
    def __init__(self, w, h, bg):
        self.w = w
        self.h = h
        self.px = bytearray(w * h * 3)
        self.fill_rect(0, 0, w, h, bg)

    def set(self, x, y, c):
        if 0 <= x < self.w and 0 <= y < self.h:
            i = (y * self.w + x) * 3
            self.px[i], self.px[i + 1], self.px[i + 2] = c

    def fill_rect(self, x, y, w, h, c):
        x0, y0 = max(0, x), max(0, y)
        x1, y1 = min(self.w, x + w), min(self.h, y + h)
        for yy in range(y0, y1):
            base = (yy * self.w + x0) * 3
            for xx in range(x0, x1):
                i = base + (xx - x0) * 3
                self.px[i], self.px[i + 1], self.px[i + 2] = c

    def rect(self, x, y, w, h, c, t=1):
        self.fill_rect(x, y, w, t, c)
        self.fill_rect(x, y + h - t, w, t, c)
        self.fill_rect(x, y, t, h, c)
        self.fill_rect(x + w - t, y, t, h, c)

    def line(self, x0, y0, x1, y1, c):
        dx, dy = abs(x1 - x0), abs(y1 - y0)
        sx = 1 if x0 < x1 else -1
        sy = 1 if y0 < y1 else -1
        err = dx - dy
        while True:
            self.set(x0, y0, c)
            if x0 == x1 and y0 == y1:
                break
            e2 = 2 * err
            if e2 > -dy:
                err -= dy
                x0 += sx
            if e2 < dx:
                err += dx
                y0 += sy

    def circle(self, cx, cy, r, c):
        for yy in range(cy - r, cy + r + 1):
            for xx in range(cx - r, cx + r + 1):
                if (xx - cx) ** 2 + (yy - cy) ** 2 <= r * r:
                    self.set(xx, yy, c)

    def ring(self, cx, cy, r, c, t=2):
        for yy in range(cy - r - t, cy + r + t + 1):
            for xx in range(cx - r - t, cx + r + t + 1):
                d = ((xx - cx) ** 2 + (yy - cy) ** 2) ** 0.5
                if r - t <= d <= r + t:
                    self.set(xx, yy, c)

    def polygon(self, pts, c):
        # scanline fill for simple polygons
        ys = [p[1] for p in pts]
        for y in range(min(ys), max(ys) + 1):
            xs = []
            n = len(pts)
            for i in range(n):
                x0, y0 = pts[i]
                x1, y1 = pts[(i + 1) % n]
                if (y0 <= y < y1) or (y1 <= y < y0):
                    x = x0 + (y - y0) * (x1 - x0) / (y1 - y0)
                    xs.append(x)
            xs.sort()
            for k in range(0, len(xs) - 1, 2):
                for x in range(int(xs[k]), int(xs[k + 1]) + 1):
                    self.set(x, y, c)

    # ---- text ----
    def text_width(self, s, scale):
        return len(s) * 6 * scale - scale

    def text(self, x, y, s, scale, c):
        cx = x
        for ch in s:
            glyph = FONT.get(ch, FONT['?'])
            for row, bits in enumerate(glyph):
                for col, bit in enumerate(bits):
                    if bit == '#':
                        self.fill_rect(cx + col * scale, y + row * scale,
                                       scale, scale, c)
            cx += 6 * scale
        return cx

    def text_centred(self, cx, y, s, scale, c):
        self.text(cx - self.text_width(s, scale) // 2, y, s, scale, c)

    def wrap(self, s, scale, max_w):
        """Greedy word wrap; returns list of lines."""
        words = s.split(' ')
        lines, cur = [], ''
        for word in words:
            trial = (cur + ' ' + word).strip()
            if self.text_width(trial, scale) <= max_w or not cur:
                cur = trial
            else:
                lines.append(cur)
                cur = word
        if cur:
            lines.append(cur)
        return lines


def png_bytes(cv):
    raw = bytearray()
    stride = cv.w * 3
    for y in range(cv.h):
        raw.append(0)
        raw += cv.px[y * stride:(y + 1) * stride]
    comp = zlib.compress(bytes(raw), 9)

    def chunk(tag, data):
        out = struct.pack('>I', len(data)) + tag + data
        return out + struct.pack('>I', zlib.crc32(tag + data) & 0xFFFFFFFF)

    ihdr = struct.pack('>IIBBBBB', cv.w, cv.h, 8, 2, 0, 0, 0)
    return (b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', ihdr)
            + chunk(b'IDAT', comp) + chunk(b'IEND', b''))

# ---------------------------------------------------------------- content
# Ten detailed stories: (kicker, colour, headline lines, summary)
DETAILED = [
    ("INDONESIA", RED,
     ["PAPUA UNREST TOLL", "RISES TO 62"],
     "62 died in unrest across Indonesia's Papua, police say."),
    ("MIDDLE EAST", ORANGE,
     ["THREE TANKERS HIT", "MINES IN HORMUZ"],
     "Iran says three tankers hit mines in the Strait of Hormuz; unverified."),
    ("MIDDLE EAST", TEAL,
     ["GAZA FORCE NEARS", "ENTRY"],
     "A force could enter Gaza in 30 to 60 days, starting in Rafah."),
    ("UNITED STATES", BLUE,
     ["US SHEDS 6,000", "JOBS; RATE 4.0%"],
     "US cut 6,000 jobs in November; jobless rate fell to 4.0%."),
    ("EUROPE", PURPLE,
     ["FAKE MACRON CALL", "ROW GROWS"],
     "Russia summoned UK and French envoys over a transcript called fake."),
    ("VENEZUELA", GREEN,
     ["GONZALEZ RETURNS", "TO VENEZUELA"],
     "Gonzalez returned from two years in exile, welcomed by Machado."),
    ("ITALY", RED,
     ["ITALY HALTED BY", "24-HOUR STRIKE"],
     "A general strike halted trains, flights and ports across Italy."),
    ("SOUTH KOREA", BLUE,
     ["YOON SENTENCE CUT", "TO 23 YEARS"],
     "An appeals court cut ex-president Yoon's term to 23 years from 30."),
    ("MEDITERRANEAN", TEAL,
     ["23 MIGRANTS DIE AS", "BOAT SINKS"],
     "At least 23 migrants, four of them children, died as their boat sank."),
]

BRIEFS = [
    "Israel strikes six in Syria; four die",
    "Hezbollah blocks Beirut roads",
    "Judge blocks Trump arch, 2nd time",
    "Duterte testifies at her trial",
    "Myanmar marches over ICJ ruling",
    "France returns 'human zoo' remains",
    "40 nations target shadow fleet",
    "Record Russian losses in November",
    "Eisenkot still seeking government",
    "Sydney bakes at 39C in heatwave",
    "Nvidia slides on delayed filing",
    "Trump opens TSMC Arizona phase",
    "OECD lifts 2026 growth to 3.2%",
    "Judge blocks trans sports ban",
    "ICE site work halted in Hudson",
    "Houthis hit Saudi base; 4 die",
    "Record El Nino to persist: UN",
    "Broncos extend McMillian, $52m",
    "FEMA aid split in Colorado",
    "NY reports 2nd measles death",
]


def draw_hero_art(cv, x, y, w, h):
    """Stylised night scene: research centre, blast, smoke."""
    cv.fill_rect(x, y, w, h, DARK)
    # ground line and facility blocks
    cv.fill_rect(x, y + h - 58, w, 58, (32, 32, 38))
    cv.fill_rect(x + 18, y + h - 108, 62, 50, (52, 54, 62))
    cv.fill_rect(x + 92, y + h - 92, 46, 34, (52, 54, 62))
    cv.fill_rect(x + 150, y + h - 118, 70, 60, (52, 54, 62))
    # cooling tower
    cv.polygon([(x + 250, y + h - 58), (x + 262, y + h - 128),
                (x + 296, y + h - 128), (x + 308, y + h - 58)], (58, 60, 70))
    cv.fill_rect(x + 258, y + h - 132, 42, 6, (58, 60, 70))
    # windows
    for wx in (x + 28, x + 48, x + 102, x + 118, x + 162, x + 186):
        cv.fill_rect(wx, y + h - 96, 8, 8, GOLD)
    # blast: layered circles + rays
    bx, by = x + w - 78, y + 78
    cv.ring(bx, by, 52, FLAME, 3)
    cv.ring(bx, by, 38, EMBER, 3)
    cv.circle(bx, by, 34, FLAME)
    cv.circle(bx, by, 22, (245, 176, 65))
    cv.circle(bx, by, 11, (250, 224, 130))
    for ang in range(0, 360, 30):
        r0, r1 = 40, 58
        a = math.radians(ang)
        x0 = bx + int(r0 * math.cos(a))
        y0 = by + int(r0 * math.sin(a))
        x1 = bx + int(r1 * math.cos(a))
        y1 = by + int(r1 * math.sin(a))
        cv.line(x0, y0, x1, y1, FLAME)
    # smoke puffs
    for sx, sy, sr in ((bx - 58, by - 42, 16), (bx - 84, by - 18, 12),
                       (bx + 8, by - 52, 13), (bx - 40, by - 62, 10)):
        cv.circle(sx, sy, sr, SMOKE)
    # caption strip
    cv.fill_rect(x, y + h - 24, w, 24, (0, 0, 0))
    cv.text(x + 10, y + h - 19, "SAROV, RUSSIA - THE FEDERAL NUCLEAR CENTRE",
            1, (220, 220, 215))


def draw(cv):
    # ---- masthead ----
    cv.fill_rect(0, 0, W, 100, NAVY)
    cv.fill_rect(0, 100, W, 4, GOLD)
    cv.text_centred(W // 2, 16, "THE WORLD IN ONE DAY", 5, (255, 255, 255))
    cv.text_centred(W // 2, 66,
                    "FRIDAY 4 DECEMBER 2026  -  THE DAY'S WORLD NEWS IN ONE IMAGE",
                    2, (200, 205, 220))

    # ---- hero: Sarov lead ----
    hx, hy, hw, hh = 24, 116, 976, 208
    cv.fill_rect(hx, hy, hw, hh, CARD)
    cv.rect(hx, hy, hw, hh, BORDER, 1)
    cv.fill_rect(hx + 16, hy + 16, 120, 18, RED)
    cv.text(hx + 22, hy + 19, "RUSSIA - LEAD", 1, (255, 255, 255))
    cv.text(hx + 16, hy + 46, "BLAST AT NUCLEAR", 4, INK)
    cv.text(hx + 16, hy + 80, "CENTRE KILLS FIVE", 4, INK)
    summary = ("Five people were killed in an explosion and fire at "
               "Russia's main nuclear arms research centre in the "
               "closed city of Sarov, officials said on Friday. They "
               "said no radiation leaked.")
    yy = hy + 126
    for line in cv.wrap(summary, 2, 560):
        cv.text(hx + 16, yy, line, 2, (58, 56, 50))
        yy += 18
    draw_hero_art(cv, 640, hy + 12, 348, hh - 24)

    # ---- detailed grid: 3 rows x 3 cards ----
    cols_x = (24, 352, 680)
    card_w = 320
    rows_y = (336, 464, 592)
    card_h = 122
    for idx, (kicker, colour, head, summ) in enumerate(DETAILED):
        r, c = divmod(idx, 3)
        x, y = cols_x[c], rows_y[r]
        cv.fill_rect(x, y, card_w, card_h, CARD)
        cv.rect(x, y, card_w, card_h, BORDER, 1)
        cv.fill_rect(x, y, card_w, 4, colour)
        cv.text(x + 12, y + 11, kicker, 1, colour)
        ty = y + 27
        for hline in head:
            cv.text(x + 12, ty, hline, 3, INK)
            ty += 24
        sy = y + 76
        for line in cv.wrap(summ, 2, card_w - 24)[:3]:
            cv.text(x + 12, sy, line, 2, (58, 56, 50))
            sy += 14

    # ---- in brief ----
    by = 730
    cv.fill_rect(24, by, 976, 3, NAVY)
    cv.text(24, by + 12, "IN BRIEF - MORE OF THE DAY", 2, NAVY)
    cv.text(760, by + 12, "FRIDAY 4 DECEMBER 2026", 2, MUTED)
    ly = by + 40
    for i in range(10):
        left = BRIEFS[i]
        right = BRIEFS[i + 10]
        cv.text(24, ly, "- " + left, 2, INK)
        cv.text(524, ly, "- " + right, 2, INK)
        ly += 21
    cv.text_centred(W // 2, 1002,
                    "Sources: AP - Reuters - BBC - Al Jazeera - SCMP and others",
                    1, MUTED)


def output_path():
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return os.path.join(env, "entry.png")
    if os.path.isdir("/output"):
        return "/output/entry.png"
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.png")


def main():
    cv = Canvas(W, H, PAPER)
    draw(cv)
    data = png_bytes(cv)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as f:
        f.write(data)
    print("wrote %s (%d bytes)" % (path, len(data)))


if __name__ == "__main__":
    main()
