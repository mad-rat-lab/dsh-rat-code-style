# -*- coding: utf-8 -*-
"""
Draw the rat mascot's animation sheets (Rat Code Style).
Usage: python scripts/art/draw-rat.py, then npm run build.
Each frame is a 52x36 cell, eight to a row, shown at twice its size.
"""
import os
from PIL import Image

# ---------------------------------------------------------------- palette ----
T    = 0
OUT  = 1   # outline (43,29,22)
FUR  = 2   # (138,106,79)
FURD = 3   # (107,79,58)
FURL = 4   # (176,141,106)
MUZ  = 5   # (185,176,164)
PNK  = 6   # (217,143,143)
WHT  = 7   # (242,237,228)
BLK  = 8   # (26,18,12)
SHT  = 9   # vest olive (122,125,90)
SHTD = 10  # (92,95,68)
PNT  = 11  # pants grey-blue (93,100,112)
PNTD = 12  # (69,75,85)
GLS  = 13  # flask glass (207,232,224)
GRN  = 14  # potion (111,214,111)
SPK  = 15  # spark yellow (232,212,77)
MTH  = 16  # mouth (163,79,79)
WHI  = 17  # light grey, motion lines (201,194,184)
WSK  = 18  # whisker taupe: reads on both the parchment and the walnut page

PALETTE = {
    T: (0, 0, 0, 0), OUT: (43, 29, 22, 255), FUR: (138, 106, 79, 255),
    FURD: (107, 79, 58, 255), FURL: (176, 141, 106, 255), MUZ: (185, 176, 164, 255),
    PNK: (217, 143, 143, 255), WHT: (242, 237, 228, 255), BLK: (26, 18, 12, 255),
    SHT: (122, 125, 90, 255), SHTD: (92, 95, 68, 255), PNT: (93, 100, 112, 255),
    PNTD: (69, 75, 85, 255), GLS: (207, 232, 224, 255), GRN: (111, 214, 111, 255),
    SPK: (232, 212, 77, 255), MTH: (163, 79, 79, 255), WHI: (201, 194, 184, 255),
    WSK: (146, 124, 102, 255),
}

GW, GH = 52, 36          # logical grid (box [0,0,52,36])
COLS = 8

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUTDIR = os.path.join(ROOT, "packages", "assets", "src", "mascot", "crab")

# Installed Nz table (frames, still-index or None) — patch target keeps these.
KEYS = {
    "idle":         (24, 0),
    "idle-look":    (31, None),
    "idle-wave":    (12, None),
    "idle-laptop":  (43, None),
    "thinking":     (48, 24),
    "typing":       (6, None),
    "music":        (16, None),
    "conducting":   (24, None),
    "building":     (6, None),
    "error":        (24, 4),
    "happy":        (32, 3),
    "notification": (16, None),
    "compacting":   (20, 3),
    "sleeping":     (32, None),
    "waking":       (12, 11),
    "poke-left":    (10, None),
    "poke-right":   (10, None),
    "tickle":       (16, None),
    "drag":         (8, None),
}

# ---------------------------------------------------------------- canvas -----
class Canvas:
    def __init__(self, w=GW, h=GH):
        self.w, self.h = w, h
        self.g = [[T] * w for _ in range(h)]   # body (colour)
        self.ik = [[T] * w for _ in range(h)]  # ink (flat silhouette)
        self.ox = self.oy = 0                  # global art offset (bob/sway)

    def px(self, x, y, c):
        x += self.ox; y += self.oy
        if 0 <= x < self.w and 0 <= y < self.h:
            self.g[y][x] = c

    def ipx(self, x, y, c):
        """ink pixel — never offset (ambient overlays like Zzz)."""
        if 0 <= x < self.w and 0 <= y < self.h:
            self.ik[y][x] = c

    def rect(self, x0, y0, x1, y1, c):
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                self.px(x, y, c)

    def ellipse(self, cx, cy, rx, ry, c):
        for y in range(cy - ry, cy + ry + 1):
            for x in range(cx - rx, cx + rx + 1):
                if ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1.0001:
                    self.px(x, y, c)

    def iellipse(self, cx, cy, rx, ry, c):
        for y in range(cy - ry, cy + ry + 1):
            for x in range(cx - rx, cx + rx + 1):
                if ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1.0001:
                    self.ipx(x, y, c)

    def line(self, x0, y0, x1, y1, c):
        dx, dy = abs(x1 - x0), abs(y1 - y0)
        sx = 1 if x0 < x1 else -1
        sy = 1 if y0 < y1 else -1
        err = dx - dy
        while True:
            self.px(x0, y0, c)
            if x0 == x1 and y0 == y1:
                break
            e2 = 2 * err
            if e2 > -dy:
                err -= dy; x0 += sx
            if e2 < dx:
                err += dx; y0 += sy

    def iline(self, x0, y0, x1, y1, c):
        dx, dy = abs(x1 - x0), abs(y1 - y0)
        sx = 1 if x0 < x1 else -1
        sy = 1 if y0 < y1 else -1
        err = dx - dy
        while True:
            self.ipx(x0, y0, c)
            if x0 == x1 and y0 == y1:
                break
            e2 = 2 * err
            if e2 > -dy:
                err -= dy; x0 += sx
            if e2 < dx:
                err += dx; y0 += sy

