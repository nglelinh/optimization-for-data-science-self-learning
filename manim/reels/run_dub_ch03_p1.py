"""Sequential VieNeu-TTS dubbing runner for Chapter 03 Part 1 (9 reels)."""
import sys
from pathlib import Path

from vieneu import Vieneu
import vieneu_vo
from vo_scripts_ch03_p1 import VO_SCRIPTS

REEL_DIR = Path(__file__).resolve().resolve().parents[2] / "public" / "videos" / "reels"

JOBS = [
    ("convexity-tests_vi.mp4", 300),
    ("opt-0300-convex-functions-overview.mp4", 3000),
    ("opt-0310-basic-properties.mp4", 3010),
    ("opt-0312-convex-function-examples.mp4", 3012),
    ("opt-0320-operations-preserve-convexity.mp4", 3020),
    ("opt-0330-conjugate-function.mp4", 3030),
    ("opt-0340-quasiconvex-overview.mp4", 3040),
    ("opt-0341-quasiconvex-definition.mp4", 3041),
    ("opt-0342-quasiconvex-properties.mp4", 3042),
]


def main():
    args = sys.argv[1:]
    if len(args) == 2:
        lo, hi = int(args[0]), int(args[1])
        selected = JOBS[lo:hi]
    elif len(args) == 1:
        lo = int(args[0])
        selected = JOBS[lo:]
    else:
        selected = JOBS

    print(f"Loading VieNeu-TTS once for {len(selected)} video(s)...")
    tts = Vieneu()
    results = []
    for fname, seed in selected:
        vpath = REEL_DIR / fname
        segs = VO_SCRIPTS[fname]
        print(f"\n=== Dubbing {fname} (seed={seed}, {len(segs)} segments) ===")
        dur, sz_mb = vieneu_vo.dub_video(
            vpath,
            segs,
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
