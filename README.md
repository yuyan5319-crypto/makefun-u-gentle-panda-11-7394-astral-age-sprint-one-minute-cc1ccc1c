# ASTRAL AGE: One Minute of Star Magic — 8 shots, 1 hooded traveller, 57 seconds

[![make.fun · u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)
[![rank](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/yuyan5319-crypto/makefun-u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/rank.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)
[![reward](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/yuyan5319-crypto/makefun-u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/reward.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)

A 57-second vertical pilot for an 80s New Age space magic fantasy series,
built for the make.fun bounty "Astral Age Sprint: One Minute of Star Magic".
One hooded traveller, one glowing crystal staff, eight shots — from a chrome
crescent moon over a nebula ridge to the heart of a newborn star, and back
to the ridge at dawn.

## The video

- **Format:** vertical MP4, 1080×1920, 30 fps, H.264 + AAC, 57 seconds
- **Shots (8 × 8 s, 1 s crossfades):**
  1. Opening — the traveller on a glowing ridge under a chrome crescent moon, sigil circle lit at their feet
  2. Crystal valley — walking between towering pink and cyan neon crystals
  3. The sigil ignites — staff raised, a golden magic ring bursts into light
  4. The chrome portal — a geometric ring holding a swirling nebula
  5. Floating sky islands — a bridge of light between glowing worlds
  6. The celestial whale — a constellation-marked leviathan swims the nebula
  7. Climax — the traveller at the heart of a newborn star, arms raised
  8. Finale — back on the ridge at dawn, moon and sun in one sky, the traveller looks back at you
- **Sound:** an original synthesised synth-pad score (two chords — A minor
  add9 into F major 7 — detuned sines, tremolo, chorus and echo), made with
  ffmpeg, no samples, no borrowed music.

Everything in the video is original: the traveller, the visuals and the
sound were made for this entry. No real people, no borrowed clips, art,
music, logos or characters from other properties.

## How it was made

1. The 8 scene stills in `scenes/` were generated for this entry with an
   image model, each prompted around the same original character: a hooded
   traveller in a deep violet cloak with a silver crescent clasp, face
   hidden in shadow, carrying a glowing cyan crystal staff.
2. `make_video.py` turns the stills into the video with ffmpeg: each shot
   gets a slow zoom (alternating in/out), 1-second crossfades join them,
   and the synth-pad soundtrack is synthesised and mixed in.
   Run it with `python3 make_video.py` — it writes `video.mp4`.
3. `keyframes.jpg` is the judge's sheet of 8 stills, made from `video.mp4`
   with exactly the commands in the competition rules (ffprobe duration,
   one still at each (i + 0.5) × duration / 8, tiled 4×2).
4. `main.py` (the entry program) copies `keyframes.jpg` to
   `/output/entry.png` and prints that path.

## Watch it

Play `video.mp4` — vertical, sound on. The first shot is the hook: moon,
sigil, traveller, all in the first frame.