def auto_outline(grid):
    """fill transparent pixels 4-adjacent to opaque ones with OUT."""
    h = len(grid); w = len(grid[0])
    add = []
    for y in range(h):
        for x in range(w):
            if grid[y][x] != T:
                continue
            if ((y > 0 and grid[y-1][x] != T) or (y < h-1 and grid[y+1][x] != T) or
                (x > 0 and grid[y][x-1] != T) or (x < w-1 and grid[y][x+1] != T)):
                add.append((x, y))
    for x, y in add:
        grid[y][x] = OUT
    return grid

# One pixel thick, two clear rows or more apart, listed from the cheek outward.
WHISKERS = [
    [(15, 18), (14, 18), (13, 17), (12, 17), (11, 17), (10, 16), (9, 16)],
    [(15, 20), (14, 20), (13, 20), (12, 20), (11, 20), (10, 20), (9, 20)],
    [(16, 22), (15, 22), (14, 22), (13, 23), (12, 23), (11, 23), (10, 24)],
]

def finish(cv):
    """outline the art, then lay the whiskers over clear pixels only."""
    auto_outline(cv.g)
    if getattr(cv, "whiskers", None) is None:
        return
    ox, oy = cv.whiskers
    for hair in WHISKERS:
        for mirror in (False, True):
            drawn = False
            for x, y in hair:
                x, y = (50 - x if mirror else x) + ox, y + oy
                if not (0 <= x < cv.w and 0 <= y < cv.h):
                    break
                if cv.g[y][x] == T:
                    cv.g[y][x] = WSK
                    drawn = True
                elif drawn:
                    break          # an arm or the flask is in the way

def to_image(grid, w=GW, h=GH):
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    img.putdata([PALETTE[grid[y][x]] for y in range(h) for x in range(w)])
    return img

# ---------------------------------------------------------------- pieces ------
SPARKS_IDLE = [(6, 9), (46, 6), (9, 26)]

def spark(cv, x, y, c=SPK):
    cv.px(x, y, c)
    cv.px(x - 1, y, c); cv.px(x + 1, y, c)
    cv.px(x, y - 1, c); cv.px(x, y + 1, c)

def z_shape(cv, x, y, size):
    """Z glyph in ink: size 3/4/5."""
    if size == 3:
        pts = [(x, y), (x+1, y), (x+2, y), (x+1, y+1), (x, y+2), (x+1, y+2), (x+2, y+2)]
    elif size == 4:
        pts = [(x+i, y) for i in range(4)] + [(x+2, y+1), (x+1, y+2)] + [(x+i, y+3) for i in range(4)]
    else:
        pts = [(x+i, y) for i in range(5)] + [(x+3, y+1), (x+2, y+2), (x+1, y+3)] + [(x+i, y+4) for i in range(5)]
    for px_, py_ in pts:
        cv.ipx(px_, py_, OUT)

def draw_tail(cv, variant):
    pts_map = {
        0: [(32, 32), (33, 33), (34, 33), (35, 32), (36, 31), (37, 31), (38, 32), (38, 33)],
        1: [(32, 32), (33, 33), (34, 33), (35, 32), (36, 31), (37, 30), (38, 30), (39, 31)],
        2: [(32, 32), (33, 33), (34, 33), (35, 32), (36, 31), (37, 31), (38, 31), (39, 32)],
        3: [(32, 32), (33, 33), (34, 33), (35, 33), (36, 32), (37, 32), (38, 33), (38, 34)],
        "tuck": [(32, 32), (32, 33), (33, 34), (33, 35)],
        "up":   [(32, 32), (33, 31), (34, 30), (35, 29), (36, 28), (37, 28)],
    }
    pts = pts_map[variant]
    for i in range(len(pts) - 1):
        cv.line(pts[i][0], pts[i][1], pts[i+1][0], pts[i+1][1], FURD)
    tx, ty = pts[-1]
    cv.px(tx, ty, FURL)
    if len(pts) > 1:
        cv.px(pts[-2][0], pts[-2][1], FURD)

