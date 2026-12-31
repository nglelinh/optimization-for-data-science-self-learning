"""Sequential VieNeu-TTS dubbing runner for Chapter 04 Part 2 (04-06 through 04-11)."""
import sys
from pathlib import Path

from vieneu import Vieneu
import vieneu_vo
from vo_scripts_ch04_p2 import VO_SCRIPTS

JOBS = [
    ("opt-0406-eliminating-equality.mp4", 4006),
    ("opt-0407-slack-variables.mp4", 4007),
    ("opt-0408-relaxation.mp4", 4008),
    ("opt-0409-convex-opt-applications.mp4", 4009),
    ("opt-0410-convex-opt-quiz.mp4", 4010),
    ("opt-0411-convex-opt-exercises.mp4", 4011),
]


def main():
    repo_root = Path(__file__).resolve().parents[2]
    reels_dir = repo_root / "public" / "videos" / "reels"

    start_idx = int(sys.argv[1]) if len(sys.argv) > 1 else 0
    end_idx = int(sys.argv[2]) if len(sys.argv) > 2 else len(JOBS)
    selected = JOBS[start_idx:end_idx]

    print(f"Loading VieNeu-TTS once for {len(selected)} videos...")
    tts = Vieneu()

    results = []
    for fname, seed in selected:
        mp4_path = reels_dir / fname
        segments = VO_SCRIPTS[fname]
        print(f"\n=== Dubbing {fname} (seed={seed}, {len(segments)} segments) ===")
        dur, sz_mb = vieneu_vo.dub_video(
            mp4_path,
            segments,
            seed=seed,
            voice=vieneu_vo.VOICE_DEFAULT,
            tts=tts,
            work_dir=None,
            keep_music=True,
        )
        results.append((fname, dur, sz_mb))

    print("\n=== Summary ===")
    for fname, dur, sz_mb in results:
        print(f"  {fname}: {dur:.2f}s, {sz_mb:.2f} MiB")


if __name__ == "__main__":
    main()
