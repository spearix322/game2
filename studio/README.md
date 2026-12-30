# Shorts studio

3D animated vibe-coding Shorts (1080x1920, 24 fps, 40-50 s, English), starring Max, a developer, and Claude, a cube robot.

## Pipeline

    export STUDIO_WORK=<scratch dir outside the repo>
    studio/setup.sh
    E=studio/episodes/epNN            # start as a copy of ep01
    $STUDIO_WORK/t/bin/python $E/tts.py       # voices + exact word and phoneme timings (w/tl.json)
    $STUDIO_WORK/t/bin/python $E/screens.py   # monitor frames for the s1..s4 shots
    $STUDIO_WORK/t/bin/python $E/caps.py; $STUDIO_WORK/t/bin/python $E/mix.py
    OUT=$STUDIO_WORK/w/test/ SPP=8 DQ=FAST MB=3 DB=1 $STUDIO_WORK/b/bin/python $E/scene.py 50,300,700
    studio/render.sh $E                       # background, about 75 min on 4 cores
    studio/assemble.sh studio/videos/epNN.mp4

## Files in an episode

- `tts.py`: the script, list `L` of (speaker, shot, gap after, text). `shown{spoken}` sets a pronunciation, `_` is a space. Shots: `max`, `bot`, `two`, `s1`..`s4`; each `sN` appears once.
- `screens.py`: one function per `sN` shot, drawing the monitor at time t. Text must be large.
- `scene.py`: set, characters and `pose(f)`. Gestures, moods and gaze are keyed by LINE INDEX `i` (angry, sup, hap, arm poses, bot hop, yaw, shy): remap them all to the new script.
- `mix.py`: music, effects and ducking. Effect times use line indexes and words: remap them too.
- `caps.py`: karaoke captions. Usually unchanged.

## Rules

- Structure: problem or question (hook in the first 2 seconds), story, numbered solution steps, demonstration, conclusion.
- Verify every fact and command against official documentation before recording. No invented numbers, quotes or results. Simplified screens must not pass for exact tool output.
- Each episode needs its own story, screens, and at least one new prop, set change or gag, so the series is not one repeated template.
- No real people, no copied characters, no copyrighted music. Never show real keys or passwords.
- Before the full render look at test frames from every shot; after it check the finished video (contact sheet, duration, audio level near -14 LUFS).

## Fast 45-second format (episodes 17+)
`fast/` holds the shared code, `episodes/epNN/` only the script (`ep.py`), props, screens and sound cues.
`STUDIO_WORK=<dir with b/ t/ models/ w/win_*.png> fast/fast.sh epNN prep | render | finish <out.mp4>`; a stopped render continues where it was.
