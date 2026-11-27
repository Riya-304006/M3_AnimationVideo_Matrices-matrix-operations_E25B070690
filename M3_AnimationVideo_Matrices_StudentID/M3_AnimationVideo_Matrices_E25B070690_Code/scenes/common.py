"""Shared style, colours and helper mobjects for every scene.

No LaTeX is needed: all text and matrices are built from Manim `Text`
objects, so the project renders with only Python + Manim + ffmpeg.
"""
from __future__ import annotations

import json
import os

import numpy as np
from manim import *

# ---------------------------------------------------------------------------
# STUDENT DETAILS  (edit these three lines, then re-render scene 1 and 6)
# ---------------------------------------------------------------------------
STUDENT_NAME = "Riya Singh"
STUDENT_ID = "E25B070690"
BATCH = "Neumann"

# ---------------------------------------------------------------------------
# Palette (kept identical in every scene)
# ---------------------------------------------------------------------------
BG = "#0E1A2B"        # dark navy background
PANEL = "#16263D"     # slightly lighter panel
PANEL2 = "#1E3150"
INK = "#EAF2FF"       # main text
MUTED = "#8FA3BF"     # secondary text
ACCENT = "#2EC4B6"    # teal: highlights, "dish" selection
GOLD = "#FFC857"      # titles / "matching" dimension
BAD = "#FF5A5F"       # errors / incompatibility
GOOD = "#7CE38B"

# Ingredients  = columns of A  (and rows of B)
RICE = "#FFE08A"
PANEER = "#F4845F"
VEG = "#6BCB77"
ING_COLORS = [RICE, PANEER, VEG]
ING_NAMES = ["Rice", "Paneer", "Veg"]

# Properties = rows of A (and rows of AB)
COST = "#4EA8DE"
CAL = "#EF476F"
PROT = "#B388EB"
PROP_COLORS = [COST, CAL, PROT]
PROP_NAMES = ["Cost (₹)", "Calories", "Protein (g)"]

DISH_NAMES = ["Rice-Veg Bowl", "Mixed Bowl", "Paneer-Veg Bowl"]

FONT = "Avenir Next"

# The canteen data (verified in tools/verify_math.py)
A_DATA = [[20, 60, 30], [200, 250, 80], [4, 18, 3]]
B_DATA = [[1, 1, 0], [0, 1, 2], [1, 1, 1]]
AB_DATA = [[50, 110, 150], [280, 530, 580], [7, 25, 39]]


def T(s, size=36, color=INK, weight=NORMAL, **kw) -> Text:
    return Text(str(s), font=FONT, font_size=size, color=color, weight=weight, **kw)


def MT(s, size=36, color=INK, weight=NORMAL, **kw) -> MarkupText:
    return MarkupText(s, font=FONT, font_size=size, color=color, weight=weight, **kw)


def sub(base, idx, size=40, color=INK):
    """a_ij style label, e.g. sub('a', '23')."""
    return MT(f"{base}<sub>{idx}</sub>", size, color)


