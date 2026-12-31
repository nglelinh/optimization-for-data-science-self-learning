"""Batch VieNeu-TTS dubbing runner for Chapter 05 Part 2 (05-03 through 05-10)."""
import sys
from pathlib import Path

REELS_DIR = Path(__file__).resolve().parent
REPO_ROOT = REELS_DIR.parent.parent
sys.path.insert(0, str(REELS_DIR))

from vieneu import Vieneu
import vieneu_vo
from vo_scripts_ch05_p2 import VO_SCRIPTS

JOBS = [
    ("opt-0503-qcqp.mp4", 5003),
    ("opt-0504-socp.mp4", 5004),
    ("opt-0505-sdp.mp4", 5005),
    ("opt-0506-conic-programming.mp4", 5006),
    ("opt-0507-dcp-cvxpy.mp4", 5007),
    ("opt-0508-canonical-applications.mp4", 5008),
    ("opt-0509-canonical-quiz.mp4", 5009),
    ("opt-0510-canonical-exercises.mp4", 5010),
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
