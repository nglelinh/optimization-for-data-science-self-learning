"""Sequential VieNeu-TTS dubbing runner for 9 Chapter 00 Part 2 reels."""
import shutil
import subprocess
import sys
from pathlib import Path

from vieneu import Vieneu
import vieneu_vo
from vo_scripts_ch00_p2 import VO_SCRIPTS

REPO_ROOT = Path(__file__).resolve().parents[2]
REELS_DIR = REPO_ROOT / "public" / "videos" / "reels"
WORK_BASE = Path("/working_dir/c_eedfd552a810fa25/artifacts/vo_work")

JOBS = [
    ("opt-0030-real-analysis-overview.mp4", 130),
    ("opt-0031-set-theory.mp4", 131),
    ("opt-0032-real-topology.mp4", 132),
    ("opt-0040-prob-stats-overview.mp4", 140),
    ("opt-0041-probability-basics.mp4", 141),
    ("opt-0042-probability-distributions.mp4", 142),
    ("opt-0043-likelihood-mle.mp4", 143),
    ("opt-0050-foundations-applications.mp4", 150),
    ("opt-0060-chapter00-synthesis.mp4", 160),
]


def main():
    start_idx = int(sys.argv[1]) if len(sys.argv) > 1 else 0
    end_idx = int(sys.argv[2]) if len(sys.argv) > 2 else len(JOBS)
    selected = JOBS[start_idx:end_idx]

    print(f"Loading Vieneu() once for jobs [{start_idx}:{end_idx}]...")
    tts = Vieneu()
    results = []

    for fname, seed in selected:
        vpath = REELS_DIR / fname
        segments = VO_SCRIPTS[fname]
        wdir = WORK_BASE / vpath.stem
        wdir.mkdir(parents=True, exist_ok=True)
        print(f"\n=== Dubbing {fname} (seed={seed}) ===")
        sys.stdout.flush()
        try:
            dur, sz_mb = vieneu_vo.dub_video(
                video_path=vpath,
                segments=segments,
                seed=seed,
                voice="Hải Đăng",
                tts=tts,
                work_dir=wdir,
                keep_music=True,
            )
        finally:
            shutil.rmtree(wdir, ignore_errors=True)
        codec = subprocess.check_output(
            [
                "ffprobe", "-v", "error", "-select_streams", "a:0",
                "-show_entries", "stream=codec_name", "-of", "csv=p=0", str(vpath),
            ],
            text=True,
        ).strip()
        assert codec == "aac", f"Expected aac audio in {fname}, got {codec!r}"
        assert dur >= 180.0, f"Duration < 180s in {fname}: {dur:.2f}s"
        assert sz_mb < 25.0, f"Size >= 25 MiB in {fname}: {sz_mb:.2f} MiB"
        results.append((fname, seed, dur, sz_mb, codec))

    print("\n=== BATCH VERIFICATION SUMMARY ===")
    for fname, seed, dur, sz_mb, codec in results:
        print(f"{fname:40s} | seed={seed} | {dur:6.2f}s | {sz_mb:5.2f} MiB | audio={codec}")


if __name__ == "__main__":
    main()
