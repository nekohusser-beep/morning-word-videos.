"""Contact sheet of every clip so far, shown in the notebook. %run view.py [glob]"""
import glob, subprocess, sys
from IPython.display import Image, display
g = sys.argv[1] if len(sys.argv) > 1 else "*_t?"
F = sorted(glob.glob(f"/content/out/{g}.mp4")); print(len(F), [f.split("/")[-1] for f in F])
for f in F: subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f, "-vf", "fps=1,scale=150:-2,tile=4x1", "-frames:v", "1", f[:-4] + ".png"])
P = [f[:-4] + ".png" for f in F]
subprocess.run(["ffmpeg", "-y", "-loglevel", "error"] + sum([["-i", p] for p in P], []) + ["-filter_complex", "".join(f"[{i}:v]" for i in range(len(P))) + f"xstack=inputs={len(P)}:fill=black:layout=" + "|".join(f"{(i%2)*606}_{(i//2)*270}" for i in range(len(P))), "-frames:v", "1", "/content/sheet.jpg"])
display(Image("/content/sheet.jpg"))
