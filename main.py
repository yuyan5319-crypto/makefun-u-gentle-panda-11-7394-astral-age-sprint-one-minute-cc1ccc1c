import os
import shutil

# Entry program for the make.fun bounty
# "Astral Age Sprint: One Minute of Star Magic".
# The video (video.mp4) was made before entry by make_video.py in this
# repository. This program hands in the sheet of its stills, keyframes.jpg,
# exactly as the competition requires.
out = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.png")
src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "keyframes.jpg")
# Self-check: the stills sheet must exist and be non-empty before handing in.
if not os.path.isfile(src) or os.path.getsize(src) == 0:
    raise SystemExit("missing or empty keyframes.jpg: " + src)
shutil.copyfile(src, out)
# Self-check: the handed-in file must exist and be non-empty after copying.
if not os.path.isfile(out) or os.path.getsize(out) == 0:
    raise SystemExit("copy produced a missing or empty output: " + out)
print(out, os.path.getsize(out), "bytes")