# ---------------------------------------------------------------------------
# Matrix mobject built from Text
# ---------------------------------------------------------------------------
class Mat(VGroup):
    """A matrix with addressable entries, cells, rows, columns and brackets."""

    def __init__(self, data, font_size=40, cell_w=None, cell_h=0.66, color=INK,
                 bracket_color=INK, pad=0.38, colors=None, row_colors=None,
                 col_colors=None, bracket_width=4):
        super().__init__()
        self.data = [list(r) for r in data]
        nr, nc = len(data), len(data[0])
        self.nr, self.nc = nr, nc
        self.entries = VGroup()
        for i in range(nr):
            row = VGroup()
            for j in range(nc):
                c = color
                if row_colors:
                    c = row_colors[i]
                if col_colors:
                    c = col_colors[j]
                if colors:
                    c = colors[i][j]
                row.add(T(data[i][j], font_size, c))
            self.entries.add(row)
        w = cell_w or (max(e.width for r in self.entries for e in r) + pad)
        self.cell_w, self.cell_h = w, cell_h
        self.cells = VGroup()
        for i in range(nr):
            row = VGroup()
            for j in range(nc):
                cell = Rectangle(width=w, height=cell_h, stroke_width=0, fill_opacity=0)
                cell.move_to([j * w, -i * cell_h, 0])
                row.add(cell)
                self.entries[i][j].move_to(cell)
            self.cells.add(row)
        L = self.cells.get_left()[0] + 0.02
        R = self.cells.get_right()[0] - 0.02
        top = self.cells.get_top()[1] + 0.04
        bot = self.cells.get_bottom()[1] - 0.04
        tk = 0.16
        lb = VMobject(stroke_color=bracket_color, stroke_width=bracket_width)
        lb.set_points_as_corners([[L + tk, top, 0], [L, top, 0], [L, bot, 0], [L + tk, bot, 0]])
        rb = VMobject(stroke_color=bracket_color, stroke_width=bracket_width)
        rb.set_points_as_corners([[R - tk, top, 0], [R, top, 0], [R, bot, 0], [R - tk, bot, 0]])
        self.brackets = VGroup(lb, rb)
        self.add(self.cells, self.entries, self.brackets)
        self.move_to(ORIGIN)

    # selections ------------------------------------------------------------
    def row(self, i):
        return self.entries[i]

    def col(self, j):
        return VGroup(*[self.entries[i][j] for i in range(self.nr)])

    def cell(self, i, j):
        return self.cells[i][j]

    def col_cells(self, j):
        return VGroup(*[self.cells[i][j] for i in range(self.nr)])

    def row_box(self, i, color=ACCENT, sw=4, buff=-0.03, fill=0.0):
        return SurroundingRectangle(self.cells[i], color=color, buff=buff, corner_radius=0.14,
                                    stroke_width=sw, fill_color=color, fill_opacity=fill)

    def col_box(self, j, color=ACCENT, sw=4, buff=-0.03, fill=0.0):
        return SurroundingRectangle(self.col_cells(j), color=color, buff=buff, corner_radius=0.14,
                                    stroke_width=sw, fill_color=color, fill_opacity=fill)

    def cell_box(self, i, j, color=ACCENT, sw=4, buff=-0.04, fill=0.0):
        return SurroundingRectangle(self.cells[i][j], color=color, buff=buff, corner_radius=0.12,
                                    stroke_width=sw, fill_color=color, fill_opacity=fill)

    def body(self):
        return VGroup(self.cells, self.entries)


def col_labels(mat: Mat, names, colors=None, size=24, buff=0.22):
    g = VGroup()
    for j, n in enumerate(names):
        t = T(n, size, colors[j] if colors else MUTED, weight=BOLD)
        if t.width > mat.cell_w * 1.25:
            t.scale_to_fit_width(mat.cell_w * 1.25)
        t.next_to(mat.cells[0][j], UP, buff=buff)
        g.add(t)
    # align baselines
    y = max(t.get_center()[1] for t in g)
    for t in g:
        t.set_y(y)
    return g


def row_labels(mat: Mat, names, colors=None, size=24, buff=0.35):
    g = VGroup()
    for i, n in enumerate(names):
        t = T(n, size, colors[i] if colors else MUTED, weight=BOLD)
        t.next_to(mat.brackets[0], LEFT, buff=buff)
        t.set_y(mat.cells[i][0].get_center()[1])
        g.add(t)
    right = min(t.get_right()[0] for t in g)
    for t in g:
        t.align_to(np.array([right, 0, 0]), RIGHT)
    return g


def table_lines(mat: Mat, color=MUTED, sw=2):
    """Grid lines drawn around the cells of a matrix (turns it into a 'table')."""
    L, R = mat.cells.get_left()[0], mat.cells.get_right()[0]
    top, bot = mat.cells.get_top()[1], mat.cells.get_bottom()[1]
    lines = VGroup()
    for i in range(mat.nr + 1):
        y = top - i * mat.cell_h
        lines.add(Line([L, y, 0], [R, y, 0], stroke_color=color, stroke_width=sw))
    for j in range(mat.nc + 1):
        x = L + j * mat.cell_w
        lines.add(Line([x, top, 0], [x, bot, 0], stroke_color=color, stroke_width=sw))
    return lines


