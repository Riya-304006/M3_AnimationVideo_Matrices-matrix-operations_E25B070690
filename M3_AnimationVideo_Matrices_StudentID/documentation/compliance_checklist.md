# Assignment Compliance Checklist

✅ done and verified · ⏳ needs **your** action · ℹ️ note

## Official requirements (M3 Animation Video Project Instructions)

| # | Requirement | Status | Evidence |
|---|---|---|---|
| 1 | One focused concept from the topic bank | ✅ | "Matrices & matrix operations": dimensions, entries, addition, scalar multiplication, matrix multiplication |
| 2 | Six-scene storyboard, submitted as PDF | ✅ | `storyboard/storyboard.pdf` (scenes follow Hook → Concept → Visual intuition → Worked example → Interpretation → Summary) |
| 3 | About 5 minutes, strictly under 7:00 | ✅ ℹ️ | 6:17. The extra time goes to the multiplication scene and leaves pauses for narration. |
| 4 | 16:9 landscape, 1080p, MP4 | ✅ | ffprobe: 1920×1080, H.264, 30 fps, `.mp4` |
| 5 | Clear voice-over narration | ✅ | Recorded by the student; voice −16 LUFS, music ducked underneath |
| 6 | Opening frame: title, concept, student name & ID | ✅ | First frame: Riya Singh · E25B070690 · Neumann |
| 7 | Closing frame: summary & credits | ✅ | Scene 6: 3 takeaways, finished menu, then the Summary & Credits frame (references, music credit, AI disclosure, name/ID/batch) |
| 8 | Optional background music at low volume, credited | ✅ | Original track, separate file, credited in README and `assets/music/MUSIC_CREDITS.md`; ducked under the voice by `mix_final.sh` |
| 9 | Disclose AI tools | ✅ | README, storyboard footer, music credit file |
| 10 | Complete animation source code in the same repo | ✅ | `M3_AnimationVideo_Matrices_E25B070690_Code/` (main.py, scenes/, tools/) |
| 11 | Mathematical verification | ✅ | `documentation/mathematical_verification.md`; `python …_Code/tools/verify_math.py` → ALL CHECKS PASSED |
| 12 | Define all notation before use | ✅ | Row/column shown before naming; a_ij, dimensions, scalar, C₁, v, B defined on screen |
| 13 | Teach *why*, not a slideshow | ✅ | Every animation shows a step: columns copied and scaled, rows weighted, dimensions linked |
| 14 | Public GitHub repo named `M3_AnimationVideo_Concept_StudentID` | ⏳ | Name it `M3_AnimationVideo_Matrices_E25B070690`; steps in README §6 |
| 15 | Final `_Video.mp4` in the repo | ✅ | `M3_AnimationVideo_Matrices_E25B070690_Video.mp4` at the repo root: 1920×1080, 6:17, voice + music |
| 16 | Submit link via Google Form before 25 November | ⏳ | Check the link in an incognito window first |
| 17 | Viva readiness | ⏳ | Read `mathematical_verification.md` and `…_Code/scenes/common.py` (the `Mat` class); README explains each file |

ℹ️ Code folder: `M3_AnimationVideo_Matrices_E25B070690_Code/` (the `_Code/` deliverable). The silent and music-only versions of the animation are kept in `renders/`.

## Creative brief (project instructions)

| Item | Status |
|---|---|
| Canteen hook, scattered info → table → matrix → title | ✅ (title card is shown first so the opening frame meets the rubric) |
| Rows / columns / dimensions / a_ij with pointers | ✅ |
| Addition with matching highlights + same-size rule | ✅ |
| Scalar multiplication with visual doubling | ✅ |
| Traditional method → question "whole column at once?" | ✅ |
| Column Multiplication, Av = 1C₁ + 0C₂ + 1C₃ = [50, 280, 7], zero column contributes nothing | ✅ |
| Recipe cards → vectors → recipe-book matrix B; AB column by column | ✅ |
| Row Multiplication, all three rows, same AB | ✅ |
| Columns of AB = dishes; rows of AB = properties | ✅ |
| Why each viewpoint is useful, without claiming "always faster" | ✅ |
| (m×n)(n×p) = (m×p) with canteen meanings; incompatible case; AB ≠ BA | ✅ |
| Binary image pixel-grid connection | ✅ |
| Three takeaways; table → matrix → finished menu; references; AI disclosure | ✅ |
| Consistent colours (ingredients, properties, dishes) | ✅ |
| No AI voice / TTS | ✅ |
| Silent master video + separate music track | ✅ |
| Interactive HTML demo: column / row / recipe-book modes, steps, edit, validation | ✅ (tested in a browser: all canteen values, validation errors, live recomputation) |

## Final quality checks performed

| Check | Result |
|---|---|
| All 10 scene parts rendered and joined in order | ✅ |
| Duration | 6:17.03 |
| Resolution / aspect ratio | 1920×1080 / 16:9 |
| MP4 container, H.264, yuv420p, faststart | ✅ |
| Visual inspection (contact sheets every 3–8 s + full-res frames) | ✅ Clipping and overlap issues found and fixed (Scene 2 a_ij panel, 4B labels, 4D long lines, 4E cards) |
| Every equation and intermediate value | ✅ matches `verify_math.py` |
| Music level in the music-only video | −26 LUFS (background); after `mix_final.sh` the voice is −16 LUFS with music ducked |
