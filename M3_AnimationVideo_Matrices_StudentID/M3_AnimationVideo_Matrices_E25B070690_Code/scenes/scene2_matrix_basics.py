"""Scene 2 - Understanding matrices from zero: rows, columns, dimensions, entries a_ij."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scenes.common import *


class Scene2MatrixBasics(Base):
    def construct(self):
        self.set_heading("What is a matrix?")

        # --- row and column with everyday objects ---------------------------
        self.mark("row of objects")
        row_objs = VGroup(bowl("rice"), bowl("paneer"), bowl("veg")).arrange(RIGHT, buff=0.5).move_to([-3.3, 0.6, 0])
        row_arrow = Arrow(row_objs.get_left() + DOWN * 0.75, row_objs.get_right() + DOWN * 0.75,
                          color=COST, buff=0, stroke_width=6)
        row_word = T("side by side  →  a ROW", 32, COST, weight=BOLD).next_to(row_arrow, DOWN, buff=0.25)
        self.play(LaggedStart(*[FadeIn(o, shift=RIGHT * 0.3) for o in row_objs], lag_ratio=0.25), run_time=1.2)
        self.play(GrowArrow(row_arrow), FadeIn(row_word), run_time=0.8)
        self.say("Things placed side by side, left to right, make a horizontal ROW.", wait=1.5)

        self.mark("column of objects")
        col_objs = VGroup(cup("#C68B59", 0.8, steam=False), cup("#C68B59", 0.8, steam=False),
                          cup("#C68B59", 0.8, steam=False)).arrange(DOWN, buff=0.25).move_to([3.0, 0.5, 0])
        col_arrow = Arrow(col_objs.get_top() + RIGHT * 0.85, col_objs.get_bottom() + RIGHT * 0.85,
                          color=CAL, buff=0, stroke_width=6)
        col_word = T("stacked  ↓\na COLUMN", 32, CAL, weight=BOLD).next_to(col_arrow, RIGHT, buff=0.3)
        self.play(LaggedStart(*[FadeIn(o, shift=DOWN * 0.3) for o in col_objs], lag_ratio=0.25), run_time=1.2)
        self.play(GrowArrow(col_arrow), FadeIn(col_word), run_time=0.8)
        self.say("Things stacked from top to bottom make a vertical COLUMN.", wait=1.5)
        self.play(*[FadeOut(m) for m in [row_objs, row_arrow, row_word, col_objs, col_arrow, col_word]], run_time=0.6)

        # --- the canteen table ---------------------------------------------
        self.mark("canteen table")
        A = Mat(A_DATA, font_size=44, cell_w=1.55, cell_h=0.8).move_to([0.6, 0.1, 0])
        lines = table_lines(A)
        cl = col_labels(A, ["Rice", "Paneer", "Veg"], ING_COLORS, size=28)
        rl = row_labels(A, PROP_NAMES, PROP_COLORS, size=28)
        self.play(Create(lines), FadeIn(A.entries), FadeIn(cl), FadeIn(rl), run_time=1.2)

        rb = A.row_box(0, COST, fill=0.15)
        self.play(Create(rb), run_time=0.6)
        self.say("Row 1 (Cost): the cost of every ingredient.", wait=1.2)
        rbs = [A.row_box(i, PROP_COLORS[i], fill=0.15) for i in (1, 2)]
        self.play(LaggedStart(*[Create(r) for r in rbs], lag_ratio=0.4), run_time=1.0)
        self.say("Each row = one property: cost, calories, protein.", wait=1.2)
        self.play(*[FadeOut(r) for r in [rb] + rbs], run_time=0.4)

        cb = A.col_box(0, RICE, fill=0.15)
        self.play(Create(cb), run_time=0.6)
        self.say("Column 1 (Rice): everything we know about rice.", wait=1.2)
        cbs = [A.col_box(j, ING_COLORS[j], fill=0.15) for j in (1, 2)]
        self.play(LaggedStart(*[Create(c) for c in cbs], lag_ratio=0.4), run_time=1.0)
        self.say("Each column = one ingredient: rice, paneer, vegetables.", wait=1.2)
        self.play(*[FadeOut(c) for c in [cb] + cbs], run_time=0.4)

        # --- definition -----------------------------------------------------
        self.mark("definition")
        Alab = T("A =", 48, INK, weight=BOLD).next_to(A.brackets[0], LEFT, buff=0.3)
        self.play(FadeOut(lines), FadeIn(A.brackets, scale=1.1), rl.animate.shift(LEFT * 1.45), FadeIn(Alab),
                  run_time=1.0)
        self.say("A MATRIX is a rectangular arrangement of numbers in rows and columns.", wait=2.0, color=GOLD)

        # --- dimensions ----------------------------------------------------
        self.mark("dimensions")
        rnums = VGroup(*[T(f"row {i+1}", 22, PROP_COLORS[i]) .next_to(A.cells[i][2], RIGHT, buff=0.45)
                         for i in range(3)])
        cnums = VGroup(*[T(f"col {j+1}", 22, ING_COLORS[j]).next_to(A.cells[2][j], DOWN, buff=0.25)
                         for j in range(3)])
        self.play(LaggedStart(*[FadeIn(r, shift=LEFT * 0.2) for r in rnums], lag_ratio=0.3), run_time=1.0)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.2) for c in cnums], lag_ratio=0.3), run_time=1.0)
        dim = VGroup(T("3 rows", 40, COST, weight=BOLD), T("×", 40, MUTED), T("3 columns", 40, RICE, weight=BOLD))
        dim.arrange(RIGHT, buff=0.25)
        dim_box = VGroup(SurroundingRectangle(dim, color=GOLD, buff=0.2, corner_radius=0.15), dim)
        size_t = T("→  A is a  3 × 3  matrix", 32, GOLD)
        VGroup(dim_box, size_t).arrange(RIGHT, buff=0.4).move_to([A.get_x(), -2.25, 0])
        self.play(FadeIn(dim_box, shift=LEFT * 0.3), run_time=0.8)
        self.play(FadeIn(size_t), run_time=0.5)
        self.unsay()
        self.wait(1.0)
        self.say("Dimensions are always written as  (number of rows) × (number of columns).", wait=2.5)
        self.play(FadeOut(rnums), FadeOut(cnums), FadeOut(dim_box), FadeOut(size_t), run_time=0.5)

        # --- entries a_ij ---------------------------------------------------
        self.mark("entries a_ij")
        self.play(VGroup(A, rl, cl, Alab).animate.shift(LEFT * 0.8), run_time=0.6)
        aij = VGroup(MT("a<sub>ij</sub>", 60, INK), T("= the number in\n   row i, column j", 26, INK)).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        aij.move_to([2.6, 1.7, 0], aligned_edge=LEFT)
        self.play(FadeIn(aij, shift=LEFT * 0.3), run_time=0.8)
        self.say("Every entry has an address:  a<sub>ij</sub>  means row i, column j.", wait=1.0)

        def point_at(i, j, label_markup, meaning, wait):
            rarrow = Arrow(rl[i].get_left() + LEFT * 0.6, rl[i].get_left() + LEFT * 0.05, color=PROP_COLORS[i],
                           buff=0, stroke_width=6, max_tip_length_to_length_ratio=0.4)
            carrow = Arrow(cl[j].get_top() + UP * 0.6, cl[j].get_top() + UP * 0.05, color=ING_COLORS[j],
                           buff=0, stroke_width=6, max_tip_length_to_length_ratio=0.4)
            rstrip = A.row_box(i, PROP_COLORS[i], sw=2, fill=0.12)
            cstrip = A.col_box(j, ING_COLORS[j], sw=2, fill=0.12)
            self.play(GrowArrow(rarrow), FadeIn(rstrip), run_time=0.6)
            self.play(GrowArrow(carrow), FadeIn(cstrip), run_time=0.6)
            hit = A.cell_box(i, j, GOLD, sw=6)
            lab = MT(label_markup, 44, GOLD).next_to(aij, DOWN, buff=0.5).align_to(aij, LEFT)
            mean = T(meaning, 24, INK).next_to(lab, DOWN, buff=0.25).align_to(aij, LEFT)
            self.play(Create(hit), A.entries[i][j].animate.scale(1.25).set_color(GOLD), run_time=0.6)
            self.play(FadeIn(lab, shift=LEFT * 0.2), FadeIn(mean), run_time=0.6)
            self.wait(wait)
            self.play(*[FadeOut(m) for m in [rarrow, carrow, rstrip, cstrip, hit, lab, mean]],
                      A.entries[i][j].animate.scale(1 / 1.25).set_color(INK), run_time=0.5)

        point_at(1, 2, "a<sub>23</sub> = 80", "row 2 = Calories\ncolumn 3 = Veg\n→ 1 unit of veg = 80 kcal", 2.5)
        point_at(0, 1, "a<sub>12</sub> = 60", "row 1 = Cost\ncolumn 2 = Paneer\n→ 1 unit of paneer = ₹60", 2.0)
        self.say("The position tells you the meaning. Every number has a job!", wait=2.5, color=GOLD)
        self.clear_all()
