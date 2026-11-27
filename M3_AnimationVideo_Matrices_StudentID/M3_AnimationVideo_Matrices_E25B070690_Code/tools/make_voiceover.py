"""Voiceover script, timed to the rendered video.

Each block starts at a cue time (seconds) taken from renders/timing/*.json and lasts until the next block.
The text of every block is short enough to be spoken calmly inside its window
(checked below: at most ~2.5 words per second, about 150 words per minute).

Writes:
  documentation/narration_script.md         read-along script with times and windows
  renders/voiceover_cues.srt                subtitle file: open it with the video in VLC/IINA as a teleprompter
Run:  python tools/make_voiceover.py
"""
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # _Code folder
REPO = os.path.dirname(ROOT)  # repository root
VIDEO_END = 377.03  # length of renders/M3_Matrix_Operations_silent.mp4

# (start_seconds, scene, what is on screen, words to say)
BLOCKS = [
    # ---- Scene 1: Hook ----
    (0.00, "1", "Title card with your name", "Hi, I'm Riya Singh. What does a matrix really represent? Let's find out."),
    (5.80, "1", "The canteen appears", "Picture our campus canteen. It sells rice, paneer, vegetables, tea and coffee."),
    (12.00, "1", "Sticky notes everywhere", "The cook must track the cost, calories and protein of everything. What a mess!"),
    (18.10, "1", "Notes fly into a table", "Let's organise it into a table: one column for each ingredient, one row for each property."),
    (26.00, "1", "Question caption", "But how can we calculate without repeating the same work?"),
    (31.10, "1", "Lines vanish, brackets appear", "Remove the lines, keep the numbers: that's a matrix. But what does it represent?"),
    # ---- Scene 2: Matrices from zero ----
    (37.30, "2", "Three bowls side by side", "Things side by side, left to right, form a row."),
    (42.00, "2", "Three cups stacked", "Things stacked from top to bottom form a column."),
    (46.70, "2", "Rows of the table light up", "In our table, row one is cost for every ingredient. Row two is calories, row three is protein."),
    (54.70, "2", "Columns light up", "Column one is everything about rice. Then paneer, then vegetables."),
    (59.10, "2", "'A =' appears", "A matrix: numbers arranged in rows and columns."),
    (62.70, "2", "3 rows × 3 columns", "Three rows and three columns, so A is a three-by-three matrix. We always say rows first, then columns."),
    (71.00, "2", "a_ij, arrows point to 80", "Every number has an address: a-i-j means row i, column j. So a-two-three is the calories of veg: eighty."),
    (79.50, "2", "Arrows point to 60", "And a-one-two is sixty: paneer costs sixty rupees."),
    (84.90, "2", "Caption: every number has a job", "Every number has a job."),
    # ---- Scene 3: Addition and scalar ----
    (88.10, "3", "Two store-room matrices", "Now addition. Two store rooms record their stock in the same layout."),
    (93.80, "3", "Matching cells glow one by one", "For the total, add numbers in matching positions: one plus five, two plus one, three plus two, four plus three."),
    (104.00, "3", "6, 3, 5, 7", "Six, three, five, seven."),
    (106.00, "3", "2×2 + 2×3: no partner", "Both matrices must be the same size, or some numbers have no partner."),
    (112.60, "3", "Packs double, ×2 on each entry", "Scalar multiplication: tomorrow the canteen wants double. Multiply every entry by two: two, four, six, eight."),
    (123.77, "3", "Caption: scalar", "The same number multiplies every entry. That number is called a scalar."),
    # ---- Scene 4A: familiar way ----
    (129.57, "4A", "Row and column boxes, 1×3 + 2×2", "Now multiplication. In school we take a row of the first, a column of the second: one times three, plus two times two."),
    (140.27, "4A", "= 3 + 4 = 7", "Three plus four: seven. One entry."),
    (144.10, "4A", "16, then 1 and 2", "Row two with column one gives sixteen, and we repeat for every entry."),
    (150.47, "4A", "Question caption", "One entry at a time. What about a whole column?"),
    # ---- Scene 4B: Column Multiplication ----
    (155.47, "4B", "Coloured columns of A", "Column multiplication! Each column of A is one ingredient's profile."),
    (160.37, "4B", "Recipe card becomes v", "A recipe: one rice, zero paneer, one veg. Three ingredients, so three entries."),
    (166.67, "4B", "Rice column copied down", "The vector says how much of each complete column to use. Rice: once."),
    (173.17, "4B", "Paneer column turns to zeros", "Paneer: zero times. A column times zero is all zeros, so no paneer."),
    (179.37, "4B", "Veg column, then row-by-row sums", "Veg: once. Now add the complete columns, row by row: fifty, two hundred eighty, seven."),
    (188.77, "4B", "Cost ₹50 · 280 kcal · 7 g", "This bowl costs fifty rupees, with 280 calories and 7 grams of protein."),
    # ---- Scene 4C: recipe book ----
    (195.57, "4C", "Recipe cards become vectors", "But the canteen has a whole menu. Three recipes become three column vectors, placed side by side."),
    (205.17, "4C", "B formed, rows boxed", "A matrix on the right is a recipe book! Its rows match A's columns."),
    (212.37, "4C", "AB = [A×Recipe 1 | …]", "Each column of AB is A times one recipe. Dish one we already know."),
    (218.27, "4C", "Dish 2 and Dish 3 equations", "Dish two, one of everything: one-ten, five-thirty, twenty-five. Dish three: one-fifty, five-eighty, thirty-nine."),
    (229.47, "4C", "Column 2 highlighted", "So one column of AB is one complete dish. A recipe book makes the whole menu."),
    # ---- Scene 4D: Row Multiplication ----
    (237.67, "4D", "Rows of A coloured", "Now row multiplication. The rows of A are cost, calories and protein."),
    (243.67, "4D", "Cost row placed left of B", "Put the cost row on the left of B. It says how much of each row to use."),
    (251.60, "4D", "Scaled rows of B", "Twenty times the rice row, plus sixty times paneer, plus thirty times veg."),
    (258.70, "4D", "[50 110 150]", "The cost of every dish!"),
    (261.50, "4D", "Calories and protein rows", "Same for the calories row and the protein row. Row by row, we get exactly the same AB."),
    (272.04, "4D", "Column box and row box on AB", "Each column of AB is one dish. Each row is one property across every dish. Same product, two ways."),
    # ---- Scene 4E: why ----
    (283.24, "4E", "Three cards appear", "Why three viewpoints? One number? Row times column. One whole dish? The column way. One property for every dish? The row way."),
    (295.54, "4E", "Final gold line", "None is always faster. Same multiplication, different viewpoints, better understanding."),
    # ---- Scene 5: interpretation ----
    (302.74, "5", "A B = AB, all 3×3", "Three-by-three times three-by-three gives three-by-three."),
    (306.24, "5", "(m×n)(n×p) = (m×p)", "In general, the inside numbers must match; the outside numbers give the answer's size."),
    (313.34, "5", "properties × ingredients …", "Every recipe needs an amount for every ingredient. The answer: properties for each dish."),
    (321.54, "5", "3 ≠ 2, cannot multiply", "No veg row? Then no answer. The sizes don't match."),
    (326.64, "5", "AB ≠ BA", "And order matters: BA is not equal to AB."),
    (332.84, "5", "Pixel grid moves up", "A black-and-white picture is a matrix of zeros and ones. Multiplying by U moves its rows up."),
    # ---- Scene 6: summary ----
    (341.64, "6", "Takeaway 1", "To sum up: a matrix organises information, and every position has meaning."),
    (348.04, "6", "Takeaway 2", "Addition matches entries; a scalar scales every entry."),
    (353.04, "6", "Takeaway 3", "Multiply by entries, columns, or rows: pick your question."),
    (357.94, "6", "Table → matrix → finished menu", "From a messy canteen, to a table, to a matrix, to a complete menu."),
    (366.54, "6", "Summary & Credits frame", "My references, music credit and AI disclosure are on screen. I recorded this narration myself. Thanks for watching!"),
]
SCENES = {"1": "Scene 1: Hook, the canteen", "2": "Scene 2: Understanding matrices from zero",
          "3": "Scene 3: Addition and scalar multiplication", "4A": "Scene 4A: Multiplication, the familiar way",
          "4B": "Scene 4B: Column Multiplication", "4C": "Scene 4C: A matrix on the right is a recipe book",
          "4D": "Scene 4D: Row Multiplication", "4E": "Scene 4E: Why three viewpoints?",
          "5": "Scene 5: Dimensions and meaning", "6": "Scene 6: Summary & Credits"}
