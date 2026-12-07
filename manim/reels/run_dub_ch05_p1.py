"""Sequential VieNeu-TTS dubbing runner for 8 Chapter 05 Part 1 reels."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from vieneu import Vieneu
import vieneu_vo
from vo_scripts_ch05_p1 import VO_SCRIPTS

JOBS = [
    ("simplex-pivots_vi.mp4", 500),
    ("opt-0500-canonical-problems.mp4", 5000),
    ("opt-0501-linear-programming.mp4", 5001),
    ("opt-0502-quadratic-programming.mp4", 5002),
    ("opt-0521-least-squares.mp4", 5021),
    ("opt-0522-geometric-programming.mp4", 5022),
    ("opt-0523-linear-regression-stat.mp4", 5023),
    ("opt-0524-logistic-regression.mp4", 5024),
]


def main():
    repo_root = Path(__file__).resolve().parents[2]
    reels_dir = repo_root / "public" / "videos" / "reels"

    args = sys.argv[1:]
    if len(args) == 1:
        start_idx = int(args[0])
        end_idx = len(JOBS)
    elif len(args) >= 2:
        start_idx = int(args[0])
        end_idx = int(args[1])
    else:
        start_idx = 0
        end_idx = len(JOBS)

    selected = JOBS[start_idx:end_idx]
    print(f"Loading VieNeu-TTS once for {len(selected)} video(s)...")
    tts = Vieneu()

    results = []
    for fname, seed in selected:
        vpath = reels_dir / fname
        print(f"\n=== Dubbing {fname} (seed={seed}) ===")
        dur, sz_mb = vieneu_vo.dub_video(
            video_path=vpath,
            segments=VO_SCRIPTS[fname],
            seed=seed,
            voice=vieneu_vo.VOICE_DEFAULT,
            tts=tts,
            work_dir=None,
            keep_music=True,
        )
        results.append((fname, dur, sz_mb))

    print("\n=== SUMMARY ===")
    for fname, dur, sz_mb in results:
        print(f"{fname}: {dur:.2f}s, {sz_mb:.2f} MiB")


if __name__ == "__main__":
    main()
