# -*- coding: utf-8 -*-
"""The orange girl-cat from the front: round head, big round eyes, a full ribbon bow.

Same 52x36 grid and outline colour as the rat mascot. front_grid(pose) returns 36
rows of palette letters; to_img turns them into a picture.
"""
import math
from PIL import Image

GW, GH = 52, 36
CX = 26                      # the cat is symmetrical about this column

PALETTE = {
    ".": (0, 0, 0, 0),
    "#": (43, 29, 22, 255),      # outline, as the rat's
    "o": (240, 154, 66, 255),    # fur
    "d": (205, 112, 38, 255),    # stripes and shade
    "l": (252, 188, 112, 255),   # light fur
    "c": (255, 241, 216, 255),   # cream
    "p": (246, 160, 170, 255),   # inner ear, nose
    "b": (250, 146, 120, 255),   # blush
    "e": (38, 24, 22, 255),      # eye
    "g": (74, 158, 108, 255),    # iris, Rat Lab green
    "w": (255, 255, 255, 255),   # eye shine
    "m": (190, 72, 78, 255),     # open mouth
    "K": (122, 28, 66, 255),     # bow outline
    "P": (255, 92, 146, 255),    # bow
    "D": (214, 52, 108, 255),    # bow folds
    "L": (255, 190, 212, 255),   # bow shine
    "t": (186, 130, 70, 255),    # bat
    "T": (140, 92, 46, 255),     # bat shade
    "i": (222, 172, 108, 255),   # bat light
    "h": (172, 146, 120, 255),   # whiskers
    "s": (226, 218, 204, 255),   # swing streaks
    "r": (226, 48, 48, 255),     # anger mark
}

EYE = {   # 7x7, round, with a big shine top-left and a small one below
    "open":  ["..eee..", ".eeeee.", "ewweeee", "ewweege", "eeeggge", ".eggwe.", "..eee.."],
    "wide":  ["..eee..", ".ewwee.", "ewwweee", "ewwwege", "eeeggge", ".eggwe.", "..eee.."],
    "angry": ["##.....", "####...", "ew###..", "eww###.", "ewege##", ".eggge.", "..eee.."],   # brow falls to the nose
    "happy": [".......", ".......", "..eee..", ".e...e.", "e.....e", ".......", "......."],
    "blink": [".......", ".......", ".......", "e.....e", ".e...e.", "..eee..", "......."],
}

BOW = [   # butterfly loops flaring into the gap between the ears, knot, ribbon tails
    ".KKKK.....KKKK.",
    "KLLPPK...KPPLLK",
    "KLPPPDKKKDPPPLK",
    "KPPPDDLPPDDPPPK",
    ".KPPPDPPDDPPPK.",
    "..KDDKKKKKDDK..",
    "...KKPDKDPKK...",
    "....KDK.KDK....",
]

EAR = [   # viewer-left ear, its left column at x = 14
    ".o.....",
    ".oo....",
    "oooo...",
    "oppoo..",
    "opppoo.",
    "opppooo",
    "oopppoo",
]

POSES = {
    #          eyes     mouth    body bob, head bob, feet (l, r), tail, bat angle
    "idle":   ("open",  "smile", 0, 0, 0, 0, 0, -52),
    "idle2":  ("open",  "smile", 0, 1, 0, 0, 1, -52),
    "blink":  ("blink", "smile", 0, 1, 0, 0, 1, -52),
    "alert":  ("wide",  "oh",    0, 0, 0, 0, 2, -62),
    "grin":   ("happy", "open",  0, 0, 0, 0, 1, -52),
    "walk1":  ("open",  "smile", 0, 0, 2, 0, 0, -48),
    "walk2":  ("open",  "smile", 0, 1, 0, 0, 1, -54),
    "walk3":  ("open",  "smile", 0, 0, 0, 2, 2, -48),
    "windup": ("angry", "growl", 1, 1, 0, 0, 2, -68),
    "swing":  ("angry", "shout", 0, 0, 0, 0, 1, -8),
    "swing2": ("angry", "shout", 1, 1, 0, 0, 0, 34),
}


