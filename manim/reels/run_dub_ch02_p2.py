"""Sequential VieNeu-TTS dubbing runner for all 10 Chapter 02 Part 2 reels."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from vieneu import Vieneu
import vieneu_vo
from vo_scripts_ch02_p2 import VO_SCRIPTS

JOBS = [
    ("opt-0222-convex-cone-examples.mp4", 2022),
    ("opt-0230-preserve-convexity.mp4", 2030),
    ("opt-0240-generalized-inequalities.mp4", 2040),
    ("opt-0250-separating-supporting-hyperplanes.mp4", 2050),
    ("opt-0260-dual-cones-overview.mp4", 2060),
    ("opt-0261-dual-cones.mp4", 2061),
    ("opt-0262-dual-generalized-inequalities.mp4", 2062),
    ("opt-0270-convex-sets-applications.mp4", 2070),
    ("opt-0280-convex-sets-quiz.mp4", 2080),
    ("opt-0290-convex-sets-exercises.mp4", 2090),
]


def main():
    repo_root = Path(__file__).resolve().parents[2]
    reels_dir = repo_root / "public" / "videos" / "reels"

    args = sys.argv[1:]
    if len(args) == 1:
        start = int(args[0])
        selected = JOBS[start:]
    elif len(args) >= 2:
        start, end = int(args[0]), int(args[1])
        selected = JOBS[start:end]
    else:
        selected = JOBS

    print(f"Loading VieNeu-TTS once for {len(selected)} video(s)...")
    tts = Vieneu()

    results = []
    for mp4_name, seed in selected:
        video_path = reels_dir / mp4_name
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

    print("\n=== Summary ===")
    for mp4_name, seed, dur, sz_mb in results:
        print(f"{mp4_name} | seed={seed} | dur={dur:.2f}s | size={sz_mb:.2f} MiB")


if __name__ == "__main__":
    main()
