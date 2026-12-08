"""Sequential VieNeu-TTS dubbing runner for the final 12 silent videos."""
import sys
from pathlib import Path
from vieneu import Vieneu
import vieneu_vo
from vo_scripts_final12 import VO_SCRIPTS

ITEMS = [
    ("subgradient-fan_vi.mp4", 701),
    ("prox-shrink_vi.mp4", 702),
    ("polyak-step_vi.mp4", 703),
    ("frank-wolfe_vi.mp4", 704),
    ("matrix-game_vi.mp4", 705),
    ("dual-lower-bound_vi.mp4", 706),
    ("lasso-dual_vi.mp4", 707),
    ("central-path_vi.mp4", 711),
    ("prox-newton_vi.mp4", 801),
    ("coordinate-descent_vi.mp4", 807),
    ("gradient-ascent-mountain-3d.mp4", 813),
    ("gradient-steepest-ascent.mp4", 814),
]


def main():
    args = sys.argv[1:]
    if len(args) == 2:
        items = ITEMS[int(args[0]):int(args[1])]
    elif len(args) == 1:
        items = [ITEMS[int(args[0])]]
    else:
        items = ITEMS

    tts = Vieneu()
    for fn, seed in items:
        mp4 = Path(f"../../public/videos/reels/{fn}")
        print(f"\n=== Dubbing {fn} (seed={seed}) ===")
        vieneu_vo.dub_video(mp4, VO_SCRIPTS[fn], seed=seed, tts=tts, work_dir=None, keep_music=True)


if __name__ == "__main__":
    main()