class Art:
    def __init__(self):
        self.g = [["."] * GW for _ in range(GH)]

    def px(self, x, y, c, only=None):
        if 0 <= x < GW and 0 <= y < GH and (only is None or self.g[y][x] in only):
            self.g[y][x] = c

    def row(self, y, half, c, cx=CX):
        for x in range(cx - half, cx + half + 1):
            self.px(x, y, c)

    def stamp(self, x, y, art, flip=False):
        for j, line in enumerate(art):
            for i, c in enumerate(line[::-1] if flip else line):
                if c != ".":
                    self.px(x + i, y + j, c)

    def outline(self):
        add = [(x, y) for y in range(GH) for x in range(GW) if self.g[y][x] == "." and any(
            0 <= x + a < GW and 0 <= y + b < GH and self.g[y + b][x + a] != "."
            for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)))]
        for x, y in add:
            self.g[y][x] = "#"

    def over(self, top):
        for y in range(GH):
            for x in range(GW):
                if top.g[y][x] != ".":
                    self.g[y][x] = top.g[y][x]


def tail(variant):
    a = Art()
    path = [
        [(19, 31), (15, 31), (12, 29), (11, 26), (13, 24)],
        [(19, 31), (15, 31), (11, 30), (9, 27), (10, 24)],
        [(19, 31), (15, 30), (12, 27), (12, 24), (10, 22)],
    ][variant]
    dots = []
    for (x0, y0), (x1, y1) in zip(path, path[1:]):
        n = max(abs(x1 - x0), abs(y1 - y0))
        dots += [(round(x0 + (x1 - x0) * k / n), round(y0 + (y1 - y0) * k / n)) for k in range(n)]
    dots.append(path[-1])
    for k, (x, y) in enumerate(dots):
        c = "c" if k >= len(dots) - 3 else ("d" if k % 4 == 3 else "o")
        a.px(x, y, c); a.px(x, y - 1, c); a.px(x + 1, y, c)
    a.outline()
    return a


def bat(gx, gy, angle, length=13):
    a = Art()
    dx, dy = math.cos(math.radians(angle)), math.sin(math.radians(angle))
    for step in range(0, length * 2 + 1):
        t = step / 2
        half = 0.4 if t < 5 else (0.9 if t < 8 else 1.3)
        for k in (-1.3, -0.9, -0.4, 0, 0.4, 0.9, 1.3):
            if abs(k) <= half:
                c = "T" if k > 0.5 or t < 1 else ("i" if k < -0.8 and t > 7 else "t")
                a.px(round(gx + dx * t - dy * k), round(gy + dy * t + dx * k), c)
    a.outline()
    return a


