"""Scene 1 - Hook / real-life context (opening frame + canteen story)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scenes.common import *


def title_card():
    bars = VGroup(*[RoundedRectangle(width=0.32, height=1.0, corner_radius=0.08, fill_color=c,
                                     fill_opacity=1, stroke_width=0) for c in ING_COLORS])
    bars.arrange(RIGHT, buff=0.14)
    lb = VMobject(stroke_color=INK, stroke_width=5).set_points_as_corners(
        [[0.25, 0.65, 0], [0, 0.65, 0], [0, -0.65, 0], [0.25, -0.65, 0]])
    rb = lb.copy().flip(UP)
    lb.next_to(bars, LEFT, buff=0.12)
    rb.next_to(bars, RIGHT, buff=0.12)
    logo = VGroup(lb, bars, rb)
    title = T("MATRICES & MATRIX OPERATIONS", 58, INK, weight=BOLD)
    subt = T("What Does a Matrix Really Represent?", 38, GOLD)
    concept = T("Concept: Matrices & Matrix Operations   ·   Mathematics-3 (M3)", 26, MUTED)
    info = T(f"Name: {STUDENT_NAME}      ID: {STUDENT_ID}      Batch: {BATCH}", 28, INK)
    inst = T("Newton School of Technology", 26, ACCENT, weight=BOLD)
    g = VGroup(logo, title, subt, concept, info, inst).arrange(DOWN, buff=0.34)
    sep = Line(LEFT * 4.5, RIGHT * 4.5, stroke_color=PANEL2, stroke_width=2).next_to(concept, DOWN, buff=0.17)
    return VGroup(g, sep)


class Scene1Hook(Base):
    def construct(self):
        # --- Opening frame (title, concept, student name & ID) -------------
        card_ = title_card()
        self.add(card_)
        self.mark("opening frame")
        self.wait(5)
        self.play(FadeOut(card_, shift=UP * 0.3), run_time=0.8)

        # --- The canteen ---------------------------------------------------
        self.mark("canteen")
        sign = VGroup(RoundedRectangle(width=4.6, height=0.95, corner_radius=0.15, fill_color="#7A3E1D",
                                       fill_opacity=1, stroke_color=GOLD, stroke_width=3),
                      T("CAMPUS CANTEEN", 34, GOLD, weight=BOLD)).to_edge(UP, buff=0.35)
        lights = VGroup(*[Dot(radius=0.06, color=GOLD).move_to(sign[0].get_top() + RIGHT * x + DOWN * 0.0)
                          for x in np.linspace(-2.1, 2.1, 9)])
        menu = VGroup(RoundedRectangle(width=3.6, height=2.5, corner_radius=0.12, fill_color="#20352A",
                                       fill_opacity=1, stroke_color="#8B5A3C", stroke_width=8))
        mt = VGroup(T("TODAY'S MENU", 24, WHITE, weight=BOLD),
                    *[T(d, 22, "#D8F3DC") for d in DISH_NAMES],
                    T("Tea  ·  Coffee", 22, "#D8F3DC")).arrange(DOWN, buff=0.15)
        mt.move_to(menu)
        menu = VGroup(menu, mt).move_to([4.6, 1.3, 0])
        worker = chef(0.9).move_to([-4.6, 0.1, 0])
        counter = VGroup(Rectangle(width=14.4, height=1.9, fill_color="#5A3820", fill_opacity=1, stroke_width=0),
                         Rectangle(width=14.4, height=0.22, fill_color="#8B5A3C", fill_opacity=1, stroke_width=0))
        counter[0].move_to([0, -3.1, 0])
        counter[1].next_to(counter[0], UP, buff=0)
        items = VGroup(bowl("rice"), bowl("paneer"), bowl("veg"), cup("#C68B59"), cup("#4A2C1A"))
        for k, x in enumerate([-3.2, -1.6, 0.0, 1.7, 3.2]):
            items[k].move_to([x, -1.65 + (0.08 if k >= 3 else 0), 0])
        names = VGroup(*[T(n, 22, c, weight=BOLD) for n, c in
                         zip(["Rice", "Paneer", "Vegetables", "Tea", "Coffee"],
                             [RICE, PANEER, VEG, "#E9C89B", "#C9A27E"])])
        for k in range(5):
            names[k].move_to([items[k].get_x(), -2.55, 0])
        self.play(FadeIn(counter, shift=UP * 0.3), FadeIn(sign, shift=DOWN * 0.3), run_time=1.0)
        self.play(LaggedStart(*[FadeIn(i, shift=DOWN * 0.3) for i in items], lag_ratio=0.15),
                  LaggedStart(*[FadeIn(n) for n in names], lag_ratio=0.15),
                  FadeIn(lights), run_time=1.6)
        self.play(FadeIn(worker, shift=RIGHT * 0.4), FadeIn(menu, shift=LEFT * 0.4), run_time=1.0)
        self.say("A busy canteen: rice, paneer, vegetables, tea and coffee.", wait=2.0)

        # --- scattered information -----------------------------------------
        self.mark("scattered notes")
        notes_txt = [
            ("Rice costs ₹20", 0, 0), ("Paneer costs ₹60", 0, 1), ("Veg costs ₹30", 0, 2),
            ("Rice: 200 kcal", 1, 0), ("Paneer: 250 kcal", 1, 1), ("Veg: 80 kcal", 1, 2),
            ("Rice protein: 4 g", 2, 0), ("Paneer protein: 18 g", 2, 1), ("Veg protein: 3 g", 2, 2),
        ]
        positions = [[-4.4, 2.3], [1.5, 0.8], [-1.0, -0.4], [3.9, -0.2], [-3.9, 0.9], [0.4, 2.2],
                     [-1.4, 1.5], [4.3, 2.4], [2.3, -1.1]]
        rng = np.random.default_rng(7)
        notes = VGroup()
        for (txt, i, j), (x, y) in zip(notes_txt, positions):
            notes.add(sticky(txt, angle=rng.uniform(-0.2, 0.2)).move_to([x, y, 0]))
        thought = VGroup(Circle(0.1, color=INK, fill_opacity=1).move_to([-3.95, 1.2, 0]),
                         Circle(0.16, color=INK, fill_opacity=1).move_to([-3.6, 1.55, 0]))
        self.play(LaggedStart(*[FadeIn(n, scale=0.6) for n in notes], lag_ratio=0.18),
                  FadeIn(thought), run_time=3.0)
        self.say("The worker must track cost, calories and protein... it's a mess!", wait=2.5)

        # --- organise into a table -----------------------------------------
        self.mark("notes become a table")
        A = Mat(A_DATA, font_size=44, cell_w=1.55, cell_h=0.8).move_to([0.9, -0.15, 0])
        lines = table_lines(A)
        cl = col_labels(A, ["Rice", "Paneer", "Veg"], ING_COLORS, size=28)
        rl = row_labels(A, PROP_NAMES, PROP_COLORS, size=28)
        canteen = VGroup(counter, sign, lights, items, names, worker, menu, thought)
        self.play(canteen.animate.set_opacity(0.06), run_time=0.8)
        self.play(Create(lines), FadeIn(cl), FadeIn(rl), run_time=1.2)
        self.play(*[ReplacementTransform(notes[k], A.entries[i][j])
                    for k, (_, i, j) in enumerate(notes_txt)], run_time=2.2)
        self.say("Let's put it in a neat table: columns = ingredients, rows = properties.", wait=2.5)

        self.say("How can we organise this and calculate without repeating the same work?", wait=2.5)

        # --- table becomes a matrix ----------------------------------------
        self.mark("table becomes matrix")
        Alab = T("A =", 48, INK, weight=BOLD).next_to(A.brackets[0], LEFT, buff=0.3)
        self.play(FadeOut(lines), FadeIn(A.brackets, scale=1.15), run_time=1.2)
        self.play(rl.animate.shift(LEFT * 1.45), FadeIn(Alab), run_time=0.8)
        self.say("Remove the lines, keep the numbers in place: that is a MATRIX!", wait=2.5)
        self.say("So... what does a matrix really represent?", wait=2.0, color=GOLD)
        self.play(FadeOut(canteen), run_time=0.6)
        self.wait(0.5)