# ---------------------------------------------------------------------------
# Little illustrations (all vector shapes, no image files)
# ---------------------------------------------------------------------------
def bowl(kind="rice", scale=1.0):
    body = Sector(radius=0.62, angle=PI, start_angle=PI, fill_color="#EDE6D6",
                  fill_opacity=1, stroke_color="#C9BFA8", stroke_width=2)
    body.stretch(0.72, 1)
    stripe = Line(LEFT * 0.62, RIGHT * 0.62, stroke_color="#C9BFA8", stroke_width=5)
    food = VGroup()
    rng = np.random.default_rng({"rice": 1, "paneer": 2, "veg": 3}.get(kind, 4))
    if kind == "rice":
        dome = Sector(radius=0.55, angle=PI, start_angle=0, fill_color="#FBF8EF", fill_opacity=1,
                      stroke_width=0).stretch(0.55, 1)
        food.add(dome)
        for _ in range(14):
            food.add(Ellipse(width=0.09, height=0.05, fill_color="#FFFFFF", fill_opacity=1,
                             stroke_color="#E8E2D0", stroke_width=1)
                     .move_to([rng.uniform(-0.4, 0.4), rng.uniform(0.04, 0.24), 0]))
    elif kind == "paneer":
        dome = Sector(radius=0.55, angle=PI, start_angle=0, fill_color="#F7C59F", fill_opacity=1,
                      stroke_width=0).stretch(0.45, 1)
        food.add(dome)
        for x, y in [(-0.3, 0.1), (-0.05, 0.2), (0.22, 0.1), (0.05, 0.02), (-0.2, 0.0), (0.38, 0.0)]:
            food.add(Square(0.17, fill_color="#FFF3D6", fill_opacity=1, stroke_color="#E3A86B",
                            stroke_width=2).rotate(rng.uniform(-0.4, 0.4)).move_to([x, y + 0.05, 0]))
    else:
        dome = Sector(radius=0.55, angle=PI, start_angle=0, fill_color="#3E8E4E", fill_opacity=1,
                      stroke_width=0).stretch(0.45, 1)
        food.add(dome)
        cols = ["#7BD389", "#F28C28", "#E63946", "#9BE564", "#F6BD60"]
        for k in range(10):
            food.add(Circle(0.065, fill_color=cols[k % 5], fill_opacity=1, stroke_width=0)
                     .move_to([rng.uniform(-0.4, 0.4), rng.uniform(0.02, 0.2), 0]))
    food.shift(UP * 0.0)
    g = VGroup(food, body, stripe.shift(DOWN * 0.12))
    return g.scale(scale)


def cup(liquid="#C68B59", scale=1.0, steam=True):
    body = Polygon([-0.32, 0.3, 0], [0.32, 0.3, 0], [0.24, -0.3, 0], [-0.24, -0.3, 0],
                   fill_color="#F4F1EA", fill_opacity=1, stroke_color="#CFC8B8", stroke_width=2)
    top = Ellipse(width=0.64, height=0.14, fill_color=liquid, fill_opacity=1,
                  stroke_color="#CFC8B8", stroke_width=2).move_to([0, 0.3, 0])
    handle = Arc(radius=0.14, start_angle=-PI / 2, angle=PI, stroke_color="#F4F1EA",
                 stroke_width=7).move_to([0.36, 0.04, 0])
    saucer = Ellipse(width=0.9, height=0.14, fill_color="#E6E0D2", fill_opacity=1,
                     stroke_width=0).move_to([0, -0.32, 0])
    g = VGroup(saucer, handle, body, top)
    if steam:
        for k, x in enumerate([-0.12, 0.05, 0.2]):
            s = FunctionGraph(lambda t: 0.05 * np.sin(9 * t + k), x_range=[0, 0.5],
                              stroke_color=WHITE, stroke_width=3, stroke_opacity=0.45)
            s.rotate(PI / 2).move_to([x, 0.68, 0])
            g.add(s)
    return g.scale(scale)


def chef(scale=1.0):
    body = RoundedRectangle(width=1.3, height=1.5, corner_radius=0.45, fill_color="#FFFFFF",
                            fill_opacity=1, stroke_width=0).move_to([0, -1.05, 0])
    apron = RoundedRectangle(width=0.8, height=0.9, corner_radius=0.15, fill_color=ACCENT,
                             fill_opacity=1, stroke_width=0).move_to([0, -1.15, 0])
    head = Circle(0.38, fill_color="#C68642", fill_opacity=1, stroke_width=0)
    eyes = VGroup(Dot([-0.13, 0.05, 0], 0.04, color="#2B1B10"), Dot([0.13, 0.05, 0], 0.04, color="#2B1B10"))
    smile = Arc(radius=0.13, start_angle=-PI * 0.85, angle=PI * 0.7, stroke_color="#2B1B10",
                stroke_width=3).move_to([0, -0.12, 0])
    hat_band = RoundedRectangle(width=0.7, height=0.2, corner_radius=0.05, fill_color="#FFFFFF",
                                fill_opacity=1, stroke_width=0).move_to([0, 0.42, 0])
    puffs = VGroup(*[Circle(0.2, fill_color="#FFFFFF", fill_opacity=1, stroke_width=0).move_to([x, 0.66, 0])
                     for x in (-0.2, 0, 0.2)])
    return VGroup(body, apron, head, eyes, smile, puffs, hat_band).scale(scale)