def front(pose):
    eyes, mouth, b, h, lf, rf, tl, angle = POSES[pose]
    h += b + 2                # room above the head for the ears and the whole bow
    art = tail(tl)

    # body: small and pear-shaped, so the head stays the star
    body = Art()
    for y, half in zip(range(23, 33), (5, 5, 6, 6, 7, 7, 7, 7, 6, 5)):
        body.row(y + b, half, "o")
    for y, half in zip(range(24, 33), (3, 3, 4, 4, 4, 4, 4, 3, 3)):
        body.row(y + b, half, "c")
    for y in (26, 28):
        for s in (-1, 1):
            body.px(CX + s * 7, y + 1 + b, "d"); body.px(CX + s * 6, y + 1 + b, "d")
    for s, lift in ((-1, lf), (1, rf)):
        for x in range(2, 7):
            body.px(CX + s * x, 33 - lift, "c"); body.px(CX + s * x, 32 - lift, "o" if x in (2, 6) else "c")
        body.px(CX + s * 4, 33 - lift, "p")
    body.outline()
    art.over(body)

    # bat, then the paw that holds it
    swinging = pose in ("windup", "swing", "swing2")
    gx, gy = (37 if pose == "windup" else 35, 26 + b) if swinging else (35, 28 + b)
    if pose in ("swing", "swing2"):
        lo, hi = (-78, -14) if pose == "swing" else (-40, 26)
        for r in (11, 13):
            for k in range(0, 9):
                t = math.radians(lo + (hi - lo) * k / 8)
                art.px(round(gx + math.cos(t) * r), round(gy + math.sin(t) * r), "s", only=".")
    art.over(bat(gx, gy, angle))
    arms = Art()
    for s, hand in ((-1, (CX - 8, 27 + b)), (1, (gx, gy))):
        x0, y0 = CX + s * 5, 24 + b
        n = max(abs(hand[0] - x0), abs(hand[1] - y0))
        for k in range(n + 1):
            x, y = round(x0 + (hand[0] - x0) * k / n), round(y0 + (hand[1] - y0) * k / n)
            arms.px(x, y, "o"); arms.px(x, y + 1, "o")
        for x in (-1, 0, 1):
            for y in (0, 1):
                arms.px(hand[0] + x, hand[1] + y, "c")
    arms.outline()
    art.over(arms)

    # head
    head = Art()
    for y, half in zip(range(6, 21), (8, 10, 11, 12, 12, 12, 12, 12, 12, 12, 12, 11, 10, 9, 6)):
        head.row(y + h, half, "o")
    head.stamp(14, h, EAR)
    head.stamp(CX * 2 - 14 - 6, h, EAR, flip=True)
    for s in (-1, 1):
        head.px(CX + s * 12, 13 + h, "d"); head.px(CX + s * 11, 13 + h, "d")
        head.px(CX + s * 12, 15 + h, "d")
    for y, half in zip(range(15, 21), (2, 4, 5, 5, 4, 3)):
        head.row(y + h, half, "c")
    for x0 in (CX - 10, CX + 4):
        art_eye = EYE[eyes]
        head.stamp(x0, 9 + h, art_eye, flip=(eyes == "angry" and x0 > CX))
    for s in (-1, 1):
        for x in (8, 9, 10):
            head.px(CX + s * x, 17 + h, "b")
        head.px(CX + s * 9, 18 + h, "b")
    head.px(CX - 1, 15 + h, "p"); head.px(CX, 15 + h, "p"); head.px(CX + 1, 15 + h, "p"); head.px(CX, 16 + h, "p")
    if mouth in ("smile", "open"):
        for x, y in ((-3, 17), (-2, 18), (-1, 18), (0, 17), (1, 18), (2, 18), (3, 17)):
            head.px(CX + x, y + h, "e")
        if mouth == "open":
            head.row(18 + h, 1, "m"); head.px(CX, 19 + h, "m")
    elif mouth == "oh":
        head.row(18 + h, 1, "m"); head.row(19 + h, 1, "m")
    elif mouth == "shout":                      # wide open, two fangs
        head.row(17 + h, 3, "e"); head.row(18 + h, 3, "m"); head.row(19 + h, 2, "m")
        for s in (-1, 1):
            head.px(CX + s * 2, 18 + h, "w")
    else:                                       # growl: turned-down mouth, one fang
        head.row(18 + h, 2, "e"); head.px(CX - 3, 19 + h, "e"); head.px(CX + 3, 19 + h, "e")
        head.px(CX + 2, 19 + h, "w")
    head.outline()
    art.over(head)

    # whiskers after the outline, one clear pixel-line each
    for s in (-1, 1):
        for dots in (((13, 15), (14, 15), (15, 14), (16, 14)), ((13, 18), (14, 18), (15, 19), (16, 19))):
            for x, y in dots:
                art.px(CX + s * x, y + h, "h", only=".#")

    art.stamp(BOW_X, h - 1, BOW)
    return art.g


BOW_X = CX - 7


def front_grid(pose="idle"):
    return front(pose)


def to_img(grid, scale=1):
    im = Image.new("RGBA", (GW, GH))
    im.putdata([PALETTE[c] for r in grid for c in r])
    return im.resize((GW * scale, GH * scale), Image.NEAREST)


PAGES = ((250, 244, 230, 255), (27, 21, 17, 255))      # parchment, walnut
