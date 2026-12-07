import os
import shutil

# Entry program for the make.fun bounty
# "Astral Age Sprint: One Minute of Star Magic".
# The video (video.mp4) was made before entry by make_video.py in this
# repository. This program hands in the sheet of its stills, keyframes.jpg,
# exactly as the competition requires.
out = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.png")
shutil.copyfile(
    os.path.join(os.path.dirname(os.path.abspath(__file__)), "keyframes.jpg"),
    out,
)
print(out)
