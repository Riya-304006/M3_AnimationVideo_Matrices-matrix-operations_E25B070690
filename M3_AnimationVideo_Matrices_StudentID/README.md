# What Does a Matrix Represent?
### Understanding matrix operations through real-life visuals · M3 Animation Video

**Newton School of Technology · Mathematics-3 (M3) · Internal Assessment, Project Option 1 (Animation Video)**

| | |
|---|---|
| Student | Riya Singh · ID E25B070690 · Batch Neumann |
| Concept | Matrices & matrix operations: dimensions, entries, addition, scalar multiplication, matrix multiplication (entry-by-entry, Column Multiplication, Row Multiplication) |
| Video | 1920 × 1080, 16:9, MP4 (H.264), 30 fps, **6:17** (limit 7:00), narrated by the student, with background music |
| Tools | Manim Community Edition 0.22 (Python 3.12), ffmpeg, numpy |

**Learning objective.** By the end of this video, a complete beginner can explain what a matrix represents, read its dimensions and entries, add matrices and multiply by a scalar, and interpret matrix multiplication three ways: entry by entry, as a combination of complete columns, and as a combination of complete rows.

---

## Deliverables

| Deliverable | Location |
|---|---|
| **Final video** (1080p, 16:9, opening frame with title, concept, name & ID; closing Summary & Credits frame; my narration + background music) | [`M3_AnimationVideo_Matrices_E25B070690_Video.mp4`](M3_AnimationVideo_Matrices_E25B070690_Video.mp4) |
| **Complete animation source code** | [`M3_AnimationVideo_Matrices_E25B070690_Code/`](M3_AnimationVideo_Matrices_E25B070690_Code/) |
| Storyboard PDF (6 scenes) | `storyboard/storyboard.pdf` |
| Interactive learning tool | `interactive_demo/index.html` |
| Animation without voice (silent) | `renders/M3_Matrix_Operations_silent.mp4` |
| Animation with music only (no voice) | `renders/M3_Matrix_Operations_with_music.mp4` |
| Background music (separate track) + credit | `assets/music/background_music.m4a`, `assets/music/MUSIC_CREDITS.md` |
| Mathematical verification | `documentation/mathematical_verification.md` + `…_Code/tools/verify_math.py` |
| Narration script (timed) | `documentation/narration_script.md` |
| Compliance checklist | `documentation/compliance_checklist.md` |

## Repository structure

```
M3_AnimationVideo_Matrices_E25B070690/
├── M3_AnimationVideo_Matrices_E25B070690_Video.mp4   # FINAL video: animation + my voice + music
├── M3_AnimationVideo_Matrices_E25B070690_Code/       # complete animation source code
│   ├── main.py                         # renders all scenes in parallel and joins them into one MP4
│   ├── manim.cfg                       # background colour / media folder
│   ├── requirements.txt
│   ├── scenes/
│   │   ├── common.py                   # colours, fonts, Mat (matrix) class, icons, captions, student details
│   │   ├── scene1_hook.py              # opening frame + canteen story → table → matrix
│   │   ├── scene2_matrix_basics.py     # rows, columns, definition, dimensions, a_ij
│   │   ├── scene3_basic_operations.py  # addition (same-size rule) and scalar multiplication
│   │   ├── scene4_matrix_multiplication.py  # 4A row·column, 4B column, 4C recipe book, 4D row, 4E why
│   │   ├── scene5_interpretation.py    # (m×n)(n×p), incompatible sizes, AB ≠ BA, binary image
│   │   └── scene6_summary.py           # 3 takeaways, table → matrix → menu, Summary & Credits frame
│   └── tools/
│       ├── verify_math.py              # independent check of every number in the video
│       ├── make_music.py               # generates the original background music
│       ├── mix_final.sh                # silent video + narration + music → final MP4
│       ├── make_voiceover.py           # timed narration script
│       └── make_storyboard.py          # rebuilds storyboard/storyboard.pdf
├── renders/                            # silent video, music-only video, timing marks
├── storyboard/storyboard.pdf
├── interactive_demo/                   # HTML + CSS + JS learning tool (3 modes)
├── assets/music/                       # original background track + credit
└── documentation/                      # verification, narration script, checklist
```

