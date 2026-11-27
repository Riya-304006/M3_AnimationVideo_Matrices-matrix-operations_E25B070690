"""Scene 4 - Matrix multiplication, three connected viewpoints (worked example).

4A  traditional row-column (entry by entry)
4B  Column Multiplication  (A v = combination of complete columns of A)
4C  a matrix on the right is a recipe book  (AB = [A b1 | A b2 | A b3])
4D  Row Multiplication  (row i of AB = (row i of A) B = combination of rows of B)
4E  why each viewpoint is useful
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scenes.common import *


def colvec(vals, colors=None, font_size=34, cell_h=0.55, cell_w=None, color=INK):
    data = [[v] for v in vals]
    cs = [[c] for c in colors] if colors else None
    return Mat(data, font_size=font_size, cell_h=cell_h, cell_w=cell_w, colors=cs, color=color, bracket_width=3)


def rowvec(vals, color=INK, font_size=32, cell_w=0.72, cell_h=0.55):
    return Mat([vals], font_size=font_size, cell_w=cell_w, cell_h=cell_h, color=color, bracket_width=3)


def top_layout(with_ab_entries=False, b_dim=False):
    """rl | A  B  =  AB   (used by 4C and 4D)."""
    A = Mat(A_DATA, font_size=38, cell_w=1.15, cell_h=0.62)
    B = Mat(B_DATA, font_size=38, cell_w=0.8, cell_h=0.62, row_colors=ING_COLORS)
    AB = Mat(AB_DATA, font_size=38, cell_w=1.15, cell_h=0.62, color=INK)
    eq = T("=", 44, MUTED)
    row = VGroup(A, B, eq, AB).arrange(RIGHT, buff=0.45)
    row.move_to([0.95, 0.95, 0])
    rl = row_labels(A, PROP_NAMES, PROP_COLORS, size=22, buff=0.25)
    VGroup(row, rl).set_x(0)
    cla = col_labels(A, ING_NAMES, ING_COLORS, size=20, buff=0.18)
    clb = col_labels(B, ["D1", "D2", "D3"], [ACCENT] * 3, size=20, buff=0.18)
    clab = col_labels(AB, ["D1", "D2", "D3"], [ACCENT] * 3, size=20, buff=0.18)
    names = VGroup(T("A  (ingredient profiles)", 20, MUTED).next_to(A, DOWN, buff=0.2),
                   T("B  (recipe book)", 20, MUTED).next_to(B, DOWN, buff=0.2),
                   T("AB  (finished menu)", 20, MUTED).next_to(AB, DOWN, buff=0.2))
    return A, B, AB, eq, rl, cla, clb, clab, names


# ===========================================================================
class Scene4ATraditional(Base):
    def construct(self):
        self.set_heading("Matrix multiplication: the familiar way")
        self.mark("traditional method")
        P = Mat([[1, 2], [2, 5]], font_size=50, cell_w=1.0, cell_h=0.9)
        Q = Mat([[3, 1], [2, 0]], font_size=50, cell_w=1.0, cell_h=0.9)
        R = Mat([[7, 1], [16, 2]], font_size=50, cell_w=1.2, cell_h=0.9, color=GOLD)
        eq = T("=", 56, MUTED)
        top = VGroup(P, Q, eq, R).arrange(RIGHT, buff=0.45).move_to([0, 0.9, 0])
        for r in R.entries:
            for e in r:
                e.set_opacity(0)
        self.play(FadeIn(P), FadeIn(Q), FadeIn(eq), FadeIn(R.brackets), run_time=0.8)
        self.say("In school: take a ROW of the first and a COLUMN of the second.", wait=1.0)

        def entry(i, j, slow=True):
            rb = P.row_box(i, ACCENT, fill=0.12)
            cb = Q.col_box(j, GOLD, fill=0.12)
            tb = R.cell_box(i, j, GOLD)
            self.play(Create(rb), Create(cb), Create(tb), run_time=0.6 if slow else 0.4)
            a1, a2 = P.data[i]
            b1, b2 = Q.data[0][j], Q.data[1][j]
            parts = VGroup(T(a1, 44, ACCENT), T("×", 40, MUTED), T(b1, 44, GOLD), T("+", 40, MUTED),
                           T(a2, 44, ACCENT), T("×", 40, MUTED), T(b2, 44, GOLD), T("=", 40, MUTED),
                           T(f"{a1*b1} + {a2*b2}", 44, INK), T("=", 40, MUTED), T(a1 * b1 + a2 * b2, 48, GOLD, weight=BOLD))
            parts.arrange(RIGHT, buff=0.22).move_to([0, -1.35, 0])
            rt = 0.6 if slow else 0.35
            self.play(TransformFromCopy(P.entries[i][0], parts[0]), FadeIn(parts[1]),
                      TransformFromCopy(Q.entries[0][j], parts[2]), run_time=rt)
            if slow:
                self.wait(0.6)
            self.play(FadeIn(parts[3]), TransformFromCopy(P.entries[i][1], parts[4]), FadeIn(parts[5]),
                      TransformFromCopy(Q.entries[1][j], parts[6]), run_time=rt)
            if slow:
                self.wait(0.8)
            self.play(FadeIn(parts[7:9]), run_time=rt)
            if slow:
                self.wait(0.6)
            self.play(FadeIn(parts[9:]), run_time=rt)
            R.entries[i][j].set_opacity(1)
            self.play(TransformFromCopy(parts[10], R.entries[i][j]), run_time=0.7 if slow else 0.45)
            if slow:
                self.wait(1.0)
            self.play(FadeOut(parts), FadeOut(rb), FadeOut(cb), FadeOut(tb), run_time=0.4)

        self.mark("entry (1,1)")
        entry(0, 0, slow=True)
        self.say("Multiply matching pairs, then ADD the products: one answer entry.", wait=0.5)
        self.mark("entry (2,1)")
        entry(1, 0, slow=False)
        self.say("Repeat for every entry: row 1 × column 2, row 2 × column 2 ...", wait=0.3)
        for (i, j) in [(0, 1), (1, 1)]:
            entry(i, j, slow=False)
        self.say("This works, but it builds the answer ONE ENTRY AT A TIME.", wait=1.5)
        self.say("What if we want a whole COLUMN of the answer at once?", wait=2.2, color=GOLD)
        self.clear_all()


# ===========================================================================
class Scene4BColumnMethod(Base):
    def construct(self):
        self.set_heading("Column Multiplication")
        self.mark("column method")
        A = Mat(A_DATA, font_size=38, cell_w=1.3, cell_h=0.62)
        A.move_to([-1.2, 1.25, 0])
        for j in range(3):
            for i in range(3):
                A.entries[i][j].set_color(ING_COLORS[j])
        rl = row_labels(A, PROP_NAMES, PROP_COLORS, size=22, buff=0.25)
        cl = col_labels(A, ING_NAMES, ING_COLORS, size=22, buff=0.18)
        Alab = T("A", 34, INK, weight=BOLD).next_to(A, DOWN, buff=0.15)
        self.play(FadeIn(A), FadeIn(rl), FadeIn(cl), run_time=0.8)
        self.say("Each COLUMN of A is a complete ingredient profile: cost, calories, protein.", wait=1.5)

        # recipe card -> vector
        self.mark("recipe card")
        rc = card("Rice-Veg Bowl", ["Rice: 1 unit", "Paneer: 0 units", "Veg: 1 unit"], ING_COLORS, width=3.0, size=24)
        rc.move_to([4.7, 1.25, 0])
        self.play(FadeIn(rc, shift=LEFT * 0.4), run_time=0.8)
        self.say("A recipe: 1 unit of rice, 0 paneer, 1 unit of vegetables.", wait=1.5)
        v = colvec([1, 0, 1], ING_COLORS, font_size=38, cell_h=0.62, cell_w=0.75)
        v.next_to(A, RIGHT, buff=0.35)
        vlab = T("v", 34, INK, weight=BOLD).next_to(v, DOWN, buff=0.15)
        q = T("=  ?", 40, MUTED).next_to(v, RIGHT, buff=0.35)
        self.play(*[ReplacementTransform(rc.lines[i], v.entries[i][0]) for i in range(3)],
                  FadeOut(rc.box), FadeOut(rc.title), FadeIn(v.brackets), run_time=1.2)
        self.play(FadeIn(vlab), FadeIn(Alab), FadeIn(q), run_time=0.5)
        self.say("Recipe vector v has 3 entries because A has 3 ingredients (3 columns).", wait=2.0)

        # column labels C1 C2 C3
        cnames = VGroup(*[MT(f"C<sub>{j+1}</sub>", 26, ING_COLORS[j]).next_to(A.cells[2][j], DOWN, buff=0.12)
                          for j in range(3)])
        self.play(FadeOut(Alab), FadeIn(cnames), run_time=0.5)

        # bottom equation  Av = 1*C1 + 0*C2 + 1*C3
        self.mark("Av = 1C1 + 0C2 + 1C3")
        V = [colvec([A_DATA[i][j] for i in range(3)], [ING_COLORS[j]] * 3, cell_w=1.05) for j in range(3)]
        coefs = [T(str(c), 38, ING_COLORS[j], weight=BOLD) for j, c in enumerate([1, 0, 1])]
        dots = [T("·", 38, MUTED) for _ in range(3)]
        pl = [T("+", 38, MUTED) for _ in range(2)]
        lhs = T("Av =", 38, INK, weight=BOLD)
        eqn = VGroup(lhs, coefs[0], dots[0], V[0], pl[0], coefs[1], dots[1], V[1], pl[1], coefs[2], dots[2], V[2])
        eqn.arrange(RIGHT, buff=0.2).move_to([-2.1, -1.6, 0])
        self.play(FadeIn(lhs), run_time=0.4)
        caps = ["Rice column (C1), used 1 time.", "Paneer column (C2), used 0 times.", "Veg column (C3), used 1 time."]
        for j in range(3):
            cb = A.col_box(j, ING_COLORS[j], fill=0.12)
            vb = v.cell_box(j, 0, ING_COLORS[j])
            self.play(Create(cb), Create(vb), run_time=0.5)
            if j:
                self.play(FadeIn(pl[j - 1]), run_time=0.2)
            self.play(TransformFromCopy(v.entries[j][0], coefs[j]), FadeIn(dots[j]), run_time=0.5)
            self.play(TransformFromCopy(A.col(j), V[j].entries), FadeIn(V[j].brackets), run_time=0.9)
            self.say(caps[j], wait=0.6)
            if j == 1:
                zero = colvec([0, 0, 0], [MUTED] * 3, cell_w=1.05).move_to(V[1])
                self.play(Transform(V[1].entries, zero.entries), V[1].brackets.animate.set_color(MUTED),
                          coefs[1].animate.set_opacity(0.35), dots[1].animate.set_opacity(0.35), run_time=0.8)
                self.say("0 × paneer column = nothing. Paneer adds nothing to this dish!", wait=1.2)
            self.play(FadeOut(cb), FadeOut(vb), run_time=0.3)

        # combine
        self.mark("add complete columns")
        res = colvec([50, 280, 7], PROP_COLORS, cell_w=1.05)
        eq2 = T("=", 38, MUTED)
        VGroup(eq2, res).arrange(RIGHT, buff=0.25).next_to(eqn, RIGHT, buff=0.25)
        self.play(FadeIn(eq2), FadeIn(res.brackets), run_time=0.4)
        self.say("Now add the chosen complete columns, row by row.", wait=0.4)
        sums = ["20 + 0 + 30 = 50", "200 + 0 + 80 = 280", "4 + 0 + 3 = 7"]
        for i in range(3):
            strip = SurroundingRectangle(VGroup(V[0].cells[i], V[2].cells[i], res.cells[i]), color=PROP_COLORS[i],
                                         buff=0.02, corner_radius=0.1, stroke_width=3)
            st = T(sums[i], 30, PROP_COLORS[i], weight=BOLD).next_to(eqn, UP, buff=0.12).shift(RIGHT * 1.5)
            self.play(Create(strip), FadeIn(st), run_time=0.45)
            self.play(TransformFromCopy(VGroup(V[0].entries[i], V[1].entries[i], V[2].entries[i]), res.entries[i]),
                      run_time=0.6)
            self.wait(0.5)
            self.play(FadeOut(strip), FadeOut(st), run_time=0.3)
        self.play(q.animate.become(T("=  Av", 36, GOLD).next_to(v, RIGHT, buff=0.35)), run_time=0.3)
        meaning = VGroup(T("Cost  ₹50", 25, COST, weight=BOLD), T("280 kcal", 25, CAL, weight=BOLD),
                         T("7 g protein", 25, PROT, weight=BOLD)).arrange(DOWN, aligned_edge=LEFT, buff=0.22)
        meaning.next_to(res, RIGHT, buff=0.3)
        self.play(FadeIn(meaning, shift=LEFT * 0.2), run_time=0.6)
        self.say("The Rice-Veg Bowl costs ₹50, has 280 calories and 7 g of protein.", wait=2.5)
        self.say("We didn't juggle separate numbers: we combined COMPLETE COLUMNS using the recipe.",
                 wait=3.0, color=GOLD)
        self.clear_all()


# ===========================================================================
class Scene4CRecipeBook(Base):
    def construct(self):
        self.set_heading("A matrix on the right is a RECIPE BOOK")
        self.mark("recipe book")
        A, B, AB, eq, rl, cla, clb, clab, names = top_layout()
        for r in AB.entries:
            for e in r:
                e.set_opacity(0)
        self.play(FadeIn(A), FadeIn(rl), FadeIn(cla), FadeIn(names[0]), run_time=0.7)

        recipes = [[1, 0, 1], [1, 1, 1], [0, 2, 1]]
        cards = VGroup()
        for k in range(3):
            lines = [f"{n}: {recipes[k][i]}" for i, n in enumerate(["Rice", "Paneer", "Veg"])]
            c = card(f"D{k+1}: {DISH_NAMES[k]}", lines, ING_COLORS, width=3.6, title_color=ACCENT, size=22)
            cards.add(c)
        cards.arrange(RIGHT, buff=0.45).move_to([0, -1.6, 0])
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.3) for c in cards], lag_ratio=0.3), run_time=1.4)
        self.say("The canteen has a whole menu: three different recipes.", wait=1.5)

        # cards -> vectors -> B
        vecs = [colvec(recipes[k], ING_COLORS, font_size=36, cell_h=0.6, cell_w=0.72).move_to(cards[k]) for k in range(3)]
        self.play(*[ReplacementTransform(cards[k].lines[i], vecs[k].entries[i][0]) for k in range(3) for i in range(3)],
                  *[FadeOut(cards[k].box) for k in range(3)], *[FadeIn(vecs[k].brackets) for k in range(3)],
                  *[FadeOut(cards[k].title) for k in range(3)],
                  run_time=1.2)
        self.say("Each recipe becomes a column vector.", wait=1.0)
        self.play(*[vecs[k].entries[i][0].animate.move_to(B.entries[i][k]) for k in range(3) for i in range(3)],
                  *[FadeOut(vecs[k].brackets) for k in range(3)],
                  FadeIn(B.brackets), FadeIn(clb), FadeIn(names[1]), run_time=1.4)
        self.remove(*[vecs[k].entries[i][0] for k in range(3) for i in range(3)])
        self.add(B.entries)
        self.say("Place them side by side: a vector on the right is ONE recipe; a matrix is a RECIPE BOOK.",
                 wait=2.5)
        rb = [B.row_box(i, ING_COLORS[i], sw=2) for i in range(3)]
        self.play(*[Create(r) for r in rb], run_time=0.5)
        self.say("B's rows are rice, paneer, veg: exactly the columns of A. They match!", wait=1.5)
        self.play(*[FadeOut(r) for r in rb], run_time=0.3)

        # AB = [A b1 | A b2 | A b3]
        self.mark("AB = [A r1 | A r2 | A r3]")
        self.play(FadeIn(eq), FadeIn(AB.brackets), FadeIn(clab), FadeIn(names[2]), run_time=0.6)
        form = MT(f'AB = [ A×<span foreground="{ACCENT}">Recipe 1</span>  |  A×<span foreground="{ACCENT}">Recipe 2</span>'
                  f'  |  A×<span foreground="{ACCENT}">Recipe 3</span> ]', 32, INK)
        form.move_to([0, -0.85, 0])
        self.play(FadeIn(form, shift=UP * 0.2), run_time=0.6)
        self.say("Each column of the answer = A × one recipe (the column method!).", wait=1.5)

        def dish(k, wait):
            r = recipes[k]
            bb = B.col_box(k, ACCENT, fill=0.12)
            tb = AB.col_box(k, ACCENT)
            parts = []
            for j in range(3):
                c = T(str(r[j]), 32, ING_COLORS[j], weight=BOLD)
                vv = colvec([A_DATA[i][j] for i in range(3)], [ING_COLORS[j]] * 3, font_size=28, cell_h=0.46, cell_w=0.85)
                if r[j] == 0:
                    c.set_opacity(0.4)
                    vv.entries.set_opacity(0.4)
                    vv.brackets.set_stroke(opacity=0.4)
                parts += [c, T("·", 32, MUTED), vv]
                if j < 2:
                    parts.append(T("+", 32, MUTED))
            out = colvec([AB_DATA[i][k] for i in range(3)], PROP_COLORS, font_size=28, cell_h=0.46, cell_w=0.85)
            eqn = VGroup(T(f"A×Recipe {k+1} =", 28, ACCENT, weight=BOLD), *parts, T("=", 32, MUTED), out)
            eqn.arrange(RIGHT, buff=0.16).move_to([0, -1.95, 0])
            self.play(Create(bb), Create(tb), run_time=0.4)
            self.play(FadeIn(eqn[:-1], lag_ratio=0.05), FadeIn(out.brackets), run_time=0.9)
            self.wait(wait)
            self.play(FadeIn(out.entries), run_time=0.5)
            self.wait(wait * 0.6)
            for i in range(3):
                AB.entries[i][k].set_opacity(1)
            self.play(TransformFromCopy(out.entries, AB.col(k)), run_time=0.8)
            self.play(FadeOut(eqn), FadeOut(bb), FadeOut(tb), run_time=0.4)

        self.mark("dish 1")
        dish(0, 0.5)
        self.say("Dish 2: one unit of everything.", wait=0.2)
        self.mark("dish 2")
        dish(1, 1.2)
        self.say("Dish 3: no rice, 2 units of paneer, 1 of veg.", wait=0.2)
        self.mark("dish 3")
        dish(2, 1.2)
        self.play(FadeOut(form), run_time=0.4)

        # meaning of one column
        self.mark("one column = one dish")
        hb = AB.col_box(1, ACCENT, fill=0.15, sw=5)
        bb = B.col_box(1, ACCENT, sw=3)
        lab = VGroup(T("Column 2 of AB = Dish 2 (Mixed Bowl):", 28, ACCENT, weight=BOLD),
                     MT(f'<span foreground="{COST}">₹110</span>   ·   <span foreground="{CAL}">530 kcal</span>   ·   '
                        f'<span foreground="{PROT}">25 g protein</span>', 30, INK)).arrange(DOWN, buff=0.2)
        lab.move_to([0.3, -1.6, 0])
        self.play(Create(hb), Create(bb), FadeIn(lab, shift=UP * 0.2), run_time=0.8)
        self.say("One column of AB = one complete finished dish: its cost, calories and protein.", wait=3.0,
                 color=GOLD)
        self.say("One recipe vector makes one dish; one recipe matrix makes the whole menu!", wait=2.5)
        self.clear_all()


# ===========================================================================
class Scene4DRowMethod(Base):
    def construct(self):
        self.set_heading("Row Multiplication")
        self.mark("row method")
        A, B, AB, eq, rl, cla, clb, clab, names = top_layout()
        for r in AB.entries:
            for e in r:
                e.set_opacity(0)
        for i in range(3):
            for e in A.entries[i]:
                e.set_color(PROP_COLORS[i])
        self.play(FadeIn(VGroup(A, B, eq, rl, cla, clb, clab, names)), FadeIn(AB.brackets), run_time=0.8)
        self.say("Same canteen, new viewpoint: look at the ROWS of A.", wait=0.8)
        rbs = [A.row_box(i, PROP_COLORS[i], sw=2) for i in range(3)]
        self.play(LaggedStart(*[Create(r) for r in rbs], lag_ratio=0.3), run_time=0.8)
        self.say("Row 1 = cost of every ingredient. Row 2 = calories. Row 3 = protein.", wait=1.5)
        self.play(*[FadeOut(r) for r in rbs[1:]], run_time=0.3)

        # cost row in detail
        self.mark("cost row x B")
        r0 = rowvec(A_DATA[0], COST, font_size=30, cell_w=0.8)
        lhs = VGroup(r0, T("B  =", 32, INK, weight=BOLD)).arrange(RIGHT, buff=0.2)
        terms = []
        for k in range(3):
            c = T(str(A_DATA[0][k]), 32, COST, weight=BOLD)
            rv = rowvec(B_DATA[k], ING_COLORS[k], font_size=30, cell_w=0.5)
            terms.append(VGroup(c, T("·", 32, MUTED), rv).arrange(RIGHT, buff=0.12))
        line1 = VGroup(lhs, terms[0], T("+", 32, MUTED), terms[1], T("+", 32, MUTED), terms[2]).arrange(RIGHT, buff=0.22)
        line1.move_to([0, -0.95, 0])
        if line1.width > 13.4:
            line1.scale_to_fit_width(13.4)
        self.play(TransformFromCopy(A.row(0), r0.entries[0]), FadeIn(r0.brackets), FadeIn(lhs[1]), run_time=0.9)
        self.say("Place the cost row on the LEFT of B. Its entries say how much of each ROW of B to use.", wait=1.5)
        for k in range(3):
            bb = B.row_box(k, ING_COLORS[k], fill=0.15)
            ab = A.cell_box(0, k, ING_COLORS[k])
            self.play(Create(bb), Create(ab), run_time=0.35)
            if k:
                self.play(FadeIn(line1[2 * k]), run_time=0.15)
            self.play(TransformFromCopy(A.entries[0][k], terms[k][0]), FadeIn(terms[k][1]),
                      TransformFromCopy(B.row(k), terms[k][2].entries[0]), FadeIn(terms[k][2].brackets), run_time=0.7)
            self.play(FadeOut(bb), FadeOut(ab), run_time=0.25)
        self.say("20 × (rice row) + 60 × (paneer row) + 30 × (veg row)", wait=1.2)

        scaled = [[A_DATA[0][k] * x for x in B_DATA[k]] for k in range(3)]
        s_mats = [rowvec(scaled[k], ING_COLORS[k], font_size=28, cell_w=0.78) for k in range(3)]
        res = rowvec(AB_DATA[0], COST, font_size=30, cell_w=0.9)
        line2 = VGroup(T("=", 32, MUTED), s_mats[0], T("+", 32, MUTED), s_mats[1], T("+", 32, MUTED), s_mats[2],
                       T("=", 32, MUTED), res).arrange(RIGHT, buff=0.2)
        line2.move_to([0, -1.95, 0])
        if line2.width > 13.4:
            line2.scale_to_fit_width(13.4)
        self.play(*[TransformFromCopy(terms[k], s_mats[k]) for k in range(3)], FadeIn(line2[0]), FadeIn(line2[2]),
                  FadeIn(line2[4]), run_time=1.0)
        self.wait(1.2)
        self.play(FadeIn(line2[6]), FadeIn(res.brackets), run_time=0.3)
        for j in range(3):
            strip = SurroundingRectangle(VGroup(s_mats[0].cells[0][j], s_mats[2].cells[0][j]), color=ACCENT, buff=0.02,
                                         stroke_width=2, corner_radius=0.08)
            self.play(Create(strip), run_time=0.25)
            self.play(TransformFromCopy(VGroup(*[s_mats[k].entries[0][j] for k in range(3)]), res.entries[0][j]),
                      run_time=0.45)
            self.play(FadeOut(strip), run_time=0.2)
        self.say("[20 60 30] B = [50 110 150]: the COST of all three dishes at once!", wait=1.5)
        for e in AB.entries[0]:
            e.set_opacity(1).set_color(COST)
        self.play(TransformFromCopy(res.entries, AB.row(0)), FadeOut(rbs[0]), run_time=0.9)
        self.play(FadeOut(line1), FadeOut(line2), run_time=0.4)

        # calories and protein rows
        for i in (1, 2):
            self.mark(f"row {i+1} x B")
            rb = A.row_box(i, PROP_COLORS[i], fill=0.12)
            rv = rowvec(A_DATA[i], PROP_COLORS[i], font_size=30, cell_w=0.9)
            out = rowvec(AB_DATA[i], PROP_COLORS[i], font_size=30, cell_w=0.9)
            a = A_DATA[i]
            mid = MT(f'=  <span foreground="{PROP_COLORS[i]}">{a[0]}</span>·(<span foreground="{RICE}">rice</span>)'
                     f' + <span foreground="{PROP_COLORS[i]}">{a[1]}</span>·(<span foreground="{PANEER}">paneer</span>)'
                     f' + <span foreground="{PROP_COLORS[i]}">{a[2]}</span>·(<span foreground="{VEG}">veg</span>)  =', 26, INK)
            ln = VGroup(rv, T("B", 32, INK, weight=BOLD), mid, out).arrange(RIGHT, buff=0.22).move_to([0, -1.35, 0])
            if ln.width > 13.4:
                ln.scale_to_fit_width(13.4)
            self.play(Create(rb), TransformFromCopy(A.row(i), rv.entries[0]), FadeIn(rv.brackets), FadeIn(ln[1]),
                      run_time=0.7)
            self.play(FadeIn(mid), run_time=0.6)
            self.wait(1.0)
            self.play(FadeIn(out), run_time=0.5)
            self.wait(0.6)
            for e in AB.entries[i]:
                e.set_opacity(1).set_color(PROP_COLORS[i])
            self.play(TransformFromCopy(out.entries, AB.row(i)), run_time=0.8)
            self.play(FadeOut(ln), FadeOut(rb), run_time=0.35)
            if i == 1:
                self.say("Same idea for calories ... and for protein: each uses the rows of B.", wait=0.2)
        self.say("Row by row we get EXACTLY the same AB as the column method!", wait=2.0, color=GOLD)

        # two views of the same product
        self.mark("two views")
        cb = AB.col_box(2, ACCENT, sw=5)
        rbx = AB.row_box(1, CAL, sw=5)
        t1 = MT(f'<span foreground="{ACCENT}"><b>COLUMNS of AB</b></span>:  one complete finished dish per column', 30, INK)
        t2 = MT(f'<span foreground="{CAL}"><b>ROWS of AB</b></span>:  one property across every dish', 30, INK)
        views = VGroup(t1, t2).arrange(DOWN, aligned_edge=LEFT, buff=0.35).move_to([0, -1.45, 0])
        self.unsay()
        self.play(Create(cb), FadeIn(t1, shift=UP * 0.2), run_time=0.7)
        self.wait(1.8)
        self.play(Create(rbx), FadeIn(t2, shift=UP * 0.2), run_time=0.7)
        self.wait(1.8)
        self.say("Not unrelated tricks: two ways of organising the SAME product.", wait=2.5, color=GOLD)
        self.clear_all()


# ===========================================================================
def mini_grid(mode, color):
    sq = VGroup(*[Square(0.42, stroke_color=MUTED, stroke_width=2, fill_color=PANEL, fill_opacity=1)
                  for _ in range(9)]).arrange_in_grid(3, 3, buff=0.06)
    idx = {"cell": [3], "col": [1, 4, 7], "row": [3, 4, 5]}[mode]
    for k in idx:
        sq[k].set_fill(color, 0.85).set_stroke(color)
    return sq


class Scene4EWhyUseful(Base):
    def construct(self):
        self.set_heading("Why have three viewpoints?")
        self.mark("why useful")
        specs = [
            ("Entry by entry", "cell", GOLD, "Need ONE\nnumber?",
             ["row · column = one cell", "great for a single entry", "whole rows/columns = many\nrepeated calculations;\ncan hide the structure"]),
            ("Column way", "col", ACCENT, "Need ONE\ncomplete dish?",
             ["combine complete\ncolumns of A", "skip dishes you don't need", "repeated or identical\ncolumns become visible"]),
            ("Row way", "row", CAL, "Need ONE property\nfor every dish?",
             ["combine complete\nrows of B (row vector on left)", "skip properties you\ndon't need", "see one property across\nthe whole menu"]),
        ]
        cards = VGroup()
        for title, mode, colr, qn, bullets in specs:
            box = RoundedRectangle(width=4.35, height=5.2, corner_radius=0.2, fill_color=PANEL, fill_opacity=1,
                                   stroke_color=colr, stroke_width=3)
            tt = T(title, 34, colr, weight=BOLD)
            g = mini_grid(mode, colr)
            qq = T(qn, 26, INK, weight=BOLD, line_spacing=0.9)
            if qq.width > 3.9:
                qq.scale_to_fit_width(3.9)
            bl = VGroup(*[VGroup(T("•", 22, "#B8C7DB"), T(b, 22, "#B8C7DB")).arrange(RIGHT, buff=0.15, aligned_edge=UP)
                         for b in bullets]).arrange(DOWN, aligned_edge=LEFT, buff=0.18)
            if bl.width > 3.95:
                bl.scale_to_fit_width(3.95)
            content = VGroup(tt, g, qq, bl).arrange(DOWN, buff=0.22)
            if content.height > box.height - 0.35:
                content.scale_to_fit_height(box.height - 0.35)
            content.move_to(box)
            cards.add(VGroup(box, content))
        cards.arrange(RIGHT, buff=0.25).move_to([0, 0.15, 0])
        caps = ["Want just one entry? Row × column is the most direct.",
                "Want one whole dish? Use the column way: A × that one recipe.",
                "Want one property for every dish? Use the row way: that row of A × B."]
        for k in range(3):
            self.play(FadeIn(cards[k], shift=UP * 0.3), run_time=0.7)
            self.say(caps[k], wait=2.4)
        self.say("Not 'always faster'. Each viewpoint answers a DIFFERENT question.", wait=2.2)
        final = T("Same multiplication. Different viewpoints. Better understanding of structure.", 30, GOLD,
                  weight=BOLD)
        self.unsay()
        self.play(cards.animate.shift(UP * 0.1), run_time=0.4)
        final.to_edge(DOWN, buff=0.55)
        if final.width > 13:
            final.scale_to_fit_width(13)
        self.play(FadeIn(final, shift=UP * 0.2), run_time=1.0)
        self.wait(2.5)
        self.clear_all()
