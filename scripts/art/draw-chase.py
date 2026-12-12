# -*- coding: utf-8 -*-
"""Draws the mascot's chase scene: an orange cat with a bat hunts both rats.

Run `python scripts/art/draw-chase.py` by hand. It writes chase.png and the empty
chase-ink.png beside the mascot's other sheets, and docs/chase.gif for the README.

The big rat is the mascot himself: his front poses come straight from draw-rat.py,
and his sideways run is built here from the same parts and colours. The cat is in
cat_front.py and cat_side.py, the little rat in small_rat.py. The stage is two
52x36 mascot cells wide, his own on the right, so the table's box starts at -52;
the scene begins and ends on his resting frame.
"""
import importlib.util
import math
import os
from PIL import Image
import cat_front as front
import cat_side as side
import small_rat as little

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("draw_rat", os.path.join(HERE, "draw-rat.py"))
rat = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rat)

GW, GH, TICK = 52, 36, 80
O, FUR, FURD, FURL, MUZ, PNK, WHT, BLK = rat.OUT, rat.FUR, rat.FURD, rat.FURL, rat.MUZ, rat.PNK, rat.WHT, rat.BLK


# ---------------------------------------------------------------- the rat -----
def rat_front(glance=0, **opt):
    """One of the mascot's own poses. glance slides a shocked rat's pupils sideways."""
    cv = rat.Canvas()
    rat.draw_rat(cv, opt)
    if glance:
        cv.ox, cv.oy = opt.get("dx", 0), opt.get("dy", 0)
        for x in (19, 30):
            cv.px(x, 13, WHT); cv.rect(x + glance, 12, x + glance, 13, BLK)
        cv.ox = cv.oy = 0
    rat.finish(cv)
    return rat.to_image(cv.g)


