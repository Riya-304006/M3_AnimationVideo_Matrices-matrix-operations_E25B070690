"""Scene 5 - Interpretation: dimensions, what the product means, order, binary images."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scenes.common import *

BA_DATA = [[220, 310, 110], [208, 286, 86], [224, 328, 113]]  # verified in tools/verify_math.py
X0 = [[0, 0, 0, 0], [0, 1, 1, 0], [0, 1, 1, 0], [0, 0, 0, 0]]
U = [[0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1], [0, 0, 0, 0]]
UX0 = [[0, 1, 1, 0], [0, 1, 1, 0], [0, 0, 0, 0], [0, 0, 0, 0]]


def pixels(M, size=0.55, color=ACCENT):
    g = VGroup()
    for i, r in enumerate(M):
        for j, v in enumerate(r):
            g.add(Square(size, stroke_color=MUTED, stroke_width=2, fill_color=color if v else PANEL,
                         fill_opacity=1).move_to([j * size, -i * size, 0]))
    return g.move_to(ORIGIN)


class Scene5Interpretation(Base):
    def construct(self):
        self.set_heading("Dimensions: when can we multiply?")
        self.mark("dimensions of the canteen product")
        top = VGroup(T("A", 44, INK, weight=BOLD), T("B", 44, INK, weight=BOLD), T("=", 44, MUTED),
                     T("AB", 44, GOLD, weight=BOLD)).arrange(RIGHT, buff=0.9).move_to([0, 2.2, 0])
        dims = VGroup(T("3 × 3", 30, MUTED).next_to(top[0], DOWN, buff=0.15),
                      T("3 × 3", 30, MUTED).next_to(top[1], DOWN, buff=0.15),
                      T("3 × 3", 30, GOLD).next_to(top[3], DOWN, buff=0.15))
        self.play(FadeIn(top), FadeIn(dims), run_time=0.8)
        self.say("Our canteen: a 3 × 3 matrix times a 3 × 3 matrix gives a 3 × 3 answer.", wait=1.5)

        # general rule
        self.mark("general rule (m x n)(n x p) = (m x p)")
        toks = ["(", "m", "×", "n", ")", "(", "n", "×", "p", ")", "=", "(", "m", "×", "p", ")"]
        cols = {1: ACCENT, 3: GOLD, 6: GOLD, 8: ACCENT, 12: ACCENT, 14: ACCENT}
        gen = VGroup(*[T(t, 50, cols.get(k, INK), weight=BOLD if k in cols else NORMAL) for k, t in enumerate(toks)])
        gen.arrange(RIGHT, buff=0.12).move_to([0, 0.2, 0])
        gen[10].shift(RIGHT * 0.2)
        gen[11:].shift(RIGHT * 0.4)
        self.play(FadeIn(gen[:10]), run_time=0.8)
        arc = ArcBetweenPoints(gen[3].get_top() + UP * 0.1, gen[6].get_top() + UP * 0.1, angle=-PI / 2,
                               color=GOLD, stroke_width=4)
        must = T("must match", 26, GOLD, weight=BOLD).next_to(arc, UP, buff=0.08)
        self.play(Create(arc), FadeIn(must), run_time=0.7)
        self.say("The first matrix's COLUMNS must equal the second matrix's ROWS (the inside numbers).",
                 wait=1.8)
        self.play(*[FadeIn(gen[k]) for k in (10, 11, 13, 15)], TransformFromCopy(gen[1], gen[12]), TransformFromCopy(gen[8], gen[14]),
                  run_time=1.0)
        self.say("The OUTSIDE numbers give the size of the answer: m × p.", wait=1.6)

        # meaning
        self.mark("meaning of the dimensions")
        mean = VGroup(T("(properties ×", 28, INK), T("ingredients", 28, GOLD, weight=BOLD), T(")", 28, INK),
                      T("(", 28, INK), T("ingredients", 28, GOLD, weight=BOLD), T("× dishes)", 28, INK),
                      T("=", 28, MUTED), T("(properties × dishes)", 28, ACCENT, weight=BOLD))
        mean.arrange(RIGHT, buff=0.14).move_to([0, -1.2, 0])
        mean[3:].shift(RIGHT * 0.15)
        mean[6:].shift(RIGHT * 0.2)
        lnk = ArcBetweenPoints(mean[1].get_bottom() + DOWN * 0.08, mean[4].get_bottom() + DOWN * 0.08,
                               angle=PI / 2.5, color=GOLD, stroke_width=4)
        labs = VGroup(T("A", 24, MUTED).next_to(VGroup(mean[0], mean[2]), UP, buff=0.12),
                      T("B", 24, MUTED).next_to(VGroup(mean[3], mean[5]), UP, buff=0.12),
                      T("AB", 24, MUTED).next_to(mean[7], UP, buff=0.12))
        self.play(FadeIn(mean[:6]), FadeIn(labs[:2]), run_time=0.8)
        self.play(Create(lnk), run_time=0.5)
        self.say("Each recipe needs an amount for EVERY ingredient: that is why the inner sizes match.",
                 wait=1.8)
        self.play(FadeIn(mean[6:]), FadeIn(labs[2]), run_time=0.6)
        self.say("And the answer is a table of properties for each dish: the menu!", wait=2.0)
        self.clear_all()

        # incompatible
        self.set_heading("When it does NOT work")
        self.mark("incompatible dimensions")
        A = Mat(A_DATA, font_size=32, cell_w=0.95, cell_h=0.55)
        B2 = Mat([[1, 1, 0], [0, 1, 2]], font_size=32, cell_w=0.7, cell_h=0.55, row_colors=[RICE, PANEER])
        grp = VGroup(A, B2).arrange(RIGHT, buff=0.4).move_to([-3.2, 0.8, 0])
        d1 = T("3 × 3", 28, MUTED).next_to(A, DOWN, buff=0.2)
        d2 = T("2 × 3", 28, MUTED).next_to(B2, DOWN, buff=0.2)
        rl2 = VGroup(T("rice", 24, RICE), T("paneer", 24, PANEER), T("veg = ?", 24, BAD, weight=BOLD))
        for k in range(2):
            rl2[k].next_to(B2.cells[k][2], RIGHT, buff=0.35)
        rl2[2].next_to(rl2[1], DOWN, buff=0.25).align_to(rl2[1], LEFT)
        neq = T("3 ≠ 2", 44, BAD, weight=BOLD).move_to([4.2, 1.3, 0])
        cross = T("✗  cannot multiply", 34, BAD, weight=BOLD).next_to(neq, DOWN, buff=0.3)
        self.play(FadeIn(grp), FadeIn(d1), FadeIn(d2), FadeIn(rl2[:2]), run_time=0.8)
        self.play(d1[-1].animate.set_color(BAD), d2[0].animate.set_color(BAD), FadeIn(neq), FadeIn(rl2[2]),
                  run_time=0.7)
        self.play(FadeIn(cross), run_time=0.5)
        self.say("A recipe book with only rice and paneer rows: how much vegetable? Unknown, so no product.",
                 wait=2.5)

        # order matters
        self.mark("AB vs BA")
        self.play(*[FadeOut(m) for m in [grp, d1, d2, rl2, neq, cross]], run_time=0.5)
        ab = Mat(AB_DATA, font_size=32, cell_w=0.95, cell_h=0.55)
        ba = Mat(BA_DATA, font_size=32, cell_w=0.95, cell_h=0.55, color=MUTED)
        row = VGroup(T("AB =", 34, GOLD, weight=BOLD), ab, T("≠", 50, BAD, weight=BOLD), T("BA =", 34, MUTED, weight=BOLD), ba)
        row.arrange(RIGHT, buff=0.3).move_to([0, 0.8, 0])
        self.play(FadeIn(row), run_time=0.8)
        note = T("Order matters!  Even when both AB and BA exist, they need not be equal.", 28, INK).move_to([0, -1.0, 0])
        self.play(FadeIn(note), run_time=0.5)
        self.say("Swapping the order changes the answer (and BA has no meaning in our canteen).", wait=2.5)
        self.clear_all()

        # binary images
        self.set_heading("Matrices you can see: binary images")
        self.mark("binary image")
        pic = pixels(X0).move_to([-3.6, 0.4, 0])
        X = Mat(X0, font_size=32, cell_w=0.6, cell_h=0.55).move_to([0.2, 0.4, 0])
        key = T("1 = shaded pixel,  0 = empty pixel", 26, MUTED).next_to(VGroup(pic, X), UP, buff=0.4)
        lab = T("X", 30, INK, weight=BOLD).next_to(X, DOWN, buff=0.2)
        self.play(FadeIn(pic), FadeIn(X), FadeIn(key), FadeIn(lab), run_time=0.8)
        self.say("A black-and-white picture is just a grid of 0s and 1s: a matrix!", wait=1.5)
        Um = Mat(U, font_size=26, cell_w=0.45, cell_h=0.45).move_to([4.6, 0.4, 0])
        ulab = T("U  (shift up)", 24, GOLD).next_to(Um, DOWN, buff=0.2)
        self.play(FadeIn(Um), FadeIn(ulab), run_time=0.6)
        newX = Mat(UX0, font_size=32, cell_w=0.6, cell_h=0.55).move_to(X)
        newpic = pixels(UX0).move_to(pic)
        newlab = T("UX", 30, GOLD, weight=BOLD).move_to(lab)
        self.play(Transform(pic, newpic), Transform(X.entries, newX.entries), Transform(lab, newlab), run_time=1.5)
        self.say("Multiplying by U on the LEFT moves complete ROWS: the picture moves up.", wait=2.5)
        self.clear_all()
