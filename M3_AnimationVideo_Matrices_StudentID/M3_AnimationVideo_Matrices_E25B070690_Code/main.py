"""Render every scene at 1920x1080 and join them into one MP4.

Usage (from this folder, with the virtual environment active):
    python main.py            # full quality 1080p30 render + concat (+ music mix if present)
    python main.py --preview  # fast 480p preview
"""
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.dirname(os.path.abspath(__file__))  # this _Code folder
REPO = os.path.dirname(ROOT)  # repository root: renders/ and assets/ live here
SCENES = [
    ("scenes/scene1_hook.py", "Scene1Hook"),
    ("scenes/scene2_matrix_basics.py", "Scene2MatrixBasics"),
    ("scenes/scene3_basic_operations.py", "Scene3BasicOperations"),
    ("scenes/scene4_matrix_multiplication.py", "Scene4ATraditional"),
    ("scenes/scene4_matrix_multiplication.py", "Scene4BColumnMethod"),
    ("scenes/scene4_matrix_multiplication.py", "Scene4CRecipeBook"),
    ("scenes/scene4_matrix_multiplication.py", "Scene4DRowMethod"),
    ("scenes/scene4_matrix_multiplication.py", "Scene4EWhyUseful"),
    ("scenes/scene5_interpretation.py", "Scene5Interpretation"),
    ("scenes/scene6_summary.py", "Scene6Summary"),
]
PREVIEW = "--preview" in sys.argv
MANIM = [sys.executable, "-m", "manim"]


def render(item):
    path, cls = item
    media = os.path.join(ROOT, "media_build", cls)  # separate dirs = safe parallel renders
    q = ["-ql"] if PREVIEW else ["-r", "1920,1080", "--fps", "30"]
    cmd = MANIM + q + ["--disable_caching", "--media_dir", media, "-o", cls, path, cls]
    r = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
    if r.returncode:
        print(r.stdout[-3000:], r.stderr[-3000:])
        raise SystemExit(f"render failed: {cls}")
    for dp, _, fs in os.walk(os.path.join(media, "videos")):
        for f in fs:
            if f == cls + ".mp4" and "partial" not in dp:
                print("rendered", cls)
                return os.path.join(dp, f)
    raise SystemExit(f"no output for {cls}")


def main():
    with ThreadPoolExecutor(max_workers=5) as ex:
        outs = list(ex.map(render, SCENES))
    os.makedirs(os.path.join(REPO, "renders"), exist_ok=True)
    lst = os.path.join(REPO, "renders", "concat.txt")
    with open(lst, "w") as f:
        for o in outs:
            f.write(f"file '{o}'\n")
    silent = os.path.join(REPO, "renders", "M3_Matrix_Operations_silent.mp4" if not PREVIEW else "preview_silent.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst,
                    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-r", "30", "-an",
                    "-movflags", "+faststart", silent], check=True)
    print("silent video:", silent)
    music = os.path.join(REPO, "assets", "music", "background_music.wav")
    if not os.path.exists(music):
        music = os.path.join(REPO, "assets", "music", "background_music.m4a")
    if os.path.exists(music) and not PREVIEW:
        out = os.path.join(REPO, "renders", "M3_Matrix_Operations_with_music.mp4")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", silent, "-i", music, "-map", "0:v", "-map", "1:a",
                        "-c:v", "copy", "-filter:a", "volume=0.3", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out],
                       check=True)
        print("video with music track:", out)


if __name__ == "__main__":
    main()
