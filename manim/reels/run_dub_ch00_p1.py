"""Sequential VieNeu-TTS dubbing runner for 9 Chapter 00 (Part 1) reels."""
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from vieneu import Vieneu
import vieneu_vo
from vo_scripts_ch00_p1 import VO_SCRIPTS

REPO_ROOT = Path(__file__).resolve().parents[2]
REELS_DIR = REPO_ROOT / "public" / "videos" / "reels"

JOBS = [
    ("opt-0000-chapter00-roadmap.mp4", 100),
    ("opt-0001-continuity-lipschitz.mp4", 101),
    ("opt-0002-multivar-hessian.mp4", 102),
    ("opt-0004-taylor-newton.mp4", 104),
    ("opt-0010-calculus-overview.mp4", 110),
    ("opt-0020-linalg-overview.mp4", 120),
    ("opt-0021-vectors-norms.mp4", 201),
    ("opt-0022-matrices-transforms.mp4", 202),
    ("opt-0023-eigen-conditioning.mp4", 203),
]


def main():
    if len(sys.argv) > 1:
        indices = [int(a) for a in sys.argv[1:]]
        selected = [(i, JOBS[i - 1]) for i in indices]
    else:
        selected = list(enumerate(JOBS, start=1))

    print("Loading VieNeu-TTS model once...", flush=True)
    tts = Vieneu()
    print(f"Model loaded. Starting sequential dubbing of {len(selected)} video(s)...", flush=True)

    results = []
    for idx, (fname, seed) in selected:
        vp = REELS_DIR / fname
        segs = VO_SCRIPTS[fname]
        print(f"\n[{idx}/9] Dubbing {fname} (seed={seed}, {len(segs)} segments)...", flush=True)
        dur, sz_mb = vieneu_vo.dub_video(
            vp,
            segs,
            seed=seed,
            voice="Hải Đăng",
            tts=tts,
            keep_music=True,
        )
        codec = subprocess.check_output(
            ["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=codec_name", "-of", "csv=p=0", str(vp)],
            text=True,
        ).strip()
        assert codec == "aac", f"Expected aac audio in {fname}, got {codec!r}"
        assert dur >= 180.0, f"Duration < 180s in {fname}: {dur}"
        assert sz_mb < 25.0, f"Size >= 25 MiB in {fname}: {sz_mb}"
        results.append((fname, seed, dur, sz_mb, codec))

    print("\n=== SUMMARY ===", flush=True)
    for fname, seed, dur, sz_mb, codec in results:
        print(f"{fname} | seed={seed} | dur={dur:.2f}s | size={sz_mb:.2f} MiB | audio={codec}")


if __name__ == "__main__":
    main()
