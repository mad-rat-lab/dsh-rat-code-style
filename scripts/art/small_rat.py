# -*- coding: utf-8 -*-
"""The little side-view rat that runs with the mascot in the chase scene.

Local coordinates: the anchor is the ground under the rat's centre and +x is the
way it faces. Colours are draw-rat.py's palette indices, so it shares his fur.
"""
CANON = (26, 33)      # where the feet stand in the 52x36 cell it is drawn in


def _rat_tail(cv, variant, tx, ty):
    paths = {
        "up":   [(0, 0), (-3, -1), (-6, -2), (-8, -5), (-8, -8)],
        "run":  [(0, 0), (-3, 0), (-6, -1), (-9, -3), (-10, -6)],
        "tuck": [(0, 0), (-3, 0), (-5, -1), (-6, -3)],
        "scared": [(0, 0), (-2, -2), (-4, -5), (-4, -8), (-3, -10)],
    }
    pts = [(tx + p[0], ty + p[1]) for p in paths[variant]]
    for i in range(len(pts) - 1):
        cv.line(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], 3)  # FURD
    cv.px(pts[-1][0], pts[-1][1], 4)  # FURL tip


def draw_rat_side(cv, pose="peek", face=1):
    f = face
    if pose == "peek":
        # head + paws above a ledge (ledge drawn by scene); head centre (0,-3)
        cv.ellipse(0, -3, 4, 4, 2)                       # FUR head
        cv.ellipse(-2, -7, 2, 2, 2); cv.px(-2, -7, 6)   # ear + inner PNK
        cv.ellipse(2, -3, 2, 2, 5)                       # MUZ muzzle
        cv.px(4, -3, 6)                                  # nose
        cv.rect(0, -4, 1, -3, 8)                         # wide eye BLK
        cv.px(1, -4, 7)
        cv.px(-1, 0, 6); cv.px(1, 0, 6)                   # paws on ledge
    elif pose == "run":
        # panicked sprint: stretched body, ears back, mouth open
        cv.ellipse(-1, -5, 7, 3, 2)                      # FUR body stretched
        cv.ellipse(5, -7, 4, 3, 2)                       # head
        cv.ellipse(2, -10, 2, 1, 2); cv.px(2, -10, 6)    # ear swept back
        cv.px(8, -7, 6); cv.px(9, -7, 6)                 # nose
        cv.rect(6, -6, 7, -5, 16)                        # open mouth MTH
        cv.rect(5, -8, 6, -8, 8)                         # eye
        cv.px(5, -9, 8)
        _rat_tail(cv, "run", -7, -5)
        # legs extended
        cv.line(3, -3, 6, 0, 3); cv.line(-3, -3, -6, 0, 3)
        cv.line(4, -3, 7, -1, 3); cv.line(-4, -3, -7, -1, 3)
        # motion streaks behind
        for i, yy in enumerate((-3, -6, -9)):
            cv.line(-10 - i, yy, -14 - i, yy, 7)
    elif pose == "cover":
        # crouched, both paws over head, eyes shut tight
        cv.ellipse(-1, -4, 6, 4, 2)                      # body low
        cv.ellipse(4, -6, 4, 3, 2)                       # head ducked
        cv.ellipse(1, -9, 2, 1, 2); cv.px(1, -9, 6)      # ear flat
        cv.rect(3, -7, 4, -7, 8)                         # shut eye
        cv.px(3, -10, 6); cv.px(5, -10, 6)               # paws on head PNK
        cv.px(2, -11, 2); cv.px(4, -11, 2); cv.px(6, -11, 2)
        _rat_tail(cv, "scared", -6, -5)
        cv.px(-4, 0, 6); cv.px(-2, 0, 6)                 # feet tucked
    elif pose == "leap":
        # mid-leap: body arched, all legs trailing, mouth open
        cv.ellipse(0, -6, 6, 3, 2)
        cv.ellipse(5, -9, 4, 3, 2)
        cv.ellipse(2, -12, 2, 1, 2); cv.px(2, -12, 6)
        cv.px(8, -9, 6)
        cv.rect(6, -8, 7, -7, 16)
        cv.rect(5, -10, 6, -10, 8)
        _rat_tail(cv, "scared", -5, -7)
        cv.line(2, -4, 4, -1, 3); cv.line(-2, -4, -4, -1, 3)
        cv.line(3, -4, 6, -2, 3); cv.line(-3, -4, -6, -2, 3)


def small_rat(rat, pose):
    """The small rat facing right as a 52x36 picture, feet at CANON; `rat` is draw-rat.py."""
    cv = rat.Canvas()
    cv.ox, cv.oy = CANON
    draw_rat_side(cv, pose)
    rat.auto_outline(cv.g)
    return rat.to_image(cv.g)