def draw_body(cv):
    # ears (behind head)
    cv.ellipse(14, 6, 4, 4, FUR); cv.ellipse(14, 7, 2, 2, PNK)
    cv.ellipse(36, 6, 4, 4, FUR); cv.ellipse(36, 7, 2, 2, PNK)
    # head
    cv.ellipse(25, 15, 11, 9, FUR)
    cv.ellipse(25, 10, 6, 2, FURL)          # forehead highlight
    # muzzle
    cv.ellipse(25, 20, 6, 4, MUZ)
    # vest
    cv.rect(19, 25, 31, 30, SHT)
    cv.rect(19, 25, 20, 30, SHTD)           # left shading
    cv.rect(21, 27, 23, 29, PNTD)           # patch
    cv.px(28, 26, SHTD); cv.px(26, 29, SHTD)  # creases
    # hem zigzag over pants top
    for x in range(19, 32, 2):
        cv.px(x, 31, SHTD)
    # pants
    cv.rect(19, 31, 31, 33, PNT)
    cv.rect(19, 31, 20, 33, PNTD)           # left shading
    cv.rect(21, 32, 22, 32, FUR)            # knee tear
    cv.px(24, 33, T); cv.px(25, 33, T); cv.px(26, 33, T)   # leg split
    # feet
    cv.rect(19, 34, 23, 35, PNK)
    cv.rect(27, 34, 31, 35, PNK)

def draw_face(cv, eyes="crazy", mouth="grin", brows=None):
    if brows is None:
        brows = {"shock": "up", "annoyed": "angry"}.get(eyes, "crazy")
    # --- eyes
    if eyes == "crazy":
        cv.ellipse(19, 13, 3, 3, WHT); cv.rect(18, 11, 19, 12, BLK)
        cv.ellipse(30, 13, 3, 2, WHT); cv.rect(28, 13, 32, 13, BLK)
    elif eyes == "look_l":
        cv.ellipse(19, 13, 3, 3, WHT); cv.rect(17, 11, 18, 12, BLK)
        cv.ellipse(30, 13, 3, 2, WHT); cv.rect(27, 13, 31, 13, BLK)
    elif eyes == "look_r":
        cv.ellipse(19, 13, 3, 3, WHT); cv.rect(19, 11, 20, 12, BLK)
        cv.ellipse(30, 13, 3, 2, WHT); cv.rect(29, 13, 33, 13, BLK)
    elif eyes == "look_u":
        cv.ellipse(19, 13, 3, 3, WHT); cv.rect(18, 10, 19, 11, BLK)
        cv.ellipse(30, 13, 3, 2, WHT); cv.rect(28, 12, 32, 12, BLK)
    elif eyes == "shock":
        cv.ellipse(19, 13, 3, 3, WHT); cv.px(19, 13, BLK)
        cv.ellipse(30, 13, 3, 3, WHT); cv.px(30, 13, BLK)
    elif eyes == "happy":
        for x, y in [(17, 13), (18, 12), (19, 12), (20, 13)]:
            cv.px(x, y, OUT)
        for x, y in [(28, 13), (29, 12), (30, 12), (31, 13)]:
            cv.px(x, y, OUT)
    elif eyes == "closed":
        cv.rect(17, 13, 20, 13, OUT)
        cv.rect(28, 13, 31, 13, OUT)
    elif eyes == "sleepy":
        for x, y in [(17, 12), (18, 13), (19, 13), (20, 12)]:
            cv.px(x, y, OUT)
        for x, y in [(28, 12), (29, 13), (30, 13), (31, 12)]:
            cv.px(x, y, OUT)
    elif eyes == "annoyed":
        cv.ellipse(19, 13, 3, 3, WHT); cv.rect(18, 12, 19, 13, BLK)
        cv.ellipse(30, 13, 3, 2, WHT); cv.rect(28, 13, 32, 13, BLK)
    # --- brows
    if brows == "crazy":
        cv.line(19, 9, 22, 7, OUT); cv.line(28, 7, 31, 9, OUT)
    elif brows == "up":
        cv.line(18, 8, 22, 6, OUT); cv.line(28, 6, 32, 8, OUT)
    elif brows == "angry":
        cv.line(17, 9, 21, 11, OUT); cv.line(33, 9, 29, 11, OUT)
    # --- nose
    cv.rect(24, 17, 25, 18, PNK)
    # --- mouth
    if mouth == "grin":
        cv.line(21, 21, 29, 21, OUT)
        cv.px(20, 20, OUT); cv.px(30, 20, OUT)
        cv.rect(24, 22, 25, 23, WHT)                    # buck teeth
    elif mouth == "oh":
        cv.ellipse(25, 22, 2, 2, MTH)
    elif mouth == "laugh":
        cv.line(20, 21, 30, 21, OUT)
        cv.rect(23, 22, 27, 23, MTH)
        cv.px(24, 22, WHT); cv.px(26, 22, WHT)
    elif mouth == "grit":
        cv.line(21, 21, 29, 21, OUT)
        cv.rect(22, 22, 28, 23, WHT)
        cv.px(24, 22, OUT); cv.px(24, 23, OUT); cv.px(26, 22, OUT); cv.px(26, 23, OUT)
    elif mouth == "flat":
        cv.line(22, 22, 28, 22, OUT)
        cv.px(21, 23, OUT); cv.px(29, 23, OUT)
    elif mouth == "worry":
        for x, y in [(22, 22), (23, 21), (24, 22), (25, 23), (26, 22), (27, 21), (28, 22)]:
            cv.px(x, y, OUT)
    elif mouth == "sleep":
        cv.line(23, 21, 27, 21, OUT)
    elif mouth == "bigoh":
        cv.ellipse(25, 22, 3, 3, MTH)
    # --- whiskers
    # Drawn by finish() after the outline pass: outlined, they merge into a beard.
    cv.whiskers = (cv.ox, cv.oy)

