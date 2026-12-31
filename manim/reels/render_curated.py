"""Render + mux ambient piano-pad AAC + build contact sheet for curated Opt reels."""
import os, sys, json, subprocess, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ambient_bg import make_ambient_wav

def get_duration(path):
    out = subprocess.check_output([
        'ffprobe', '-v', 'error', '-show_entries', 'format=duration',
        '-of', 'default=noprint_wrappers=1:nokey=1', path
    ]).decode().strip()
    return float(out)

def render_scene(py_file, scene_cls, out_mp4, seed=42):
    os.makedirs(os.path.dirname(out_mp4), exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=f"manim_{scene_cls}_") as tmp:
        subprocess.check_call([
            'manim', 'render', '--disable_caching', '-q', 'h',
            '--resolution', '1080,1920', '--fps', '24',
            '--media_dir', tmp, py_file, scene_cls
        ])
        # locate rendered mp4
        raw = None
        for root, _, files in os.walk(tmp):
            for fn in files:
                if fn == f"{scene_cls}.mp4":
                    raw = os.path.join(root, fn)
                    break
        assert raw, f"Rendered mp4 not found for {scene_cls}"
        dur = get_duration(raw)
        wav = os.path.join(tmp, 'ambient.wav')
        make_ambient_wav(wav, dur + 0.5, sr=44100, seed=seed)
        subprocess.check_call([
            'ffmpeg', '-y', '-v', 'error',
            '-i', raw, '-i', wav,
            '-c:v', 'libx264', '-preset', 'fast', '-crf', '22',
            '-pix_fmt', 'yuv420p', '-movflags', '+faststart',
            '-c:a', 'aac', '-b:a', '128k', '-filter:a', 'volume=-10dB',
            '-shortest', out_mp4
        ])
        final_dur = get_duration(out_mp4)
        print(f"OK {out_mp4} | {final_dur:.1f}s | {os.path.getsize(out_mp4)//1024}KB")
        return final_dur

def make_contact_sheet(mp4_list, out_png):
    from PIL import Image, ImageDraw
    thumbs = []
    with tempfile.TemporaryDirectory(prefix="cs_") as tmp:
        for mp4 in mp4_list:
            dur = get_duration(mp4)
            row = []
            for frac in (0.18, 0.50, 0.85):
                t = max(0.2, dur * frac)
                jpg = os.path.join(tmp, f"{os.path.basename(mp4)}_{int(frac*100)}.jpg")
                subprocess.check_call([
                    'ffmpeg', '-y', '-v', 'error', '-ss', f"{t:.2f}",
                    '-i', mp4, '-frames:v', '1', '-q:v', '3', jpg
                ])
                im = Image.open(jpg).resize((270, 480))
                row.append(im)
            thumbs.append((os.path.basename(mp4), row))
    W, H = 270 * 3, 480 * len(thumbs)
    sheet = Image.new('RGB', (W, H), (10, 12, 18))
    draw = ImageDraw.Draw(sheet)
    for r, (name, row) in enumerate(thumbs):
        for c, im in enumerate(row):
            sheet.paste(im, (c * 270, r * 480))
        draw.text((8, r * 480 + 6), name, fill=(255, 220, 120))
    sheet.save(out_png)
    print(f"Contact sheet saved: {out_png} ({W}x{H})")

if __name__ == '__main__':
    spec = json.loads(sys.argv[1])
    py_file = spec['py']
    out_png = spec['sheet']
    mp4s = []
    durations = {}
    for i, (cls, out_mp4) in enumerate(spec['items']):
        durations[os.path.basename(out_mp4)] = render_scene(py_file, cls, out_mp4, seed=42 + i)
        mp4s.append(out_mp4)
    make_contact_sheet(mp4s, out_png)
    print("DURATIONS:", json.dumps(durations))
