"""Reusable VieNeu-TTS (CPU v3 Turbo) + sidechain-ducked ambient music muxer."""
import os
import shutil
import subprocess
from pathlib import Path
from vieneu import Vieneu
import ambient_bg

VOICE_DEFAULT = "Hải Đăng"


def probe_duration(path):
    out = subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
        text=True,
    ).strip()
    return float(out)


def has_audio_stream(path):
    out = subprocess.check_output(
        ["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=codec_name", "-of", "csv=p=0", str(path)],
        text=True,
    ).strip()
    return bool(out)


def dub_video(
    video_path,
    segments,
    seed=42,
    voice=VOICE_DEFAULT,
    tts=None,
    work_dir=None,
    keep_music=True,
):
    """Synthesize segments with VieNeu-TTS, duck ambient music, and mux in-place.

    segments: list of (sid, start_sec, max_end_sec, text)
    """
    video_path = Path(video_path)
    assert video_path.exists(), f"Missing video: {video_path}"
    vid_dur = probe_duration(video_path)

    if tts is None:
        tts = Vieneu()

    own_work = work_dir is None
    if own_work:
        work = Path(f"/tmp/vo_{video_path.stem}")
    else:
        work = Path(work_dir)
    work.mkdir(parents=True, exist_ok=True)

    try:
        seg_wavs = []
        for idx, (sid, t_start, t_max_end, text) in enumerate(segments):
            raw_wav = str(work / f"{sid}.raw.wav")
            norm_wav = str(work / f"{sid}.wav")
            audio = tts.infer(text, voice=voice)
            tts.save(audio, raw_wav)
            subprocess.check_call([
                "ffmpeg", "-y", "-v", "error", "-i", raw_wav,
                "-af", (
                    "silenceremove=start_periods=1:start_threshold=-45dB,"
                    "areverse,"
                    "silenceremove=start_periods=1:start_threshold=-45dB,"
                    "areverse,"
                    "loudnorm=I=-16:TP=-1.5:LRA=11"
                ),
                "-ar", "48000", "-ac", "1", norm_wav,
            ])
            os.remove(raw_wav)
            dur = probe_duration(norm_wav)
            # Ensure it never overlaps the next segment's start or video end
            hard_cap = vid_dur - 0.3 if idx == len(segments) - 1 else segments[idx + 1][1] - 0.35
            effective_start = t_start
            if effective_start + dur > min(t_max_end + 1.0, hard_cap):
                # Shift start slightly earlier if there's room, otherwise log
                new_start = max(0.3 if idx == 0 else seg_wavs[-1][1] + seg_wavs[-1][2] + 0.4, hard_cap - dur)
                effective_start = min(effective_start, new_start)
            print(f"  [{video_path.name}] {sid}: {effective_start:.2f}s -> {effective_start + dur:.2f}s (dur={dur:.2f}s, max={t_max_end:.1f}s)")
            seg_wavs.append((norm_wav, effective_start, dur))

        vo_m4a = str(work / "vo.m4a")
        inputs = ["-f", "lavfi", "-t", f"{vid_dur:.3f}", "-i", "anullsrc=r=48000:cl=mono"]
        filters = []
        labels = ["[0:a]"]
        for i, (wp, t0, _) in enumerate(seg_wavs, start=1):
            inputs.extend(["-i", wp])
            ms = int(round(max(0.0, t0) * 1000))
            filters.append(f"[{i}:a]adelay={ms}|{ms}[a{i}]")
            labels.append(f"[a{i}]")
        fc = ";".join(filters) + f";{''.join(labels)}amix=inputs={len(labels)}:duration=first:normalize=0[aout]"
        subprocess.check_call([
            "ffmpeg", "-y", "-v", "error", *inputs,
            "-filter_complex", fc, "-map", "[aout]",
            "-c:a", "aac", "-b:a", "128k", vo_m4a,
        ])

        final_audio = vo_m4a
        if keep_music:
            bg_wav = str(work / "bg.wav")
            ambient_bg.make_ambient_wav(bg_wav, vid_dur + 0.5, sr=48000, seed=seed)
            mixed_m4a = str(work / "mixed.m4a")
            subprocess.check_call([
                "ffmpeg", "-y", "-v", "error",
                "-i", bg_wav, "-i", vo_m4a,
                "-filter_complex", (
                    "[0:a]loudnorm=I=-24:TP=-2:LRA=11[bg];"
                    "[1:a]aformat=channel_layouts=stereo,asplit=2[vo_sc][vo_mix];"
                    "[bg][vo_sc]sidechaincompress=threshold=0.02:ratio=6:attack=40:release=400[bg_duck];"
                    "[bg_duck][vo_mix]amix=inputs=2:duration=longest:normalize=0[out]"
                ),
                "-map", "[out]", "-c:a", "aac", "-b:a", "128k", "-ar", "48000", "-ac", "2",
                mixed_m4a,
            ])
            final_audio = mixed_m4a

        tmp_out = str(work / f"{video_path.stem}.mux.mp4")
        subprocess.check_call([
            "ffmpeg", "-y", "-v", "error",
            "-i", str(video_path), "-i", final_audio,
            "-map", "0:v:0", "-map", "1:a:0",
            "-c:v", "copy", "-c:a", "copy", "-shortest", "-movflags", "+faststart",
            tmp_out,
        ])
        shutil.move(tmp_out, str(video_path))
        new_dur = probe_duration(video_path)
        sz_mb = video_path.stat().st_size / (1024 * 1024)
        assert has_audio_stream(video_path), f"Audio stream missing in {video_path}"
        assert sz_mb < 25.0, f"File exceeds 25 MiB: {sz_mb:.2f} MiB"
        print(f"DUBBED OK: {video_path.name} ({new_dur:.2f}s, {sz_mb:.2f} MiB)")
        return new_dur, sz_mb
    finally:
        if own_work:
            shutil.rmtree(work, ignore_errors=True)
