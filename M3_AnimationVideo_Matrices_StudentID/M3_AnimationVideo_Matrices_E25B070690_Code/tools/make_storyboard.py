"""Build storyboard/storyboard.pdf (6-scene storyboard required by the assignment).

Frames are taken from the rendered video into storyboard/frames/ (see README).
Run:  python tools/make_storyboard.py      (needs: pip install reportlab)
"""
import os
import sys

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (Image, PageBreak, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # _Code folder
REPO = os.path.dirname(ROOT)  # repository root
sys.path.insert(0, ROOT)
FR = os.environ.get("STORYBOARD_FRAMES", os.path.join(REPO, "storyboard", "frames"))
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

# Unicode-capable fonts (macOS paths); fall back to Helvetica elsewhere
REG, BOLD = "Helvetica", "Helvetica-Bold"
for reg, bold in [("/System/Library/Fonts/Supplemental/Arial Unicode.ttf", "/System/Library/Fonts/Supplemental/Arial Bold.ttf"),
                  ("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf")]:
    if os.path.exists(reg) and os.path.exists(bold):
        pdfmetrics.registerFont(TTFont("UReg", reg))
        pdfmetrics.registerFont(TTFont("UBold", bold))
        pdfmetrics.registerFontFamily("UReg", normal="UReg", bold="UBold", italic="UReg", boldItalic="UBold")
        REG, BOLD = "UReg", "UBold"
        break
NAVY = colors.HexColor("#0E1A2B")
TEAL = colors.HexColor("#2EC4B6")
GOLD = colors.HexColor("#B8860B")

try:  # student details live in one place
    import importlib.util
    spec = importlib.util.spec_from_file_location("c", os.path.join(ROOT, "scenes", "common.py"))
    src = open(os.path.join(ROOT, "scenes", "common.py")).read()
    import re
    NAME = re.search(r'STUDENT_NAME = "(.*)"', src).group(1)
    SID = re.search(r'STUDENT_ID = "(.*)"', src).group(1)
    BATCH = re.search(r'BATCH = "(.*)"', src).group(1)
except Exception:
    NAME, SID, BATCH = "[Student Name]", "[Student ID]", "[Batch]"

H1 = ParagraphStyle("h1", fontName=BOLD, fontSize=22, leading=27, textColor=NAVY, spaceAfter=4)
H2 = ParagraphStyle("h2", fontName=BOLD, fontSize=15, leading=19, textColor=NAVY, spaceAfter=4)
B = ParagraphStyle("b", fontName=REG, fontSize=9.6, leading=12.6)
SM = ParagraphStyle("sm", fontName=REG, fontSize=8, leading=10, textColor=colors.HexColor("#555555"))
LAB = ParagraphStyle("lab", fontName=BOLD, fontSize=9.6, leading=12.6, textColor=TEAL)

SCENES = [
    dict(n="1", title="Hook / Real-life context", purpose="Hook / Context: spark curiosity and motivate the topic.",
         time="0:00 – 0:37",
         frames=[(2, "Opening frame: title, concept, student name & ID"), (16, "Scattered information"),
                 (24, "Notes organised into a table"), (33, "Table becomes matrix A")],
         visual="Opening title card (title, concept, name, ID, batch). A vector-drawn canteen: counter, rice / paneer / veg bowls, "
                "tea & coffee cups, cook, menu board. Nine sticky notes (cost, kcal, protein) appear scattered, then fly into "
                "a 3×3 table with coloured labels; grid lines fade and brackets appear: the table becomes matrix A.",
         narration="Introduce the canteen; the cook cannot keep track; organise into a table; question: how can we calculate "
                   "without repeating work? Reveal: this is a matrix.",
         math="A = [[20, 60, 30], [200, 250, 80], [4, 18, 3]]; columns = Rice, Paneer, Veg; rows = Cost (Rs), Calories, Protein (g)."),
    dict(n="2", title="Understanding matrices from zero", purpose="Concept introduction: definition, notation, learning goal.",
         time="0:37 – 1:28",
         frames=[(50, "Rows = properties"), (62, "Definition: A ="), (75, "Dimensions 3 × 3"), (80, "Entry a23 = 80")],
         visual="Bowls side by side → ROW; cups stacked → COLUMN (before the words are used). Each row then each column of the "
                "table glows in its own colour. Lines vanish → 'A ='. Row/col numbers, '3 rows × 3 columns'. Arrows point to "
                "a row and a column; their intersection a23 glows.",
         narration="Row and column in plain words; what each row/column of A means; definition of a matrix; dimensions are "
                   "rows × columns; every entry a_ij has an address and a meaning.",
         math="dim A = 3 × 3; a23 = 80 (calories of 1 unit veg); a12 = 60 (cost of 1 unit paneer, Rs 60)."),
    dict(n="3", title="Matrix addition & scalar multiplication", purpose="Visual intuition before the heavy algebra.",
         time="1:28 – 2:10",
         frames=[(97, "Matching positions added"), (103, "Same size rule"), (115, "Scalar 2A, packs double"),
                 (124, "Scalar defined")],
         visual="Two store-room stock matrices side by side; matching cells glow gold, copies fly into '1+5' etc., then "
                "simplify. A 2×2 + 2×3 example shows an orphan column in red. For 2A, a '×2' token visits every entry while "
                "packet icons on four shelves double.",
         narration="Addition combines matching information; sizes must match. Scalar multiplication scales every entry; the "
                   "number is a scalar.",
         math="[[1,2],[3,4]] + [[5,1],[2,3]] = [[6,3],[5,7]];  2·[[1,2],[3,4]] = [[2,4],[6,8]]."),
    dict(n="4", title="Worked example: matrix multiplication, three ways", purpose="Worked example: why and how the math works.",
         time="2:10 – 5:03",
         frames=[(140, "4A row × column = one entry"), (172, "4B Column Multiplication"), (214, "4C Recipe book: column per dish"),
                 (255, "4D Row Multiplication"), (279, "Two views of the same AB"), (300, "4E Why three viewpoints")],
         visual="4A: [[1,2],[2,5]][[3,1],[2,0]]: row/column boxes, pair products, sum into one cell. "
                "4B: recipe card → v; each full ingredient column of A is copied down with its coefficient (paneer greyed to "
                "zeros) and summed row by row. 4C: three recipe cards → vectors → slide together into B; AB built one dish "
                "column at a time. 4D: cost row of A placed left of B; scaled rows of B summed; rows of AB filled; column box "
                "vs row box on AB. 4E: three cards comparing the viewpoints.",
         narration="Familiar method builds one entry at a time → column view: a vector on the right is a recipe; a matrix "
                   "on the right is a recipe book → row view: a row on the left weights the rows of B → same product, "
                   "different questions. Not 'always faster'.",
         math="Av = 1·C1 + 0·C2 + 1·C3 = [50, 280, 7].  AB = [A r1 | A r2 | A r3] = [[50,110,150],[280,530,580],[7,25,39]]. "
              "Row 1: 20·[1,1,0] + 60·[0,1,2] + 30·[1,1,1] = [50,110,150]; rows 2, 3 likewise."),
    dict(n="5", title="Interpretation: dimensions & meaning", purpose="Connect algebra back to the canteen.",
         time="5:03 – 5:42",
         frames=[(310, "(m×n)(n×p) = (m×p)"), (322, "Incompatible: 3 ≠ 2"), (328, "AB ≠ BA"), (336, "Binary image: UX")],
         visual="Dimension rule with the inner n's joined by a gold arc and the outer m, p copied to the answer; the same "
                "with words (properties × ingredients)(ingredients × dishes) = (properties × dishes). A 2-row recipe book "
                "fails (veg = ?). AB ≠ BA side by side. A 4×4 pixel grid and its 0/1 matrix move up under U·X.",
         narration="Inner sizes must match because each recipe needs an amount for every ingredient; outer sizes give the "
                   "answer. Order matters. Matrices also describe pictures: left multiplication moves complete rows.",
         math="(3×3)(3×3) = 3×3; (3×3)(2×3) undefined; BA = [[220,310,110],[208,286,86],[224,328,113]] ≠ AB; "
              "U X0 shifts rows up."),
    dict(n="6", title="Summary & credits", purpose="Recap 3 takeaways; references, music credit, AI disclosure.",
         time="5:42 – 6:17",
         frames=[(346, "Three takeaways"), (362, "Table → matrix → finished menu"), (372, "Closing frame: Summary & Credits")],
         visual="Three numbered takeaways appear one by one. Final visual: canteen table → matrix A → × recipe book B → a "
                "chalkboard 'Finished Menu' (AB with dish names). Closing frame 'Summary & Credits': references, original "
                "music credit, AI disclosure, narration note, and student name / ID / batch.",
         narration="Recap the three ideas; from messy canteen to complete menu; point to the credits and thank the viewer.",
         math="—"),
]


def frame(t, cap, w):
    p = os.path.join(FR, f"f_{t}.jpg")
    img = Image(p, width=w, height=w * 9 / 16)
    return [img, Paragraph(f"<b>{t // 60}:{t % 60:02d}</b>  {cap}", SM)]


def build():
    out = os.path.join(REPO, "storyboard", "storyboard.pdf")
    doc = SimpleDocTemplate(out, pagesize=landscape(A4), leftMargin=14 * mm, rightMargin=14 * mm,
                            topMargin=12 * mm, bottomMargin=12 * mm, title="Storyboard: What Does a Matrix Represent?")
    W = landscape(A4)[0] - 28 * mm
    st = []
    st.append(Paragraph("Storyboard: What Does a Matrix Represent?", H1))
    st.append(Paragraph("Understanding matrix operations through real-life visuals · Mathematics-3 (M3) Animation Video · "
                        "Newton School of Technology", B))
    st.append(Spacer(1, 6))
    meta = [["Student", NAME, "Student ID", SID, "Batch", BATCH],
            ["Topic", "Matrices & matrix operations", "Tool", "Manim Community Edition (Python)", "Length", "6:17 (limit 7:00)"]]
    t = Table(meta, colWidths=[22 * mm, 70 * mm, 24 * mm, 70 * mm, 18 * mm, 45 * mm])
    t.setStyle(TableStyle([("FONT", (0, 0), (-1, -1), REG, 9), ("FONT", (0, 0), (0, -1), BOLD, 9),
                           ("FONT", (2, 0), (2, -1), BOLD, 9), ("FONT", (4, 0), (4, -1), BOLD, 9),
                           ("GRID", (0, 0), (-1, -1), 0.4, colors.grey), ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#F4F8FB"))]))
    st += [t, Spacer(1, 8)]
    st.append(Paragraph("<b>Learning objective.</b> By the end of this video, the viewer will be able to explain what a "
                        "matrix represents, read its dimensions and entries, add matrices and multiply by a scalar, and "
                        "interpret matrix multiplication three ways: entry by entry, as a combination of complete columns "
                        "(Column Multiplication), and as a combination of complete rows (Row Multiplication).", B))
    st.append(Spacer(1, 4))
    st.append(Paragraph("<b>Audience.</b> A complete beginner (about 12 years old). <b>Teaching credo:</b> I see, I forget; "
                        "I hear, I remember; I do, I understand. Every term is shown visually before it is named.", B))
    st.append(Spacer(1, 4))
    st.append(Paragraph("<b>Colour code (constant throughout).</b> Ingredients / columns of A: Rice = yellow, Paneer = orange, "
                        "Veg = green. Properties / rows of A and AB: Cost = blue, Calories = pink-red, Protein = purple. "
                        "Dishes / columns of B and AB: teal highlight. Gold = key idea / matching dimension; red = not allowed.", B))
    st.append(Spacer(1, 8))
    ov = [["#", "Scene (official purpose)", "Time", "Main visual idea"]]
    for s in SCENES:
        ov.append([s["n"], Paragraph(f"<b>{s['title']}</b><br/>{s['purpose']}", B), s["time"], Paragraph(s["visual"][:230] + "…", B)])
    t = Table(ov, colWidths=[8 * mm, 70 * mm, 24 * mm, W - 102 * mm])
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), NAVY), ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                           ("FONT", (0, 0), (-1, 0), BOLD, 9), ("FONT", (0, 1), (-1, -1), REG, 9),
                           ("VALIGN", (0, 0), (-1, -1), "TOP"), ("GRID", (0, 0), (-1, -1), 0.4, colors.grey)]))
    st.append(t)

    for s in SCENES:
        st.append(PageBreak())
        st.append(Paragraph(f"Scene {s['n']}: {s['title']}   <font size=11 color='#2EC4B6'>{s['time']}</font>", H2))
        st.append(Paragraph(f"<b>Official purpose:</b> {s['purpose']}", B))
        st.append(Spacer(1, 6))
        fw = (W - 9 * mm) / 4 if len(s["frames"]) <= 4 else (W - 6 * mm) / 3
        per = 4 if len(s["frames"]) <= 4 else 3
        cells = [frame(t_, c, fw) for t_, c in s["frames"]]
        rows = [cells[i:i + per] for i in range(0, len(cells), per)]
        for r in rows:
            while len(r) < per:
                r.append("")
        ft = Table(rows, colWidths=[fw + 2 * mm] * per)
        ft.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP")]))
        st.append(ft)
        st.append(Spacer(1, 6))
        info = [[Paragraph("Visual plan", LAB), Paragraph(s["visual"], B)],
                [Paragraph("Narration plan", LAB), Paragraph(s["narration"], B)],
                [Paragraph("Mathematics", LAB), Paragraph(s["math"], B)]]
        it = Table(info, colWidths=[32 * mm, W - 32 * mm])
        it.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LINEBELOW", (0, 0), (-1, -2), 0.3, colors.lightgrey)]))
        st.append(it)

    def footer(c, d):
        c.setFont(REG, 7.5)
        c.setFillColor(colors.grey)
        c.drawString(14 * mm, 7 * mm, "M3 Animation Video · Storyboard · frames captured from the rendered video · "
                                      "AI assistance (Claude Code) used for development")
        c.drawRightString(landscape(A4)[0] - 14 * mm, 7 * mm, f"Page {d.page}")

    doc.build(st, onFirstPage=footer, onLaterPages=footer)
    print("wrote", out)


if __name__ == "__main__":
    build()