# arms: shoulder L (19,26), R (31,26). 'free' takes hand=(hx,hy) (paw centre).
def draw_arm(cv, side, variant, hand=None, paw_dy=0):
    sx, sy = (19, 26) if side == "l" else (31, 26)
    if variant == "down":
        if side == "l":
            cv.line(19, 26, 17, 31, FUR); cv.line(19, 27, 17, 32, FUR)
            cv.rect(16, 32, 17, 33, FUR)
        else:
            cv.line(31, 26, 33, 31, FUR); cv.line(31, 27, 33, 32, FUR)
            cv.rect(33, 32, 34, 33, FUR)
    elif variant == "hip":
        if side == "l":
            cv.line(19, 26, 16, 29, FUR); cv.line(19, 27, 16, 30, FUR)
            cv.rect(15, 30, 16, 32, FUR)
        else:
            cv.line(31, 26, 34, 29, FUR); cv.line(31, 27, 34, 30, FUR)
            cv.rect(34, 30, 35, 32, FUR)
    elif variant == "chin":   # R paw at chin, tap via paw_dy
        cv.line(31, 26, 34, 28, FUR); cv.line(31, 27, 34, 29, FUR)
        cv.line(34, 28, 30, 25 + paw_dy, FUR); cv.line(34, 29, 30, 26 + paw_dy, FUR)
        cv.rect(29, 23 + paw_dy, 31, 24 + paw_dy, FUR)
    elif variant == "type":   # paws at belly, dy per side
        dy = paw_dy
        if side == "l":
            cv.line(19, 26, 22, 29, FUR); cv.line(19, 27, 22, 30, FUR)
            cv.rect(21, 29 + dy, 23, 30 + dy, FUR)
        else:
            cv.line(31, 26, 28, 29, FUR); cv.line(31, 27, 28, 30, FUR)
            cv.rect(27, 29 + dy, 29, 30 + dy, FUR)
    elif variant == "up":
        if side == "l":
            cv.line(19, 26, 15, 20, FUR); cv.line(19, 27, 16, 21, FUR)
            cv.rect(14, 18, 15, 19, FUR)
        else:
            cv.line(31, 26, 35, 20, FUR); cv.line(31, 27, 35, 21, FUR)
            cv.rect(35, 18, 36, 19, FUR)
            return (36, 18)
    elif variant == "hug":
        if side == "l":
            cv.line(19, 26, 26, 28, FUR); cv.line(19, 27, 26, 29, FUR)
            cv.rect(26, 27, 28, 29, FUR)
        else:
            cv.line(31, 26, 24, 29, FUR); cv.line(31, 27, 24, 30, FUR)
            cv.rect(22, 28, 24, 30, FUR)
    elif variant == "flask":  # raised R paw gripping flask; hand (38,22)
        hx, hy = 38, 22
        cv.line(31, 26, hx, hy, FUR); cv.line(31, 27, hx, hy + 1, FUR)
        cv.rect(hx - 1, hy - 1, hx, hy, FUR)
        return (hx, hy)
    elif variant == "free":
        hx, hy = hand
        cv.line(sx, sy, hx, hy, FUR)
        cv.line(sx, sy + 1, hx, hy + 1, FUR)
        cv.rect(hx - 1, hy - 1, hx, hy, FUR)
        return (hx, hy)
    return None

def draw_flask(cv, hx, hy, phase=0, wobble=0, poof=False):
    """flask gripped at hand (hx,hy); wobble shifts it +x."""
    w = wobble
    bx, by = hx + 3 + w, hy - 1          # body centre
    cv.rect(bx - 1, by - 7, bx + 1, by - 4, GLS)          # neck
    cv.ellipse(bx, by, 3, 3, GLS)                          # body
    cv.ellipse(bx, by + 1, 3, 2, GRN)                      # liquid
    cv.px(bx - 2, by - 2, WHT)                             # shine
    # bubbles
    bubs = [(bx, by - 9), (bx + 2, by - 11), (bx - 2, by - 12), (bx + 1, by - 14)]
    for k, (x, y) in enumerate(bubs):
        if k != phase % 4:
            cv.px(x, y, GRN if k % 2 == 0 else SPK)
    if poof:
        spark(cv, bx + 4, by - 3)
        cv.px(bx - 4, by + 2, SPK)