## 1. Set up (once)

macOS (Homebrew):

```bash
brew install ffmpeg cairo pango pkg-config
```

```bash
cd M3_AnimationVideo_Matrices_E25B070690_Code
```

```bash
python3.12 -m venv .venv
```

```bash
source .venv/bin/activate
```

```bash
pip install -r requirements.txt
```

Ubuntu/Debian: `sudo apt install ffmpeg libcairo2-dev libpango1.0-dev pkg-config python3-dev`, then the same `venv` and `pip` steps.
Windows: follow the official Manim CE install guide, then `pip install -r requirements.txt`. **No LaTeX is required.**

## 2. Render the animation again

From inside `M3_AnimationVideo_Matrices_E25B070690_Code/`:

```bash
python main.py
```

This renders all 10 scene parts at 1920×1080, 30 fps, joins them, and writes `renders/M3_Matrix_Operations_silent.mp4` (no audio) and `renders/M3_Matrix_Operations_with_music.mp4` (music only) in the repository root.

Fast low-resolution preview: `python main.py --preview`. Single scene: `manim -ql scenes/scene2_matrix_basics.py Scene2MatrixBasics`.

Student details are at the top of `scenes/common.py`; they appear on the opening and closing frames.

## 3. Add narration and music

The final video was made by putting my recorded narration on the silent render, with the background music underneath. The voice is normalised to −16 LUFS, and the music ducks automatically while I speak. To redo it with a new narration file:

```bash
M3_AnimationVideo_Matrices_E25B070690_Code/tools/mix_final.sh narration.wav E25B070690
```

## 4. Interactive learning tool

Open `interactive_demo/index.html` in any browser.

- **Column method**: edit A and the recipe vector v; step through scaling each complete column, then adding.
- **Row method**: a row vector x on the left of the recipe book B; step through scaling each complete row of B.
- **Recipe book**: A × B built one dish column at a time; then click any cell, row label or column label of AB for its calculation and meaning.
- Previous / Next / Reset, editable values, matrix sizes 1–4, and dimension-compatibility checks with plain-language error messages.

## 5. Check the mathematics

```bash
python M3_AnimationVideo_Matrices_E25B070690_Code/tools/verify_math.py
```

## 6. Upload to GitHub (public repository)

1. On github.com create a **Public** repository named **`M3_AnimationVideo_Matrices_E25B070690`**.
2. In this folder, run:

```bash
git init
```

```bash
git add .
```

```bash
git commit -m "M3 animation video: matrices and matrix operations"
```

```bash
git branch -M main
```

```bash
git remote add origin https://github.com/<your-username>/M3_AnimationVideo_Matrices_E25B070690.git
```

```bash
git push -u origin main
```

3. Open the repository link in a private/incognito window to confirm it is public and the video plays.

All files are below GitHub's 100 MB limit (the final video is about 35 MB). Build folders (`media/`, `media_build/`) and the large `.wav` music file are excluded by `.gitignore`.

## Credits

- **References:** Newton School of Technology Mathematics-3 lecture material; M3 Linear Algebra Sheet 2 *Multiplication* (column/row viewpoints, canteen example, binary-image shifts); Official M3 Animation Video Project Instructions.
- **Music:** original track generated in code (`tools/make_music.py`), with no third-party audio.
- **Narration:** recorded by the student, Riya Singh. No AI voice or text-to-speech is used.
- **AI disclosure:** AI assistance (Claude Code) was used for animation development, coding and visual production, including the interactive demo, music generator and documentation drafts. The student is responsible for reviewing the mathematical content and the final presentation.
