"""Sequential VieNeu-TTS dubbing runner for all 8 Chapter 01 Manim reels."""
import shutil
import sys
from pathlib import Path

from vieneu import Vieneu
import vieneu_vo

REPO_ROOT = Path(__file__).resolve().parents[2]
REELS_DIR = REPO_ROOT / "public" / "videos" / "reels"
WORK_BASE = Path("/working_dir/c_0219d39f741bdcfc/tmp_vo")

from vo_scripts_ch01 import VO_SCRIPTS

JOBS = [
    ("convex-vs-nonconvex_vi.mp4", 108),
    ("opt-0100-intro-optimization.mp4", 1100),
    ("opt-0101-optimization-problems.mp4", 1101),
    ("opt-0103-goals-topics.mp4", 1103),
    ("opt-0104-convex-history.mp4", 1104),
    ("opt-0105-applications-recent.mp4", 1105),
    ("opt-0106-quiz-review.mp4", 1106),
    ("opt-0107-practical-exercises.mp4", 1107),
]


def main():
    args = sys.argv[1:]
    if len(args) == 1:
        start_idx = int(args[0])
        end_idx = start_idx + 1
    elif len(args) >= 2:
        start_idx = int(args[0])
        end_idx = int(args[1])
    else:
        start_idx = 0
        end_idx = len(JOBS)

    selected = JOBS[start_idx:end_idx]
    print(f"Loading Vieneu() once for {len(selected)} video(s)...")
    tts = Vieneu()

    results = []
    for idx, (fname, seed) in enumerate(selected, start=start_idx):
        vpath = REELS_DIR / fname
        segments = VO_SCRIPTS[fname]
        wdir = WORK_BASE / vpath.stem
        print(f"\n[{idx}] Dubbing {fname} (seed={seed}, {len(segments)} segments)...")
        dur, sz_mb = vieneu_vo.dub_video(
            video_path=vpath,
            segments=segments,
            seed=seed,
            voice=vieneu_vo.VOICE_DEFAULT,
            tts=tts,
            work_dir=wdir,
            keep_music=True,
        )
        shutil.rmtree(wdir, ignore_errors=True)
        results.append((fname, dur, sz_mb))

    print("\n=== SUMMARY ===")
    for fname, dur, sz_mb in results:
        print(f"  {fname}: {dur:.2f}s, {sz_mb:.2f} MiB")


if __name__ == "__main__":
    main()