def rat_side(step=0, arms="flail", flask=False, turn=5):
    """The mascot turned to his right. turn 2 is half way round, 5 is sideways."""
    cv = rat.Canvas()
    hop = (0, -2, 0, -2)[step % 4]
    cv.oy = hop
    k = turn
    # tail streams out behind
    wave = (0, 1, 0, -1)[step % 4]
    cv.line(19, 30, 13, 28 + wave, FURD); cv.line(13, 28 + wave, 7, 29 - wave, FURD); cv.line(7, 29 - wave, 3, 26 + wave, FURL)
    # ears, far one first, both blown back
    cv.ellipse(34 - k // 2, 6, 3, 4, FUR); cv.ellipse(34 - k // 2, 7, 1, 2, PNK)
    cv.ellipse(15 - k // 3, 6, 4, 4, FUR); cv.ellipse(15 - k // 3, 7, 2, 2, PNK)
    cv.ellipse(25, 15, 11, 9, FUR)
    cv.ellipse(25 + k // 2, 10, 6, 2, FURL)
    # legs reach fore and aft
    stride = ((-8, 1, 9, 2), (-2, 0, 4, 1), (8, 1, -7, 2), (3, 1, -1, 0))[step % 4]
    for foot, up, c in ((stride[2], stride[3], rat.PNTD), (stride[0], stride[1], rat.PNT)):
        cv.line(25, 31, 25 + foot, 33 - up, c); cv.line(26, 31, 26 + foot, 33 - up, c)
        cv.rect(24 + foot, 34 - up, 28 + foot, 35 - up, PNK)
    # vest and trousers, as the front view's
    cv.rect(20, 25, 30, 30, rat.SHT); cv.rect(20, 25, 21, 30, rat.SHTD)
    cv.rect(22, 27, 23, 29, rat.PNTD); cv.px(28, 26, rat.SHTD)
    cv.rect(20, 31, 30, 32, rat.PNT)
    # snout pushes out in front
    cv.ellipse(25 + k, 20, 7, 4, MUZ)
    cv.rect(24 + k * 2, 17, 25 + k * 2, 18, PNK)
    # eyes: pinpricks of terror
    cv.ellipse(19 + k, 13, 3, 3, WHT); cv.px(20 + k, 13, BLK)
    cv.ellipse(30 + k - (1 if k > 3 else 0), 13, 2 if k > 3 else 3, 3, WHT); cv.px(30 + k, 13, BLK)
    cv.line(17 + k, 8, 21 + k, 6, O); cv.line(28 + k, 6, 31 + k, 8, O)
    # screaming
    cv.ellipse(27 + k, 22, 3, 2, rat.MTH); cv.px(26 + k, 20, WHT); cv.px(27 + k, 20, WHT)
    if arms == "flail":
        up = step % 2
        cv.line(21, 26, 13, 22 - up * 3, FUR); cv.line(21, 27, 13, 23 - up * 3, FUR); cv.rect(12, 21 - up * 3, 13, 23 - up * 3, FUR)
        cv.line(30, 26, 39, 25 - (1 - up) * 3, FUR); cv.line(30, 27, 39, 26 - (1 - up) * 3, FUR); cv.rect(39, 24 - (1 - up) * 3, 40, 26 - (1 - up) * 3, FUR)
    cv.whiskers = (0, hop)
    rat.finish(cv)
    return rat.to_image(cv.g)


def rat_cover(squash=0, shake=0):
    """Front view, both paws clamped over his head."""
    cv = rat.Canvas()
    cv.ox, cv.oy = shake, squash
    rat.draw_tail(cv, 0)
    rat.draw_body(cv)
    rat.draw_face(cv, "shock", "bigoh", "up")
    for s in (-1, 1):
        x0 = 25 + s * 6
        for dx in (0, 1):
            cv.line(x0 + s * 1, 26 + dx, 25 + s * 14, 17 + dx, FUR)
            cv.line(25 + s * (14 + dx), 17, 25 + s * (9 + dx), 7, FUR)
        cv.rect(min(25 + s * 4, 25 + s * 8), 4, max(25 + s * 4, 25 + s * 8), 7, FURL)
        cv.px(25 + s * 5, 7, O); cv.px(25 + s * 7, 7, O)          # fingers
    rat.finish(cv)
    return rat.to_image(cv.g)


def flask(turn):
    cv = rat.Canvas(14, 16)
    rat.draw_flask(cv, 3, 11)
    for y in range(3):
        cv.g[y] = [rat.T] * 14
    rat.auto_outline(cv.g)
    return rat.to_image(cv.g, 14, 16).rotate(-90 * turn, expand=True)


def plain(rows, colours):
    im = Image.new("RGBA", (len(rows[0]), len(rows)))
    im.putdata([colours.get(c, (0, 0, 0, 0)) for r in rows for c in r])
    return im


# ---------------------------------------------------------------- props -------
def cushion(squash=0):
    """A big mossy couch cushion."""
    w, h = 44, 15 - squash
    im, ink = Image.new("RGBA", (w, h)), (43, 29, 22, 255)
    base, light, dark, pipe = (104, 138, 92, 255), (139, 171, 122, 255), (74, 102, 66, 255), (176, 130, 78, 255)
    for y in range(h):
        pinch = 2 if y in (0, h - 1) else (1 if y in (1, h - 2) else 0)
        for x in range(pinch, w - pinch):
            edge = x in (pinch, w - 1 - pinch) or y in (0, h - 1)
            rim = x in (pinch + 1, w - 2 - pinch) or y in (1, h - 2)
            im.putpixel((x, y), ink if edge else pipe if rim else light if y == 2 else dark if y >= h - 4 else base)
    for x in (11, 22, 33):
        im.putpixel((x, h // 2), ink); im.putpixel((x - 1, h // 2 + 1), dark); im.putpixel((x + 1, h // 2 - 1), light)
    return im


INK = {"#": (43, 29, 22, 255), "y": (255, 214, 74, 255), "w": (255, 255, 255, 255), "g": (111, 214, 111, 255),
       "G": (62, 160, 78, 255), "a": (226, 218, 204, 255), "A": (182, 170, 152, 255), "r": (226, 48, 48, 255), "b": (146, 206, 232, 255)}
POW = plain(["....y....", ".y..y..y.", "..ywwwy..", "..wwwww..", "yywwwwwyy", "..wwwww..", "..ywwwy..", ".y..y..y.", "....y...."], INK)
BANG = plain([".rr.", ".rr.", ".rr.", ".rr.", "....", ".rr."], INK)
DROP = plain([".b.", "bwb", "bbb"], INK)
SPLASH = [plain(["..g..g..", ".gwgg.g.", "gggggggg"], INK), plain([".g....g...", "...gg...g.", ".gwgggggg.", "GggggggggG"], INK), plain(["..........", "..........", "..gwgggg..", "GggggggggG"], INK)]


def dust(stage):
    """Puffs that swell, drift apart and thin out."""
    im = Image.new("RGBA", (GW, 14))
    for x, y, r in ([(-8, 10, 2), (8, 10, 2), (0, 11, 2)], [(-13, 9, 3), (13, 9, 3), (-5, 10, 3), (6, 10, 3)],
                    [(-17, 7, 3), (17, 7, 3), (-9, 9, 2), (10, 9, 2)], [(-20, 5, 1), (20, 5, 1), (-12, 6, 1), (13, 6, 1)])[stage]:
        for j in range(-r, r + 1):
            for i in range(-r, r + 1):
                if i * i + j * j <= r * r + 1 and 0 <= y + j < 14 and 0 <= 26 + x + i < GW:
                    im.putpixel((26 + x + i, y + j), INK["A"] if j == r or i * i + j * j > r * r else INK["a"])
    return im


# ---------------------------------------------------------------- staging -----
W = 104                        # two mascot cells: the story opens out to his left
HOME = 52                      # his own cell's left edge, where he always stands


class Cell:
    def __init__(self):
        self.im = Image.new("RGBA", (W, GH))

    def put(self, im, x=0, y=0, flip=False):
        if flip:
            im = im.transpose(Image.FLIP_LEFT_RIGHT)
        layer = Image.new("RGBA", (W, GH))
        layer.paste(im, (round(x), round(y)))
        self.im.alpha_composite(layer)
        return self

    def cat(self, pose, x, face=1, y=34):
        """Stand the side-view cat's feet at x, on row y."""
        fx = side.FEET[0] if face > 0 else GW - 1 - side.FEET[0]
        return self.put(front.to_img(side.draw(pose)), x - fx, y - side.FEET[1], flip=face < 0)

    def cat_front(self, pose, x):
        return self.put(front.to_img(front.front_grid(pose)), x - front.CX, 1)

    def rat(self, dx=0, dy=0, **opt):
        return self.put(rat_front(**opt), HOME + dx, dy)

    def cushion(self, y=21, squash=0):
        return self.put(cushion(squash), 59, y + squash)

    def runner(self, step, x):
        return self.put(rat_side(step), x - 25, 0)

    def small(self, pose, x, y=34, face=1):
        """The little side-view rat from orange_cat_gen, feet at (x, y)."""
        fx = little.CANON[0] if face > 0 else GW - 1 - little.CANON[0]
        return self.put(little.small_rat(rat, pose), x - fx, y - little.CANON[1], flip=face < 0)


def ease(t):
    return t * t * (3 - 2 * t)


def scene():
    """Every tick as (beat name, picture)."""
    cells = []
    walk = ("prowl1", "prowl2", "prowl3", "prowl4")
    calm = dict(flask=True, eyes="crazy")
    HIDE = 4                                                  # how far he sinks behind the cushion

    def add(beat, cell):
        cells.append((beat, cell.im))

    def hidden(c, i, glance=0, cover=False, low=0, squash=0):
        """Both rats quaking behind the cushion."""
        shake = (i % 2) * 2 - 1
        c.small("peek", 97 - shake, 20 + min(low, 3), face=-1)
        if cover:
            c.put(rat_cover(HIDE + low, shake), HOME, 0)
        else:
            c.rat(shake, HIDE, glance=glance, eyes="shock", mouth="worry", brows="up", r_arm="down")
        return c.cushion(squash=squash)

    # 1. All is well, until the little one tears in with the news
    for i in range(4):
        add("rest", Cell().rat(**calm))
    for i in range(9):
        c = Cell()
        if i > 4:
            c.rat(i % 2, 0, flask=True, eyes="shock", mouth="oh").put(BANG, HOME + 2, 2 + i % 2)
        else:
            c.rat(flask=True, eyes="look_l")
        add("warning", c.small("run", -8 + round(105 * (i + 1) / 9), 34 - i % 2))
    for i in range(5):                                        # down comes the cushion, down go the rats
        t = ease((i + 1) / 5)
        c = Cell().small("leap" if i < 3 else "peek", 97, round(34 - 14 * t), face=-1)
        c.rat(0, round(HIDE * t), flask=True, eyes="shock", mouth="oh")
        add("hide", c.cushion(y=-16 + round(37 * t)))

    # 2. She stalks in, stops, and gives the reader a look
    for i in range(10):
        add("enter", hidden(Cell(), i, -2).cat(walk[i // 2 % 4], -20 + round(44 * (i + 1) / 10)))
    for i in range(10):
        c = hidden(Cell(), i, -2).cat_front("alert" if i < 3 else "windup", 25)
        if i >= 3:
            c.put(plain(side.MARK, INK), 43, 2 + i % 2)
        add("glare", c)

    # 3. She circles them: slowly behind, back round the front, then fast
    for beat, n, x0, x1, behind in (("circle behind", 11, 24, 124, True), ("circle in front", 11, 124, 22, False),
                                    ("circle faster", 7, 22, 124, True), ("circle faster", 7, 124, 34, False)):
        for i in range(n):
            x = x0 + round((x1 - x0) * (i + 1) / n)
            pose = walk[i // 2 % 4] if n > 9 else f"run{i % 4 + 1}"
            glance = -2 if x < 66 else (2 if x > 88 else 0)
            c = Cell()
            if behind:
                hidden(c.cat(pose, x, 1, y=33), i, glance)
            else:
                hidden(c, i, glance).cat(pose, x, -1)
            add(beat, c)

    # 4. Wind up ... swing ... bonk, and she lands in a cloud of dust
    for i in range(6):
        add("wind up", hidden(Cell(), i, cover=True).cat("windup", 36 - i // 2))
    add("swing", hidden(Cell(), 0, cover=True).cat("swing1", 40, y=33))
    for i in range(3):
        c = hidden(Cell(), i, cover=True, low=6 - 2 * i, squash=4 - i).cat("swing2", 46, y=32)
        add("bonk", c.put(POW, 70 + i % 2, 9 - i % 2))
    for i in range(5):
        c = hidden(Cell(), i, cover=True).cat("land", 46)
        add("land + dust", c.put(dust(min(i, 3)), 46 - 26, 22))

    # 5. Up they jump; the flask goes flying; off they bolt
    def thrown(c, i):                                         # high over her head, then smash
        if i <= 11:
            c.put(flask(i % 4), 84 - 6 * i, 4 - 6 * math.sin(math.pi * min(i, 9) / 9) + max(0, i - 8) * 5)
        elif i < 20:
            s = SPLASH[min((i - 12) // 2, 2)]
            c.put(s, 14, GH - s.height)
        return c

    for i in range(5):
        c = Cell().small("leap", 97, 24 - (2, 5, 6, 4, 0)[i])
        c.rat((i % 2) * 2 - 1, (0, -3, -4, -2, 0)[i], eyes="shock", mouth="bigoh", l_arm="up", r_arm="up")
        add("throw", thrown(c.cushion(y=21 + i).cat("land", 46), i))
    add("turn", thrown(Cell().small("run", 98).put(rat_side(0, turn=2), HOME, 0).cushion(y=27).cat("prowl1", 46), 5))
    for i in range(5):
        c = Cell()
        if i < 3:
            c.cushion(y=30 + i * 3)
        c.small("run", 104 + 7 * i, 34 - i % 2).runner(i, 80 + 8 * i).cat(f"run{i % 4 + 1}", 48 + 8 * i)
        add("flee", thrown(c, 6 + i))

    # 6. Right round and across the whole stage, both rats ahead of her
    for i in range(19):
        x = -6 + 8 * i
        c = thrown(Cell(), 11 + i) if i < 9 else Cell()
        c.cat(f"run{i % 4 + 1}", x - 44).runner(i, x).small("run", x + 26, 34 - (i % 2) * 2)
        for d in range(3):                                    # sweat flies off him
            c.put(DROP, x - 14 - d * 4 - i % 2, 3 + d * 4 + i % 3)
        add("chase", c)

    # 7. They give her the slip and scamper home
    for i in range(8):
        x = -18 + round(95 * (i + 1) / 8)
        add("return", Cell().runner(i, x).small("run", x + 24, 34 - i % 2))
    for i in range(5):
        c = Cell().rat(i % 2 if i < 3 else 0, eyes="look_l", mouth="worry", r_arm="down").put(DROP, HOME + 11, 5 + i)
        add("phew", c.small("run", 106 + 8 * i, 34 - i % 2) if i < 2 else c)
    for i in range(3):
        add("rest", Cell().rat(**calm))
    return cells


def main():
    cells = [im for _, im in scene()]
    rows = -(-len(cells) // rat.COLS)
    sheet = Image.new("RGBA", (W * rat.COLS, GH * rows))
    for i, im in enumerate(cells):
        sheet.paste(im, (i % rat.COLS * W, i // rat.COLS * GH))
    sheet.save(os.path.join(rat.OUTDIR, "chase.png"), optimize=True)
    Image.new("RGBA", sheet.size).save(os.path.join(rat.OUTDIR, "chase-ink.png"), optimize=True)
    shots = []
    for im in cells:
        page = Image.new("RGBA", im.size, (255, 255, 255, 255))
        page.alpha_composite(im)
        shots.append(page.resize((W * 5, GH * 5), Image.NEAREST).convert("RGB"))
    shots[0].save(os.path.join(rat.ROOT, "docs", "chase.gif"), save_all=True, append_images=shots[1:], duration=TICK, loop=0)
    print(f"wrote {len(cells)} frames, {len(cells) * TICK / 1000} s")


if __name__ == "__main__":
    main()