def sticky(text, color="#FFF1A8", angle=0.0, size=22):
    t = T(text, size, "#2B2B2B", weight=BOLD)
    r = Rectangle(width=t.width + 0.4, height=t.height + 0.4, fill_color=color, fill_opacity=1,
                  stroke_color="#D9C86B", stroke_width=1)
    pin = Dot(r.get_top() + DOWN * 0.1, 0.05, color=BAD)
    return VGroup(r, t, pin).rotate(angle)


def card(title, lines, colors, width=3.4, title_color=GOLD, size=24):
    """A recipe card: a title plus coloured ingredient lines."""
    tt = T(title, size + 2, title_color, weight=BOLD)
    ls = VGroup(*[T(l, size, c) for l, c in zip(lines, colors)]).arrange(DOWN, aligned_edge=LEFT, buff=0.16)
    content = VGroup(tt, ls).arrange(DOWN, buff=0.25)
    box = RoundedRectangle(width=max(width, content.width + 0.5), height=content.height + 0.5,
                           corner_radius=0.18, fill_color=PANEL2, fill_opacity=1,
                           stroke_color=title_color, stroke_width=2)
    content.move_to(box)
    g = VGroup(box, tt, ls)
    g.title, g.lines, g.box = tt, ls, box
    return g


def caption_box(s, size=30, color=INK, max_w=12.8):
    t = T(s, size, color) if "<" not in s else MT(s, size, color)
    if t.width > max_w:
        t.scale_to_fit_width(max_w)
    bg = RoundedRectangle(width=t.width + 0.7, height=t.height + 0.4, corner_radius=0.16,
                          fill_color=PANEL, fill_opacity=0.95, stroke_color=ACCENT, stroke_width=1.5)
    t.move_to(bg)
    g = VGroup(bg, t)
    g.to_edge(DOWN, buff=0.3)
    return g


def heading(s, size=34, color=GOLD):
    t = T(s, size, color, weight=BOLD)
    t.to_corner(UL, buff=0.4)
    line = Line(t.get_corner(DL) + DOWN * 0.1, t.get_corner(DR) + DOWN * 0.1, stroke_color=ACCENT,
                stroke_width=3)
    return VGroup(t, line)


def times(size=36, color=MUTED):
    return T("×", size, color)


# ---------------------------------------------------------------------------
# Base scene: background, captions, and timing marks for the narration doc
# ---------------------------------------------------------------------------
TIMING_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "renders", "timing")


class Base(Scene):
    def setup(self):
        self.camera.background_color = BG
        self.cap = None
        self.marks = []
        self.head = None

    # time-stamped marks -> renders/timing/<Scene>.json (used for scene_timing.md)
    def mark(self, label):
        self.marks.append({"t": round(float(self.renderer.time), 2), "label": label})

    def tear_down(self):
        try:
            os.makedirs(TIMING_DIR, exist_ok=True)
            with open(os.path.join(TIMING_DIR, f"{type(self).__name__}.json"), "w") as f:
                json.dump({"duration": round(float(self.renderer.time), 2), "marks": self.marks}, f, indent=1)
        except Exception:
            pass

    def say(self, s, wait=0.0, size=30, color=INK, run_time=0.6):
        new = caption_box(s, size, color)
        anims = [FadeIn(new, shift=UP * 0.15)]
        if self.cap is not None:
            anims.append(FadeOut(self.cap, shift=DOWN * 0.15))
        self.play(*anims, run_time=run_time)
        self.cap = new
        self.mark("caption: " + s.replace("\n", " "))
        if wait:
            self.wait(wait)

    def unsay(self, run_time=0.4):
        if self.cap is not None:
            self.play(FadeOut(self.cap), run_time=run_time)
            self.cap = None

    def set_heading(self, s, run_time=0.6):
        new = heading(s)
        if self.head is None:
            self.play(Write(new[0]), Create(new[1]), run_time=run_time)
        else:
            self.play(FadeOut(self.head, shift=UP * 0.2), FadeIn(new, shift=UP * 0.2), run_time=run_time)
        self.head = new
        self.mark("heading: " + s)

    def clear_all(self, run_time=0.7):
        mobs = [m for m in self.mobjects]
        if mobs:
            self.play(*[FadeOut(m) for m in mobs], run_time=run_time)
        self.cap = None
        self.head = None
