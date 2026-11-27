"""Scene 3 - Matrix addition and scalar multiplication (visual intuition)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scenes.common import *

P_DATA = [[1, 2], [3, 4]]
Q_DATA = [[5, 1], [2, 3]]


def packs(n, color, cols=4, r=0.09):
    """n little tea/coffee packets drawn as rounded squares."""
    g = VGroup(*[RoundedRectangle(width=2 * r, height=2.4 * r, corner_radius=0.03, fill_color=color,
                                  fill_opacity=1, stroke_color=WHITE, stroke_width=1) for _ in range(n)])
    if n:
        g.arrange_in_grid(cols=cols, buff=0.07)
    return g


class Scene3BasicOperations(Base):
    def construct(self):
        # ================= A. ADDITION ===================================
        self.set_heading("Matrix addition: combine matching information")
        self.mark("addition")
        A = Mat(P_DATA, font_size=50, cell_w=1.05, cell_h=0.9)
        B = Mat(Q_DATA, font_size=50, cell_w=1.05, cell_h=0.9)
        R = Mat([["1+5", "2+1"], ["3+2", "4+3"]], font_size=46, cell_w=1.55, cell_h=0.9)
        plus = T("+", 56, MUTED)
        eq = T("=", 56, MUTED)
        row = VGroup(A, plus, B, eq, R).arrange(RIGHT, buff=0.45).move_to([0.9, 0.0, 0])
        for e in [x for r_ in R.entries for x in r_]:
            e.set_opacity(0)
        tea_col, cof_col = "#E9C89B", "#C9A27E"
        rl = row_labels(A, ["Tea packs", "Coffee packs"], [tea_col, cof_col], size=26, buff=0.3)
        titles = VGroup(T("Store room 1", 28, ACCENT, weight=BOLD).next_to(A, UP, buff=0.75),
                        T("Store room 2", 28, ACCENT, weight=BOLD).next_to(B, UP, buff=0.75),
                        T("Total stock", 28, GOLD, weight=BOLD).next_to(R, UP, buff=0.75))
        cls = VGroup(col_labels(A, ["Small", "Large"], size=22), col_labels(B, ["Small", "Large"], size=22),
                     col_labels(R, ["Small", "Large"], size=22))
        self.play(FadeIn(titles[0]), FadeIn(A), FadeIn(rl), FadeIn(cls[0]), run_time=0.9)
        self.play(FadeIn(titles[1]), FadeIn(B), FadeIn(cls[1]), FadeIn(plus), run_time=0.9)
        self.say("Two store rooms record their tea and coffee packs in the same layout.", wait=1.5)
        self.play(FadeIn(eq), FadeIn(R.brackets), FadeIn(titles[2]), FadeIn(cls[2]), run_time=0.6)
        self.say("To get the total, add the numbers in MATCHING positions.", wait=0.8)

        for i in range(2):
            for j in range(2):
                ba, bb, br = A.cell_box(i, j, GOLD, fill=0.15), B.cell_box(i, j, GOLD, fill=0.15), R.cell_box(i, j, GOLD, fill=0.12)
                self.play(Create(ba), Create(bb), Create(br), run_time=0.45)
                target = R.entries[i][j]
                ca, cb = A.entries[i][j].copy(), B.entries[i][j].copy()
                self.play(ca.animate.move_to(target.get_left() + RIGHT * 0.18),
                          cb.animate.move_to(target.get_right() + LEFT * 0.18), run_time=0.7)
                self.remove(ca, cb)
                target.set_opacity(1)
                self.add(target)
                self.wait(0.35)
                self.play(FadeOut(ba), FadeOut(bb), FadeOut(br), run_time=0.3)
        S = Mat([[6, 3], [5, 7]], font_size=50, cell_w=1.55, cell_h=0.9, color=GOLD).move_to(R)
        self.wait(0.6)
        self.play(*[Transform(R.entries[i][j], S.entries[i][j]) for i in range(2) for j in range(2)], run_time=1.0)
        self.say("A + B = [[6, 3], [5, 7]]: e.g. 1 small tea pack + 5 small tea packs = 6.", wait=2.0)

        # why same size?
        self.mark("same size rule")
        grp = VGroup(A, B, R, plus, eq, rl, titles, cls)
        self.play(grp.animate.scale(0.6).to_edge(UP, buff=1.15), run_time=0.8)
        X = Mat([[1, 2], [3, 4]], font_size=40, cell_w=0.9, cell_h=0.72)
        Y = Mat([[5, 1, 7], [2, 3, 9]], font_size=40, cell_w=0.9, cell_h=0.72)
        bad = VGroup(X, T("+", 44, MUTED), Y).arrange(RIGHT, buff=0.4).move_to([-0.8, -1.55, 0])
        dims = VGroup(T("2 × 2", 26, MUTED).next_to(X, DOWN, buff=0.15), T("2 × 3", 26, MUTED).next_to(Y, DOWN, buff=0.15))
        orphan = Y.col_box(2, BAD, fill=0.15)
        cross = T("✗  no partner!", 34, BAD, weight=BOLD).next_to(bad, RIGHT, buff=0.5)
        self.play(FadeIn(bad), FadeIn(dims), run_time=0.7)
        self.play(Create(orphan), FadeIn(cross, shift=LEFT * 0.2), run_time=0.7)
        self.say("Both matrices must have the SAME dimensions, so every entry has a partner.", wait=2.5)
        self.clear_all()

        # ================= B. SCALAR MULTIPLICATION ======================
        self.set_heading("Scalar multiplication: scale everything")
        self.mark("scalar multiplication")
        A2 = Mat(P_DATA, font_size=50, cell_w=1.05, cell_h=0.9)
        two = T("2", 64, GOLD, weight=BOLD)
        eq2 = T("=", 56, MUTED)
        D = Mat([[2, 4], [6, 8]], font_size=50, cell_w=1.05, cell_h=0.9, color=GOLD)
        line = VGroup(two, A2, eq2, D).arrange(RIGHT, buff=0.4).move_to([-3.4, 0.2, 0])
        for e in [x for r_ in D.entries for x in r_]:
            e.set_opacity(0)
        lab2 = T("2A", 40, GOLD, weight=BOLD).next_to(D, UP, buff=0.3)
        labA = T("A", 40, INK, weight=BOLD).next_to(A2, UP, buff=0.3)
        self.play(FadeIn(A2), FadeIn(labA), run_time=0.7)

        # packet panels on the right: one panel per entry
        panels = VGroup()
        stacks = []
        for i in range(2):
            for j in range(2):
                n = P_DATA[i][j]
                box = RoundedRectangle(width=2.3, height=1.55, corner_radius=0.12, fill_color=PANEL2,
                                       fill_opacity=1, stroke_color=MUTED, stroke_width=1.5)
                box.move_to([2.0 + j * 2.55, 0.95 - i * 1.8, 0])
                p = packs(n, "#E9C89B" if i == 0 else "#C9A27E").move_to(box.get_center() + UP * 0.12)
                cnt = T(str(n), 26, INK).next_to(box.get_bottom(), UP, buff=0.08)
                panels.add(VGroup(box, p, cnt))
                stacks.append((box, p, cnt))
        ptitle = T("packs on the shelves", 24, MUTED).next_to(panels, UP, buff=0.2)
        self.play(FadeIn(panels, lag_ratio=0.1), FadeIn(ptitle), run_time=1.0)
        self.say("Tomorrow the canteen wants DOUBLE of every item.", wait=1.0)
        self.play(FadeIn(two, scale=1.5), run_time=0.6)

        k = 0
        for i in range(2):
            for j in range(2):
                box, p, cnt = stacks[k]
                n = P_DATA[i][j]
                tok = T("×2", 28, GOLD, weight=BOLD).move_to(two)
                hl = A2.cell_box(i, j, GOLD, fill=0.15)
                self.play(Create(hl), tok.animate.next_to(A2.entries[i][j], UR, buff=0.02), run_time=0.5)
                newp = packs(2 * n, p[0].get_fill_color(), cols=4).move_to(box.get_center() + UP * 0.12)
                newc = T(str(2 * n), 26, GOLD, weight=BOLD).move_to(cnt)
                cp = A2.entries[i][j].copy()
                self.play(Transform(p, newp), Transform(cnt, newc),
                          Transform(cp, D.entries[i][j].copy().set_opacity(1)), FadeOut(tok),
                          run_time=0.8)
                self.remove(cp)
                D.entries[i][j].set_opacity(1)
                self.add(D.entries[i][j])
                self.play(FadeOut(hl), run_time=0.25)
                if k == 0:
                    self.play(FadeIn(eq2), FadeIn(D.brackets), FadeIn(lab2), run_time=0.4)
                k += 1
        self.say("2A: EVERY entry is multiplied by the same number, 2.", wait=2.0)
        self.say("A single number that scales a matrix is called a SCALAR.", wait=2.5, color=GOLD)
        self.clear_all()
