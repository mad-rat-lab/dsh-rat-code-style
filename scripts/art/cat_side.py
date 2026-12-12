# -*- coding: utf-8 -*-
"""
cute_cat_side.py - the cute_cat_gen cat turned sideways, at the same size, so
she can turn from the front view and chase. She faces right; mirror her for left.
Sweet when resting (stand), furious while she hunts the rat (every other pose).

draw(pose) returns a 52x36 grid of cute_cat_gen palette letters with her feet on
FEET. Outputs: cat_preview/cute_side_<pose>.png and preview_cute_cat_side.png
"""
import math
from PIL import Image
from cat_front import Art, bat, to_img, BOW, EAR, EYE, GW, GH, PAGES

FEET = (22, 33)

NEAR = {"open": EYE["open"], "angry": EYE["angry"]}
FAR = {
    "open":  [".eee.", "ewwee", "ewwee", "eeege", "eegge", "eggwe", ".eee."],
    "angry": ["...##", ".####", "###we", "##wwe", "#eege", ".egge", "..ee."],
}
MARK = [".r.r.", "rr.rr", ".....", "rr.rr", ".r.r."]      # anger mark

#          mood     mouth  lean hop  feet: near (x, lift), far    tail     hand       bat
POSES = {
    "stand":  ("open",  "smile", 0, 0, ((-4, 0), (3, 0)), "up",    (11, -5), -50),
    "prowl1": ("angry", "growl", 1, 1, ((-5, 0), (5, 1)), "puff",  (12, -5), -42),
    "prowl2": ("angry", "growl", 1, 0, ((-1, 1), (2, 0)), "puff2", (12, -5), -48),
    "prowl3": ("angry", "growl", 1, 1, ((5, 1), (-5, 0)), "puff",  (12, -5), -42),
    "prowl4": ("angry", "growl", 1, 0, ((2, 0), (-1, 1)), "puff2", (12, -5), -48),
    "run1":   ("angry", "shout", 3, -1, ((-9, 3), (9, 1)), "puff",  (15, -9), -62),
    "run2":   ("angry", "shout", 3, 0, ((-2, 0), (3, 2)), "puff2", (15, -8), -52),
    "run3":   ("angry", "shout", 3, -1, ((9, 1), (-9, 3)), "puff",  (15, -9), -62),
    "run4":   ("angry", "shout", 3, 0, ((3, 2), (-2, 0)), "puff2", (15, -8), -52),
    "windup": ("angry", "growl", -2, 1, ((-6, 0), (4, 0)), "puff",  (-9, -8), -158),
    "swing1": ("angry", "shout", 2, -1, ((-7, 0), (7, 0)), "puff2", (14, -10), -52),
    "swing2": ("angry", "shout", 3, 0, ((-8, 0), (8, 0)), "puff2", (15, -13), -8),
    "land":   ("angry", "growl", 1, 2, ((-6, 0), (6, 0)), "puff",  (14, -5), 22),
}


def _tail(art, kind, x, y):
    path = {
        "up":    [(0, 0), (-4, 0), (-7, -3), (-7, -7), (-5, -9)],
        "puff":  [(0, 0), (-4, -1), (-8, -4), (-10, -9)],
        "puff2": [(0, 0), (-4, 0), (-9, -2), (-12, -6)],
    }[kind]
    dots = []
    for (x0, y0), (x1, y1) in zip(path, path[1:]):
        n = max(abs(x1 - x0), abs(y1 - y0))
        dots += [(round(x0 + (x1 - x0) * k / n), round(y0 + (y1 - y0) * k / n)) for k in range(n)]
    dots.append(path[-1])
    a, puffed = Art(), kind != "up"
    for k, (dx, dy) in enumerate(dots):
        c = "c" if k >= len(dots) - 3 else ("d" if k % 4 == 3 else "o")
        hairs = [(0, 0), (0, -1), (1, 0)]
        if puffed and k > 2:                              # every hair on end
            hairs += [(-1, 0), (0, 1), (1, -1)] + ([(-2, 0), (2, 0)] if k % 3 == 0 else [])
        for ox, oy in hairs:
            a.px(x + dx + ox, y + dy + oy, c)
    a.outline()
    art.over(a)


def _leg(art, hip, foot, colour):
    a = Art()
    (x0, y0), (x1, y1) = hip, foot
    n = max(abs(x1 - x0), abs(y1 - y0), 1)
    for k in range(n + 1):
        x, y = round(x0 + (x1 - x0) * k / n), round(y0 + (y1 - y0) * k / n)
        for ox in (-1, 0, 1):
            a.px(x + ox, y, colour)
    for ox in range(-2, 4):
        a.px(x1 + ox, y1, "c")
    for ox in range(-1, 3):
        a.px(x1 + ox, y1 - 1, "c")
    a.outline()
    art.over(a)