def sweat_drop(cv, x=13, y=7):
    cv.px(x, y, GLS)
    cv.px(x, y + 1, GLS); cv.px(x - 1, y + 2, GLS); cv.px(x, y + 2, GLS); cv.px(x + 1, y + 2, GLS)

def motion_lines(cv, on):
    if on:
        cv.px(8, 20, WHI); cv.px(7, 24, WHI); cv.px(9, 28, WHI)

def bang(cv, on):
    if on:
        cv.rect(25, 0, 25, 2, SPK)
        cv.px(25, 4, SPK)

# ---------------------------------------------------------------- rat --------
def draw_rat(cv, opt):
    cv.ox = opt.get("dx", 0)
    cv.oy = opt.get("dy", 0)
    draw_tail(cv, opt.get("tail", 0))
    draw_body(cv)
    draw_face(cv, opt.get("eyes", "crazy"), opt.get("mouth", "grin"), opt.get("brows"))
    l_arm, r_arm = opt.get("l_arm", "down"), opt.get("r_arm", "flask")
    draw_arm(cv, "l", l_arm, hand=opt.get("l_hand"), paw_dy=opt.get("l_paw_dy", 0))
    grip = draw_arm(cv, "r", r_arm, hand=opt.get("r_hand"), paw_dy=opt.get("r_paw_dy", 0))
    if opt.get("flask") and grip:
        draw_flask(cv, grip[0], grip[1], phase=opt.get("bub", 0),
                   wobble=opt.get("flask_wobble", 0), poof=opt.get("poof", False))
    # ambient sparks (unoffset)
    cv.ox = cv.oy = 0
    for s, (x, y) in enumerate(opt.get("sparks", [])):
        spark(cv, x, y)
    for fn in opt.get("ink", []):
        fn(cv)

