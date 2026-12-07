#!/usr/bin/env python3
"""Build the Astral Age pilot video from 8 AI-generated scene stills.

Each scene is an original image made for this entry (see scenes/ and the
prompts in README.md). The video is 57 seconds of vertical 1080x1920,
30 fps: eight 8-second shots with a slow zoom, joined by 1-second
crossfades, over an original synthesised synth-pad soundtrack.

Run:  python3 make_video.py   (needs ffmpeg on PATH)
Writes: video.mp4 in this directory.
"""
import subprocess
import sys
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SCENES = [
    "media-generation-scene1-opening-0-207176e8-2d58-4cb2-bc52-cdf680de3650.png",
    "media-generation-scene2-crystals-0-226dd150-d856-4d2f-8fb3-6cf8036262cd.png",
    "media-generation-scene3-sigil-0-0b6b49b0-e125-44a7-8f4c-42fea2f2621c.png",
    "media-generation-scene4-portal-0-263d4b16-b902-478a-adfb-b23073c489a3.png",
    "media-generation-scene5-islands-0-122867d8-8bfd-4cea-84e2-7dbdf719f78c.png",
    "media-generation-scene6-whale-0-92b7e3fa-3343-478e-ad86-64c48820783e.png",
    "media-generation-scene7-starheart-0-398350fe-687d-4293-ac1f-0e34a13f72d2.png",
    "media-generation-scene8-finale-0-9b90eac4-ec08-4a1a-ba47-935c2dadc332.png",
]
CLIP_SEC = 8          # seconds per shot
FADE_SEC = 1          # crossfade between shots
FPS = 30
FRAMES = CLIP_SEC * FPS
TOTAL_SEC = CLIP_SEC * len(SCENES) - FADE_SEC * (len(SCENES) - 1)  # 57
TRANSITIONS = ["fade", "dissolve", "fade", "dissolve", "fade", "dissolve", "fade"]


def run(cmd, label):
    print(f"[{label}]", " ".join(cmd[:6]), "...", flush=True)
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        print(r.stdout[-2000:])
        print(r.stderr[-4000:], file=sys.stderr)
        sys.exit(f"{label} failed (exit {r.returncode})")


def build_video():
    inputs = []
    filters = []
    for i, name in enumerate(SCENES):
        inputs += ["-loop", "1", "-i", os.path.join(HERE, "scenes", name)]
        # Alternate slow zoom-in / zoom-out so every shot drifts.
        if i % 2 == 0:
            zoom = f"1+0.12*on/{FRAMES - 1}"
        else:
            zoom = f"1.12-0.12*on/{FRAMES - 1}"
        filters.append(
            f"[{i}:v]scale=1296:2304,"
            f"zoompan=z='{zoom}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)'"
            f":d={FRAMES}:s=1080x1920:fps={FPS},format=yuv420p,setsar=1[v{i}]"
        )
    prev = "v0"
    for j, trans in enumerate(TRANSITIONS):
        offset = CLIP_SEC * (j + 1) - FADE_SEC * (j + 1) + FADE_SEC * j
        # offsets: 7, 14, 21, 28, 35, 42, 49
        offset = CLIP_SEC * (j + 1) - FADE_SEC * (j + 1)
        out = f"x{j + 1}" if j < len(TRANSITIONS) - 1 else "vout"
        filters.append(
            f"[{prev}][v{j + 1}]xfade=transition={trans}"
            f":duration={FADE_SEC}:offset={offset}[{out}]"
        )
        prev = out
    cmd = (
        ["ffmpeg", "-v", "error", "-y"]
        + inputs
        + ["-filter_complex", ";".join(filters),
           "-map", "[vout]", "-t", str(TOTAL_SEC),
           "-c:v", "libx264", "-preset", "medium", "-crf", "20",
           "-pix_fmt", "yuv420p", "-movflags", "+faststart",
           os.path.join(HERE, "video_nosound.mp4")]
    )
    run(cmd, "video")


def build_pad(freqs, out_wav):
    """One chord of detuned sines with slow tremolo, chorus and echo."""
    inputs, parts = [], []
    for k, f in enumerate(freqs):
        inputs += ["-f", "lavfi", "-i",
                   f"sine=frequency={f}:sample_rate=44100:duration={TOTAL_SEC / 2}"]
        parts.append(
            f"[{k}:a]volume=0.10,tremolo=f={0.10 + 0.03 * k}:d=0.6[a{k}]"
        )
    mix = "".join(f"[a{k}]" for k in range(len(freqs)))
    parts.append(
        f"{mix}amix=inputs={len(freqs)},"
        "chorus=0.7:0.9:55:0.4:0.25:2,"
        "aecho=0.8:0.7:60:0.3,"
        "lowpass=f=1400[aout]"
    )
    cmd = (["ffmpeg", "-v", "error", "-y"] + inputs
           + ["-filter_complex", ";".join(parts),
              "-map", "[aout]", out_wav])
    run(cmd, f"pad {out_wav}")


def build_audio():
    # Chord 1 (0-28.5s): A minor add9. Chord 2 (28.5-57s): F major 7.
    build_pad([110.00, 130.81, 164.81, 196.00, 246.94],
              os.path.join(HERE, "pad1.wav"))
    build_pad([87.31, 110.00, 130.81, 164.81, 196.00],
              os.path.join(HERE, "pad2.wav"))
    cmd = ["ffmpeg", "-v", "error", "-y",
           "-i", os.path.join(HERE, "pad1.wav"),
           "-i", os.path.join(HERE, "pad2.wav"),
           "-filter_complex",
           "[0:a][1:a]concat=n=2:v=0:a=1,"
           "afade=t=in:st=0:d=3,afade=t=out:st=53:d=4[a]",
           "-map", "[a]", os.path.join(HERE, "audio.wav")]
    run(cmd, "audio")


def mux():
    cmd = ["ffmpeg", "-v", "error", "-y",
           "-i", os.path.join(HERE, "video_nosound.mp4"),
           "-i", os.path.join(HERE, "audio.wav"),
           "-map", "0:v", "-map", "1:a",
           "-c:v", "copy", "-c:a", "aac", "-b:a", "128k",
           "-movflags", "+faststart",
           os.path.join(HERE, "video.mp4")]
    run(cmd, "mux")
    for f in ("video_nosound.mp4", "pad1.wav", "pad2.wav", "audio.wav"):
        os.remove(os.path.join(HERE, f))


if __name__ == "__main__":
    if not os.path.exists(os.path.join(HERE, "video_nosound.mp4")):
        build_video()
    else:
        print("video_nosound.mp4 exists, skipping video build")
    build_audio()
    mux()
    print(f"done: video.mp4 ({TOTAL_SEC}s, 1080x1920, 30fps)")
