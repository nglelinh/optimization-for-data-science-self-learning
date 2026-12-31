"""Sequential VieNeu-TTS dubbing runner for all 8 remaining Chapter 03 Part 2 videos.

Usage:
    python3 run_dub_ch03_p2.py          # dubs all 8 videos
    python3 run_dub_ch03_p2.py 0 4      # dubs slice [0:4]
"""
import sys
from pathlib import Path
from vieneu import Vieneu
import vieneu_vo
from vo_scripts_ch03_p2 import VO_SCRIPTS

REELS_DIR = Path(__file__).resolve().parents[2] / "public" / "videos" / "reels"

JOBS = [
    ("opt-0343-differentiable-quasiconvex.mp4", 3043),
    ("opt-0344-preserve-quasiconvexity.mp4", 3044),
    ("opt-0350-log-concave-convex.mp4", 3050),
    ("opt-0360-convexity-generalized-ineq.mp4", 3060),
    ("opt-0370-euclidean-norm-convexity.mp4", 3070),
    ("opt-0380-convex-functions-applications.mp4", 3080),
    ("opt-0390-convex-functions-quiz.mp4", 3090),
    ("opt-0395-convex-functions-exercises.mp4", 3095),
]


def main():
    start_idx = int(sys.argv[1]) if len(sys.argv) > 1 else 0
    end_idx = int(sys.argv[2]) if len(sys.argv) > 2 else len(JOBS)
    selected = JOBS[start_idx:end_idx]

    print(f"Loading VieNeu-TTS once for {len(selected)} videos...")
    tts = Vieneu()
    results = []
    for fname, seed in selected:
        vpath = REELS_DIR / fname
        segments = VO_SCRIPTS[fname]
        print(f"\n=== Dubbing {fname} (seed={seed}, {len(segments)} segments) ===")
        dur, sz_mb = vieneu_vo.dub_video(
            vpath,
            segments,
            seed=seed,
            voice=vieneu_vo.VOICE_DEFAULT,
            tts=tts,
            work_dir=None,
            keep_music=True,
        )
        results.append((fname, dur, sz_mb))

    print("\n=== SUMMARY ===")
    for fname, dur, sz_mb in results:
        print(f"{fname}: {dur:.2f}s | {sz_mb:.2f} MiB")


if __name__ == "__main__":
    main()
