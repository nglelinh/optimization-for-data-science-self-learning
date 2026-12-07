"""Sequential VieNeu-TTS dubbing runner for Chapter 02 Part 1 (9 videos).

Usage:
    python3 manim/reels/run_dub_ch02_p1.py           # dub all 9
    python3 manim/reels/run_dub_ch02_p1.py 0 3       # slice [0:3]
    python3 manim/reels/run_dub_ch02_p1.py 4         # single index 4
"""
import sys
from pathlib import Path

REELS_DIR = Path(__file__).resolve().parent
REPO_ROOT = REELS_DIR.parent.parent
sys.path.insert(0, str(REELS_DIR))

from vieneu import Vieneu
import vieneu_vo
from vo_scripts_ch02_p1 import VO_SCRIPTS

JOBS = [
    ("convex-sets-hulls_vi.mp4", 200),
    ("opt-0200-convex-sets-overview.mp4", 2000),
    ("opt-0210-affine-and-convex.mp4", 2010),
    ("opt-0211-line-segment-ray.mp4", 2011),
    ("opt-0212-affine-set.mp4", 2012),
    ("opt-0214-convex-cone.mp4", 2014),
    ("opt-0215-hyperplane-halfspace.mp4", 2015),
    ("opt-0220-important-examples.mp4", 2020),
    ("opt-0221-convex-sets-examples.mp4", 2021),
]


def main():
    args = sys.argv[1:]
    if len(args) == 0:
        selected = JOBS
    elif len(args) == 1:
        idx = int(args[0])
        selected = [JOBS[idx]]
    else:
        start, end = int(args[0]), int(args[1])
        selected = JOBS[start:end]

    print(f"Loading Vieneu() once for {len(selected)} video(s)...")
    tts = Vieneu()
    results = []
    for fname, seed in selected:
        vpath = REPO_ROOT / "public" / "videos" / "reels" / fname
        print(f"\n=== Dubbing {fname} (seed={seed}) ===")
        dur, sz_mb = vieneu_vo.dub_video(
            vpath,
            VO_SCRIPTS[fname],
            seed=seed,
            voice="Hải Đăng",
            tts=tts,
            keep_music=True,
        )
        results.append((fname, dur, sz_mb))

    print("\n=== SUMMARY ===")
    for fname, dur, sz_mb in results:
        print(f"  {fname}: {dur:.2f}s | {sz_mb:.2f} MiB")


if __name__ == "__main__":
    main()
