"""Batch VieNeu-TTS dubbing runner for Chapter 06 Part 1 (10 videos)."""
import sys
from pathlib import Path

REELS_DIR = Path(__file__).resolve().parent
REPO_ROOT = REELS_DIR.parent.parent
sys.path.insert(0, str(REELS_DIR))

from vieneu import Vieneu
import vieneu_vo
from vo_scripts_ch06_p1 import VO_SCRIPTS

JOBS = [
    ("gd-step-sizes_vi.mp4", 600),
    ("opt-0600-gradient-descent-overview.mp4", 6000),
    ("opt-0615-hessian-approximation.mp4", 6015),
    ("opt-0616-hessian-exercises.mp4", 6016),
    ("opt-0620-choose-step-sizes.mp4", 6020),
    ("opt-0630-convergence-analysis.mp4", 6030),
    ("opt-0631-quadratic-upper-bound.mp4", 6031),
    ("opt-0632-convergence-proof.mp4", 6032),
    ("opt-0633-backtracking-convergence.mp4", 6033),
    ("opt-0634-strong-convexity-conv.mp4", 6034),
]


def main():
    args = sys.argv[1:]
    start = int(args[0]) if len(args) >= 1 else 0
    end = int(args[1]) if len(args) >= 2 else len(JOBS)
    selected = JOBS[start:end]

    print(f"Loading VieNeu-TTS once for {len(selected)} videos [{start}:{end}]...")
    tts = Vieneu()

    results = []
    for mp4_name, seed in selected:
        video_path = REPO_ROOT / "public" / "videos" / "reels" / mp4_name
        segments = VO_SCRIPTS[mp4_name]
        print(f"\n=== Dubbing {mp4_name} (seed={seed}, {len(segments)} segments) ===")
        dur, sz_mb = vieneu_vo.dub_video(
            video_path=video_path,
            segments=segments,
            seed=seed,
            voice="Hải Đăng",
            tts=tts,
            work_dir=None,
            keep_music=True,
        )
        results.append((mp4_name, seed, dur, sz_mb))

    print("\n=== SUMMARY ===")
    for mp4_name, seed, dur, sz_mb in results:
        print(f"{mp4_name} | seed={seed} | {dur:.2f}s | {sz_mb:.2f} MiB")


if __name__ == "__main__":
    main()
