"""allow_from_shots.py - frames around every shot change of a story, for smooth_camera.py --allow.
py -3 -I tools/allow_from_shots.py <story_dir> [pad=4]
Reads every E.shot(f0, f1, ...) in <story_dir>/v2_s*.py; shot changes are where the Bu To Mo transitions
(whip-pan, whip-zoom, match-cut, dolly-zoom, speed-ramp) live, so the camera test must not count them as shakes."""
import sys, os, re, glob
d = sys.argv[1]; pad = int(sys.argv[2]) if len(sys.argv) > 2 else 4
starts = set()
for p in glob.glob(os.path.join(d, "v2_s*.py")):
    for m in re.finditer(r"E\.shot\(\s*(\d+)\s*,\s*(\d+)", open(p, encoding="utf-8").read()):
        starts.add(int(m.group(1)))
starts = sorted(s for s in starts if s > 1)
print(",".join("%d-%d" % (s - pad, s + pad) for s in starts))