# ---------------------------------------------------------------- frames -----
def opts(key, i, n):
    o = {}
    if key == "idle":
        o["flask"] = True
        o["dy"] = 1 if i in (4, 5, 6, 7, 16, 17, 18, 19) else 0
        o["eyes"] = "closed" if i in (10, 22) else "crazy"
        o["tail"] = (i // 6) % 4
        o["bub"] = i // 4
        o["sparks"] = [SPARKS_IDLE[s] for s in range(3) if (i // 3 + s) % 3 != 0]
    elif key == "idle-look":
        o["flask"] = True
        if i < 5: e = "crazy"
        elif i < 11: e = "look_l"
        elif i < 15: e = "crazy"
        elif i < 21: e = "look_r"
        elif i < 25: e = "crazy"
        elif i < 29: e = "look_u"
        else: e = "crazy"
        o["eyes"] = "closed" if i == 23 else e
        o["dy"] = 1 if i in (4, 5, 12, 13, 19, 20, 26, 27) else 0
        o["tail"] = (i // 8) % 4
        o["bub"] = i // 5
        o["sparks"] = [SPARKS_IDLE[1]] if i % 10 < 5 else []
    elif key == "idle-wave":
        hands = [(37, 17), (38, 16), (39, 15), (38, 16)]
        o["r_arm"] = "free"; o["r_hand"] = hands[i % 4]
        o["eyes"] = "crazy"; o["mouth"] = "laugh"
        o["dy"] = i % 2
        o["tail"] = i % 4
    elif key == "idle-laptop":
        o["l_arm"] = "type"; o["l_paw_dy"] = i % 2
        o["r_arm"] = "type"; o["r_paw_dy"] = (i + 1) % 2
        o["eyes"] = "closed" if i in (8, 24, 39) else ("look_u" if 16 <= i < 20 else "crazy")
        o["dy"] = 1 if i % 8 in (6, 7) else 0
        o["tail"] = (i // 10) % 4
    elif key == "thinking":
        o["r_arm"] = "chin"; o["r_paw_dy"] = 1 if i % 4 == 0 else 0
        o["l_arm"] = "hip"
        o["eyes"] = "look_u"; o["mouth"] = "oh"
        o["dy"] = 1 if i % 8 in (5, 6) else 0
        o["tail"] = (i // 12) % 4
        def dots(cv, _i=i):
            if _i >= 30: cv.ipx(33, 13, OUT); cv.ipx(34, 13, OUT)
            if _i >= 36: cv.ipx(35, 10, OUT); cv.ipx(36, 10, OUT); cv.ipx(35, 9, OUT); cv.ipx(36, 9, OUT)
            if _i >= 42: cv.rect(37, 6, 39, 8, OUT)
        o["ink"] = [dots]
    elif key == "typing":
        o["l_arm"] = "type"; o["l_paw_dy"] = i % 2
        o["r_arm"] = "type"; o["r_paw_dy"] = (i + 1) % 2
        o["dy"] = 0 if i % 2 else 1
        if i % 3 == 0:
            def hit(cv):
                cv.px(20, 31, SPK); cv.px(31, 31, SPK)
            o["ink"] = [hit]
    elif key == "music":
        o["dy"] = 1 if i % 4 == 1 else 0
        ph = i % 4
        lh = [(14, 18), (13, 15), (12, 17), (13, 20)][ph]
        rh = [(36, 18), (37, 15), (38, 17), (37, 20)][ph]
        o["l_arm"] = "free"; o["l_hand"] = lh
        o["r_arm"] = "free"; o["r_hand"] = rh
        o["eyes"] = "happy"; o["mouth"] = "laugh"
        o["tail"] = ph
        if ph == 1:
            def tip(cv, _lh=lh, _rh=rh):
                cv.px(_lh[0], _lh[1] - 2, SPK); cv.px(_rh[0] + 1, _rh[1] - 2, SPK)
            o["ink"] = [tip]
    elif key == "conducting":
        ph = i % 4
        lh = [(13, 14), (15, 11), (13, 14), (11, 17)][ph]
        rh = [(37, 11), (39, 14), (37, 11), (35, 17)][ph]
        o["l_arm"] = "free"; o["l_hand"] = lh
        o["r_arm"] = "free"; o["r_hand"] = rh
        o["dx"] = [0, 1, 1, 0, -1, -1][i % 6]
        o["eyes"] = "happy"; o["mouth"] = "laugh"
        o["tail"] = (i // 6) % 4
        if lh[1] <= 12 or rh[1] <= 12:
            def tip(cv, _lh=lh, _rh=rh):
                if _lh[1] <= 12: cv.px(_lh[0], _lh[1] - 2, SPK)
                if _rh[1] <= 12: cv.px(_rh[0], _rh[1] - 2, SPK)
            o["ink"] = [tip]
    elif key == "building":
        hands = [(35, 15), (37, 13), (39, 18), (38, 22), (35, 24), (32, 22)]
        o["r_arm"] = "free"; o["r_hand"] = hands[i]
        o["l_arm"] = "hip"
        o["eyes"] = "closed" if i == 2 else "crazy"
        o["mouth"] = "grit" if i in (2, 3) else "grin"
        o["dy"] = 1 if i == 2 else 0
        o["tail"] = i % 4
        if i == 2:
            def burst(cv):
                spark(cv, 41, 25); cv.px(43, 23, SPK); cv.px(40, 28, SPK)
            o["ink"] = [burst]
    elif key == "error":
        o["flask"] = True
        if i <= 1:
            o["eyes"] = "crazy" if i == 0 else "shock"
            o["mouth"] = "grin"
        elif i <= 3:
            o["eyes"] = "shock"; o["mouth"] = "oh"
        elif i <= 7:
            o["eyes"] = "shock"; o["mouth"] = "oh"
        elif i <= 15:
            o["eyes"] = "shock"; o["mouth"] = "oh"
            o["dx"] = [0, 1, 0, -1][(i - 8) % 4]
            o["l_arm"] = "free"; o["l_hand"] = (14, 20)
        else:
            o["eyes"] = "crazy"; o["mouth"] = "worry"
            if i >= 18: o["eyes"] = "annoyed"
        if 3 <= i <= 19:
            def sw(cv): sweat_drop(cv, 12, 11)
            o.setdefault("ink", []).append(sw)
        o["tail"] = "tuck" if 4 <= i <= 15 else (i // 8) % 4
        o["dy"] = 0
    elif key == "happy":
        o["tail"] = (i // 2) % 4
        o["flask"] = i >= 2
        if i <= 1:
            o["dy"] = 1; o["l_arm"] = "free"; o["l_hand"] = (16, 28)
            o["r_arm"] = "free"; o["r_hand"] = (34, 28)
            o["eyes"] = "crazy"; o["mouth"] = "grin"
        elif i == 2:
            o["dy"] = -1; o["l_arm"] = "up"
            o["r_arm"] = "up"; o["flask"] = True
            o["eyes"] = "happy"; o["mouth"] = "laugh"
        elif i == 3:
            o["dy"] = -2; o["l_arm"] = "up"
            o["r_arm"] = "up"; o["flask"] = True
            o["eyes"] = "happy"; o["mouth"] = "laugh"
            o["sparks"] = [(7, 8), (44, 6), (6, 16), (45, 14)]
        elif i <= 6:
            o["dy"] = -2; o["l_arm"] = "free"; o["l_hand"] = (14, 20)
            o["r_arm"] = "free"; o["r_hand"] = (36, 20)
            o["eyes"] = "happy"; o["mouth"] = "laugh"
        elif i <= 8:
            o["dy"] = i - 7  # 0 then 1 (land squash)
            o["l_arm"] = "down"; o["r_arm"] = "flask"
            o["eyes"] = "happy"; o["mouth"] = "laugh"
        elif i <= 15:
            o["dy"] = [0, 1, 0, 1, 0, 1, 0, 1][i - 8]
            o["l_arm"] = "down"; o["r_arm"] = "flask"
            o["eyes"] = "happy"; o["mouth"] = "laugh"
        else:
            o["dy"] = 1 if i % 8 < 2 else 0
            o["dx"] = [0, 1, 1, 0, -1, -1][i % 6]
            o["l_arm"] = "free"; o["l_hand"] = (16, 24)
            o["r_arm"] = "flask"
            o["eyes"] = "happy"; o["mouth"] = "laugh"
            if i % 8 < 3: o["sparks"] = [(44, 8)]
    elif key == "notification":
        o["flask"] = True
        o["tail"] = 1 if 3 <= i <= 12 else 0
        if i <= 2:
            o["eyes"] = "crazy"; o["mouth"] = "grin"
        elif i <= 8:
            o["dy"] = -1; o["eyes"] = "shock"; o["mouth"] = "oh"
            o["ink"] = [lambda cv: bang(cv, True)]
        elif i <= 12:
            o["eyes"] = "look_u"; o["mouth"] = "oh"
            o["ink"] = [lambda cv: bang(cv, True)]
        else:
            o["eyes"] = "crazy"; o["mouth"] = "grin"
            if i == 13: o["ink"] = [lambda cv: bang(cv, True)]
    elif key == "compacting":
        o["flask"] = (i == 0) or (i >= 14)
        o["tail"] = "tuck" if i <= 11 else (i // 6) % 4
        if i == 0:
            o["l_arm"] = "down"; o["r_arm"] = "flask"
            o["eyes"] = "crazy"; o["mouth"] = "grin"
        elif i <= 2:
            o["l_arm"] = "free"; o["l_hand"] = (22, 27)
            o["r_arm"] = "free"; o["r_hand"] = (28, 27)
            o["eyes"] = "closed"; o["mouth"] = "grit"
        elif i <= 11:
            o["dy"] = 1 if i % 4 < 2 else 0
            o["l_arm"] = "hug"; o["r_arm"] = "hug"
            o["eyes"] = "closed"; o["mouth"] = "grit"
            side = (i % 4 < 2)
            def zip_(cv, _s=side):
                if _s: cv.px(17, 27, SPK); cv.px(17, 29, SPK)
                else: cv.px(34, 27, SPK); cv.px(34, 29, SPK)
            o["ink"] = [zip_]
        elif i <= 15:
            o["dy"] = 1 if i == 12 else 0
            o["l_arm"] = "hug" if i <= 13 else "down"
            o["r_arm"] = "hug" if i <= 13 else "flask"
            o["eyes"] = "closed" if i <= 13 else "crazy"
            o["mouth"] = "grit" if i <= 13 else "grin"
            if i == 14: o["poof"] = True
        else:
            o["eyes"] = "crazy"; o["mouth"] = "grin"
            o["r_arm"] = "flask"
    elif key == "sleeping":
        o["dy"] = 1 if (i % 8) in (6, 7) else 0
        o["eyes"] = "sleepy"; o["mouth"] = "sleep"
        o["l_arm"] = "down"; o["r_arm"] = "down"
        o["tail"] = "tuck"
        def zzz(cv, _i=i):
            z_shape(cv, 41, 9 - (_i // 8), 3)
            if _i >= 8: z_shape(cv, 44, 6 - (_i - 8) // 8, 4)
            if _i >= 16: z_shape(cv, 46, 2 - (_i - 16) // 8, 5)
        o["ink"] = [zzz]
    elif key == "waking":
        o["tail"] = "tuck" if i <= 5 else (i - 6) % 4
        if i <= 2:
            o["eyes"] = "sleepy"; o["mouth"] = "bigoh"
            o["l_arm"] = "up"; o["r_arm"] = "up"
        elif i <= 5:
            o["dy"] = -1; o["eyes"] = "sleepy"; o["mouth"] = "oh"
            o["l_arm"] = "up"; o["r_arm"] = "up"
        elif i <= 8:
            o["dx"] = [0, 1, 0][i - 6]
            o["eyes"] = "closed"; o["mouth"] = "sleep"
            o["l_arm"] = "free"; o["l_hand"] = (16, 26)
            o["r_arm"] = "free"; o["r_hand"] = (34, 26)
        elif i <= 10:
            o["eyes"] = "closed" if i == 9 else "crazy"
            o["mouth"] = "sleep" if i == 9 else "grin"
            o["l_arm"] = "down"; o["r_arm"] = "down"
        else:  # 11 — still: fully awake, flask back with a poof
            o["eyes"] = "crazy"; o["mouth"] = "grin"
            o["r_arm"] = "flask"; o["flask"] = True; o["poof"] = True
            o["l_arm"] = "down"
    elif key == "poke-left":
        o["flask"] = True
        o["tail"] = (i // 3) % 4
        if i <= 1:
            o["eyes"] = "crazy"; o["mouth"] = "grin"
        elif i == 2:
            o["eyes"] = "shock"; o["mouth"] = "oh"
            def imp(cv):
                spark(cv, 12, 22); cv.px(10, 20, SPK); cv.px(11, 25, SPK)
            o["ink"] = [imp]
        elif i <= 4:
            o["dx"] = i - 2  # 1, 2
            o["eyes"] = "shock"; o["mouth"] = "oh"
            o["l_arm"] = "free"; o["l_hand"] = (14, 21)
        elif i <= 6:
            o["dx"] = 6 - i  # 1, 0
            o["eyes"] = "annoyed"; o["mouth"] = "flat"
        else:
            o["eyes"] = "crazy" if i >= 8 else "annoyed"
            o["mouth"] = "grin" if i >= 9 else "flat"
    elif key == "poke-right":
        o["flask"] = True
        o["tail"] = (i // 3) % 4
        if i <= 1:
            o["eyes"] = "crazy"; o["mouth"] = "grin"
        elif i == 2:
            o["eyes"] = "shock"; o["mouth"] = "oh"
            o["flask_wobble"] = 1
            def imp(cv):
                spark(cv, 45, 16); cv.px(46, 13, SPK); cv.px(44, 20, SPK)
            o["ink"] = [imp]
        elif i <= 4:
            o["dx"] = 2 - i  # -1, -2
            o["eyes"] = "shock"; o["mouth"] = "oh"
            o["flask_wobble"] = 1
        elif i <= 6:
            o["dx"] = i - 6  # -1, 0
            o["eyes"] = "annoyed"; o["mouth"] = "flat"
        else:
            o["eyes"] = "crazy" if i >= 8 else "annoyed"
            o["mouth"] = "grin" if i >= 9 else "flat"
    elif key == "tickle":
        o["dx"] = [0, 1, 0, -1][i % 4]
        o["dy"] = 1 if i % 4 == 2 else 0
        ph = i % 4
        o["l_arm"] = "free"; o["l_hand"] = (13, 19) if ph < 2 else (15, 21)
        o["r_arm"] = "free"; o["r_hand"] = (37, 19) if ph >= 2 else (35, 21)
        o["eyes"] = "happy" if i < 12 else ("crazy" if i >= 14 else "happy")
        o["mouth"] = "laugh" if (i < 12 and ph < 2) else "grin"
        o["tail"] = ph
        if i % 6 < 2 and i < 12: o["sparks"] = [(44, 6)]
    elif key == "drag":
        o["dx"] = [0, 1, 0, -1][i % 4]
        o["dy"] = -1 if i % 2 else 0
        ph = i % 2
        o["l_arm"] = "free"; o["l_hand"] = (13, 18 + ph)
        o["r_arm"] = "free"; o["r_hand"] = (37, 18 + 1 - ph)
        o["eyes"] = "shock"; o["mouth"] = "oh"
        o["tail"] = "up"
        motion = (i % 2 == 0)
        def ml(cv, _m=motion): motion_lines(cv, _m)
        o["ink"] = [ml]
    return o

# ---------------------------------------------------------------- sheets -----
def build_key(key, n):
    """Write one animation's body and ink sheets; the build adds the gutter."""
    rows = (n + COLS - 1) // COLS
    size = (COLS * GW, rows * GH)
    body, ink = Image.new("RGBA", size), Image.new("RGBA", size)
    for i in range(n):
        cv = Canvas()
        draw_rat(cv, opts(key, i, n))
        finish(cv)
        at = (i % COLS * GW, i // COLS * GH)
        body.paste(to_image(cv.g), at)
        ink.paste(to_image(cv.ik), at)
    body.save(os.path.join(OUTDIR, f"{key}.png"), optimize=True)
    ink.save(os.path.join(OUTDIR, f"{key}-ink.png"), optimize=True)

if __name__ == "__main__":
    for key, (n, _still) in KEYS.items():
        build_key(key, n)
    print(f"wrote {len(KEYS)} animations to {OUTDIR}")
