# Face Granth 3D engine

Characters (rig.js, LK): `host` (main girl), `dadi`, `a` and `b` (other skin tones). Voice: Supertonic F1, chosen by Himanshu on 31 Dec 2026 (voice.py).

Reel 1 (haldi): fg1.js holds the scenes, fg1.py the timings, captions and shader changes (it writes eng3.js, story_f1.html, ts.json), f1.ogg the voice.

Build, with everything in /home/claude/v/h and tools/scripts.py in /home/claude/v/w:

    python3 fg1.py > f.log          # do not pipe into head, it stops the build
    python3 snd.py story_f1         # voice + music + effects
    export NODE_PATH=$(npm root -g) RS=.5; node r3.js story_f1 still 1 5 10     # test frames
    export RS=.9 FPS=24; node r3.js story_f1 go 0 2 & node r3.js story_f1 go 1 2 # full render, about 15 minutes
    bash join.sh story_f1 out.mp4

New voice timings: put them in P in fg1.py; the scenes in fg1.js stay on the OP times and are stretched to fit.
