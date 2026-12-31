"""Dub the 14 remaining silent videos from vo_scripts_batch2.py and vo_scripts_batch3.py using VieNeu-TTS."""
import sys
from pathlib import Path
from vieneu import Vieneu
import vieneu_vo
import vo_scripts_batch2 as b2
import vo_scripts_batch3 as b3

TARGETS = [
    ("b2", "newton-decrement", 710),
    ("b2", "l-bfgs", 803),
    ("b2", "admm-general", 806),
    ("b2", "autodiff-forward-reverse", 810),
    ("b2", "pl-condition", 811),
    ("b2", "fedavg-drift", 812),
    ("b3", "admm-lasso", 805),
    ("b3", "bfgs-vs-gd", 802),
    ("b3", "dual-decomposition", 804),
    ("b3", "gomory-cut", 809),
    ("b3", "kkt-normals", 708),
    ("b3", "primal-dual-ipm", 712),
    ("b3", "newton-parabola", 709),
    ("b3", "branch-bound", 808),
]


def build_segments(mod, key, vid_dur):
    stages = mod.TIMING[key]["stages"]
    lines = mod.REELS[key][2]
    segs = []
    for idx, (k, offset, text) in enumerate(lines):
        t_start = stages[k - 1] + offset
        t_max = stages[k] - 0.4 if k < len(stages) else vid_dur - 0.4
        segs.append((f"s{idx + 1}", t_start, t_max, text))
    return segs


def main():
    args = sys.argv[1:]
    if len(args) == 2:
        items = TARGETS[int(args[0]):int(args[1])]
    elif len(args) == 1:
        items = [TARGETS[int(args[0])]]
    else:
        items = TARGETS

    tts = Vieneu()
    for src, key, seed in items:
        mod = b2 if src == "b2" else b3
        mp4 = Path(f"../../public/videos/reels/{key}_vi.mp4")
        vid_dur = vieneu_vo.probe_duration(mp4)
        segs = build_segments(mod, key, vid_dur)
        print(f"\n=== Dubbing {mp4.name} (seed={seed}, {len(segs)} segments, dur={vid_dur:.2f}s) ===")
        vieneu_vo.dub_video(mp4, segs, seed=seed, tts=tts, work_dir=None, keep_music=True)


if __name__ == "__main__":
    main()
