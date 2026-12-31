"""Sequential VieNeu-TTS dubbing runner for Chapter 06 Part 2 (8 videos).

Usage:
    python3 manim/reels/run_dub_ch06_p2.py            # dub all 8 videos
    python3 manim/reels/run_dub_ch06_p2.py 0 4        # dub slice [0:4]
    python3 manim/reels/run_dub_ch06_p2.py 4 8        # dub slice [4:8]
"""
import sys
from pathlib import Path

REELS_DIR = Path(__file__).resolve().parent
REPO_ROOT = REELS_DIR.parent.parent
VIDEO_DIR = REPO_ROOT / "public" / "videos" / "reels"

sys.path.insert(0, str(REELS_DIR))
from vieneu import Vieneu
import vieneu_vo
from vo_scripts_ch06_p2 import VO_SCRIPTS

JOBS = [
    ("opt-0635-conditions-practicalities.mp4", 6035),
    ("opt-0636-can-we-do-better.mp4", 6036),
    ("opt-0640-gradient-boosting.mp4", 6040),
    ("opt-0670-regularization-losses.mp4", 6070),
    ("opt-0680-gd-applications.mp4", 6080),
    ("opt-0690-gd-quiz.mp4", 6090),
    ("opt-0695-review-ch00-06.mp4", 6095),
    ("opt-0699-gd-exercises.mp4", 6099),
]


def main():
    start = int(sys.argv[1]) if len(sys.argv) >= 2 else 0
    end = int(sys.argv[2]) if len(sys.argv) >= 3 else len(JOBS)
    subset = JOBS[start:end]
    print(f"Loading VieNeu-TTS once for {len(subset)} videos [{start}:{end}]...")
    tts = Vieneu()
    results = []
    for fname, seed in subset:
        vpath = VIDEO_DIR / fname
        segments = VO_SCRIPTS[fname]
        print(f"\n=== Dubbing {fname} (seed={seed}, {len(segments)} segments) ===")
        dur, sz_mb = vieneu_vo.dub_video(
            video_path=vpath,
            segments=segments,
            seed=seed,
            voice=vieneu_vo.VOICE_DEFAULT,
            tts=tts,
            work_dir=None,
            keep_music=True,
        )
        results.append((fname, dur, sz_mb))
    print("\n=== SUMMARY ===")
    for fname, dur, sz_mb in results:
        print(f"  {fname}: {dur:.2f}s, {sz_mb:.2f} MiB")


if __name__ == "__main__":
    main()