MAX_WPS = 2.5      # never faster than this
END_MARGIN = 1.5   # finish the last line this many seconds before the video ends


def ts(t, srt=False):
    m, s = divmod(t, 60)
    if srt:
        return f"00:{int(m):02d}:{int(s):02d},{int(round((s % 1) * 1000)):03d}"
    return f"{int(m)}:{s:04.1f}"


def rows():
    out = []
    for k, (t0, sc, scr, txt) in enumerate(BLOCKS):
        t1 = BLOCKS[k + 1][0] if k + 1 < len(BLOCKS) else VIDEO_END - END_MARGIN
        w = len(txt.split())
        out.append(dict(t0=t0, t1=t1, sc=sc, scr=scr, txt=txt, w=w, wps=w / (t1 - t0)))
    return out


def main():
    R = rows()
    bad = [r for r in R if r["wps"] > MAX_WPS]
    for r in bad:
        print(f"TOO FAST at {ts(r['t0'])}: {r['w']} words in {r['t1'] - r['t0']:.1f}s")
    if bad:
        sys.exit(1)
    total_w = sum(r["w"] for r in R)
    md = ["# Voiceover Script (synced to the video)", "",
          f"**Video:** `renders/M3_Matrix_Operations_silent.mp4`, length **{ts(VIDEO_END)}** ({VIDEO_END:.2f} s).  ",
          f"**Script:** {len(R)} lines, {total_w} words, about {round(total_w / (VIDEO_END / 60))} words per minute "
          f"(slow and clear). Every line fits inside its time window, and the last line ends {END_MARGIN:.1f} s before the video ends.", "",
          "## How to stay in sync", "",
          "1. **Start each line when the video reaches its start time.** If you finish early, simply wait for the next start time; "
          "the gaps are intentional so viewers can look at the calculation.",
          "2. Optional: open the silent video in **VLC** and add `renders/voiceover_cues.srt` as subtitles "
          "(Subtitle → Add Subtitle File): the same lines appear as a teleprompter.",
          "3. Record in one take from the very start of the video. If your recording begins before the video, trim it so your "
          "first word (“Hi, I'm Riya Singh”) is at 0:00.",
          "4. Combine: `M3_AnimationVideo_Matrices_E25B070690_Code/tools/mix_final.sh narration.wav E25B070690` → `M3_AnimationVideo_Matrices_E25B070690_Video.mp4` "
          "(the script stops the output at the exact video length, so the final file is always in sync).", ""]
    cur = None
    for r in R:
        if r["sc"] != cur:
            cur = r["sc"]
            sc_rows = [x for x in R if x["sc"] == cur]
            md += ["", f"## {SCENES[cur]}  ({ts(sc_rows[0]['t0'])} – {ts(sc_rows[-1]['t1'])})", "",
                   "| Start | End | Window | On screen | Say |", "|---|---|---|---|---|"]
        md.append(f"| **{ts(r['t0'])}** | {ts(r['t1'])} | {r['t1'] - r['t0']:.1f} s | {r['scr']} | {r['txt']} |")
    md += ["", "---", "", "## Plain read-along version", ""]
    md += [f"`{ts(r['t0'])}`  {r['txt']}  " for r in R]
    open(os.path.join(REPO, "documentation", "narration_script.md"), "w").write("\n".join(md) + "\n")

    srt = []
    for k, r in enumerate(R, 1):
        srt += [str(k), f"{ts(r['t0'], True)} --> {ts(r['t1'] - 0.05, True)}", r["txt"], ""]
    srt_path = os.path.join(REPO, "renders", "voiceover_cues.srt")
    open(srt_path, "w").write("\n".join(srt))
    print(f"OK: {len(R)} lines, {total_w} words, max {max(r['wps'] for r in R):.2f} words/s; wrote narration_script.md and voiceover_cues.srt")



if __name__ == "__main__":
    main()