def draw(pose):
    eyes, mouth, lean, hop, (near, far), tail, hand, angle = POSES[pose]
    angry, (fx, fy) = eyes == "angry", FEET
    hx, hy = fx + lean, fy - 25 + hop                     # head: middle column, top row
    gx, gy = fx + hand[0], fy + hand[1] + hop
    art = Art()
    _tail(art, tail, fx - 5, fy - 3 + hop)
    _leg(art, (fx + 2, fy - 4 + hop), (fx + far[0], fy - far[1]), "d")

    body = Art()
    for k, half in enumerate((5, 5, 6, 6, 7, 7, 7, 7, 6, 4)):
        y, shift = fy - 10 + k + hop, round(lean * (9 - k) / 10)
        body.row(y, half, "o", cx=fx + shift)
        for x in range(0, half):
            body.px(fx + shift + x, y, "c")
    for y in (-7, -5):
        body.px(fx - 7, fy + y + hop, "d"); body.px(fx - 6, fy + y + hop, "d")
    body.outline()
    art.over(body)
    _leg(art, (fx - 2, fy - 4 + hop), (fx + near[0], fy - near[1]), "o")

    if pose in ("swing1", "swing2"):
        lo, hi = (-128, -62) if pose == "swing1" else (-80, -20)
        for r in (10, 12, 13):
            for k in range(13):
                t = math.radians(lo + (hi - lo) * k / 12)
                art.px(round(gx + math.cos(t) * r), round(gy + math.sin(t) * r), "s", only=".")
    head = Art()
    head.stamp(hx - 12, hy - 6, EAR)
    head.stamp(hx + 6, hy - 6, EAR, flip=True)
    for y, half in enumerate((8, 10, 11, 12, 12, 12, 12, 12, 12, 12, 12, 11, 10, 9, 6)):
        head.row(hy + y, half, "o", cx=hx)
    for y in (6, 8):
        for x in (-12, -11, -10):
            head.px(hx + x, hy + y, "d")
    for y, x0, x1 in ((9, 2, 8), (10, 0, 11), (11, -1, 11), (12, -1, 10), (13, 0, 9), (14, 2, 6)):
        for x in range(x0, x1 + 1):
            head.px(hx + x, hy + y, "c")
    head.stamp(hx - 6, hy + 3, NEAR[eyes])
    head.stamp(hx + 7, hy + 3, FAR[eyes])
    for x in (-7, -6, -5):
        head.px(hx + x, hy + 11, "b")
    head.px(hx - 6, hy + 12, "b")
    for x in (4, 5, 6):
        head.px(hx + x, hy + 9, "p")
    head.px(hx + 5, hy + 10, "p")
    if mouth == "smile":
        for x, y in ((2, 11), (3, 12), (4, 12), (5, 11), (6, 12), (7, 12), (8, 11)):
            head.px(hx + x, hy + y, "e")
    elif mouth == "growl":
        for x in (3, 4, 5, 6, 7):
            head.px(hx + x, hy + 12, "e")
        head.px(hx + 2, hy + 13, "e"); head.px(hx + 8, hy + 13, "e")
        head.px(hx + 3, hy + 13, "w"); head.px(hx + 7, hy + 13, "w")
    else:
        for y, x0, x1, c in ((11, 2, 8, "e"), (12, 2, 8, "m"), (13, 2, 8, "m"), (14, 3, 7, "e")):
            for x in range(x0, x1 + 1):
                head.px(hx + x, hy + y, c)
        for x in (3, 7):
            head.px(hx + x, hy + 12, "w"); head.px(hx + x, hy + 13, "w")
    head.outline()
    art.over(head)
    for s, rows in ((-1, ((13, 9), (14, 9), (15, 8))), (-1, ((13, 12), (14, 12), (15, 13))),
                    (1, ((13, 9), (14, 8))), (1, ((13, 12), (14, 13)))):
        for x, y in rows:
            art.px(hx + s * x, hy + y, "h", only=".#")
    art.stamp(hx - 7, hy - 7, BOW)
    if angry:
        art.stamp(hx - 18, hy - 4, MARK)

    art.over(bat(gx, gy, angle, length=12))
    arm = Art()
    x0, y0 = fx + round(lean * 0.8) + 2, fy - 8 + hop
    n = max(abs(gx - x0), abs(gy - y0), 1)
    for k in range(n + 1):
        x, y = round(x0 + (gx - x0) * k / n), round(y0 + (gy - y0) * k / n)
        arm.px(x, y, "o"); arm.px(x, y + 1, "o")
    for x in (-1, 0, 1):
        for y in (0, 1):
            arm.px(gx + x, gy + y, "c")
    arm.outline()
    art.over(arm)
    return art.g
