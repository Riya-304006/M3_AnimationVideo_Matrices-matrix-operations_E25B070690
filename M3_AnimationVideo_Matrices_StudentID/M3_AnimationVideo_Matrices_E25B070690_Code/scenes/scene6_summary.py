"""Scene 6 - Summary (3 takeaways), final canteen-to-menu visual, and credits (closing frame)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scenes.common import *


def C(s, size, color):
    """continuation line of a bullet (indented after arranging)."""
    t = T(s, size, color)
    t.is_cont = True
    return t


class Scene6Summary(Base):
    def construct(self):
        self.set_heading("Three big ideas")
        self.mark("takeaways")
        items = [
            (ACCENT, "A matrix organises information into rows and columns.\n"
                     "Its dimensions (rows × columns) and the position (row i, column j) of each entry give it meaning."),
            (GOLD, "Addition combines CORRESPONDING entries (same size needed).\n"
                   "Scalar multiplication scales EVERY entry by the same number."),
            (CAL, "Multiplication: entry by entry, by combining complete columns,\n"
                  "or by combining complete rows. The best view depends on the question."),
        ]
        rows = VGroup()
        for k, (c, txt) in enumerate(items):
            num = VGroup(Circle(0.36, color=c, fill_color=c, fill_opacity=1), T(str(k + 1), 32, BG, weight=BOLD))
            body = T(txt, 33, INK, line_spacing=1.1)
            rows.add(VGroup(num, body).arrange(RIGHT, buff=0.4))
        rows.arrange(DOWN, aligned_edge=LEFT, buff=0.7).move_to([0, -0.1, 0])
        if rows.width > 13.2:
            rows.scale_to_fit_width(13.2)
        for k, r in enumerate(rows):
            self.play(FadeIn(r[0], scale=0.5), FadeIn(r[1], shift=RIGHT * 0.3), run_time=0.8)
            self.mark(f"takeaway {k+1}")
            self.wait(4.2)
        self.clear_all()

        # canteen table -> matrix -> menu
        self.mark("table -> matrix -> menu")
        A = Mat(A_DATA, font_size=34, cell_w=1.05, cell_h=0.6).move_to([-4.3, 0.5, 0])
        lines = table_lines(A)
        cl = col_labels(A, ING_NAMES, ING_COLORS, size=20)
        rl = row_labels(A, ["Cost", "Cal", "Prot"], PROP_COLORS, size=20, buff=0.2)
        self.play(FadeIn(A.entries), Create(lines), FadeIn(cl), FadeIn(rl), run_time=0.8)
        self.play(FadeOut(lines), FadeIn(A.brackets), run_time=0.7)
        B = Mat(B_DATA, font_size=34, cell_w=0.7, cell_h=0.6, row_colors=ING_COLORS).next_to(A, RIGHT, buff=0.35)
        bl = T("recipe book", 20, ACCENT).next_to(B, DOWN, buff=0.2)
        self.play(FadeIn(B), FadeIn(bl), run_time=0.6)
        arrow = Arrow(B.get_right() + RIGHT * 0.1, B.get_right() + RIGHT * 1.1, color=GOLD, stroke_width=6)
        board = RoundedRectangle(width=6.0, height=3.6, corner_radius=0.15, fill_color="#20352A", fill_opacity=1,
                                 stroke_color="#8B5A3C", stroke_width=10).move_to([3.7, 0.35, 0])
        bt = T("FINISHED MENU", 26, WHITE, weight=BOLD).next_to(board.get_top(), DOWN, buff=0.22)
        M = Mat(AB_DATA, font_size=32, cell_w=1.3, cell_h=0.58, row_colors=PROP_COLORS,
                bracket_color="#20352A").move_to(board.get_center() + DOWN * 0.3 + RIGHT * 0.6)
        mlines = table_lines(M, color="#7FA38A")
        mcl = col_labels(M, ["Rice-Veg", "Mixed", "Paneer-Veg"], ["#D8F3DC"] * 3, size=18, buff=0.15)
        mrl = VGroup(*[T(n, 18, PROP_COLORS[i], weight=BOLD).next_to(M.cells[i][0], LEFT, buff=0.15)
                       for i, n in enumerate(["₹", "kcal", "protein g"])])
        self.play(GrowArrow(arrow), FadeIn(board), FadeIn(bt), run_time=0.7)
        self.play(TransformFromCopy(VGroup(A.entries, B.entries), M.entries), Create(mlines), FadeIn(mcl),
                  FadeIn(mrl), run_time=1.5)
        self.say("A table becomes a matrix, and the matrix builds the whole menu.", wait=3.0, color=GOLD)
        self.clear_all()

        # credits / closing frame
        self.mark("credits")
        title = T("Summary & Credits", 40, GOLD, weight=BOLD)
        refs = VGroup(
            T("References", 26, ACCENT, weight=BOLD),
            T("•  Newton School of Technology, Mathematics-3 lecture material", 22, INK),
            T("•  M3 Linear Algebra Sheet 2: Multiplication (matrix-vector multiplication)", 22, INK),
            T("•  Official M3 Animation Video Project Instructions", 22, INK),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.14)
        music = VGroup(
            T("Music", 26, ACCENT, weight=BOLD),
            T("•  Original instrumental track generated in code for this project (tools/make_music.py)", 22, INK),
            C("No third-party audio or samples; royalty-free", 22, INK),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.14)
        ai = VGroup(
            T("AI Disclosure", 26, ACCENT, weight=BOLD),
            T("•  AI assistance (Claude Code) was used for animation development, coding", 22, INK),
            C("and visual production.", 22, INK),
            T("•  The student is responsible for reviewing the mathematical content", 22, INK),
            C("and final presentation.", 22, INK),
            T("•  Narration: personally recorded and added by the student.", 22, INK),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.14)
        for grp_ in (refs, music, ai):
            for m in grp_:
                if getattr(m, "is_cont", False):
                    m.shift(RIGHT * 0.4)
        made = T(f"Made by {STUDENT_NAME}   ·   ID: {STUDENT_ID}   ·   Batch: {BATCH}   ·   Animated with Manim CE",
                 20, MUTED)
        block = VGroup(title, refs, music, ai, made).arrange(DOWN, aligned_edge=LEFT, buff=0.32)
        block.scale_to_fit_height(7.2)
        if block.width > 13.4:
            block.scale_to_fit_width(13.4)
        block.move_to(ORIGIN)
        self.play(FadeIn(block, lag_ratio=0.05), run_time=1.5)
        self.wait(9)
