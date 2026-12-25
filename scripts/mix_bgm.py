"""Download/slice show-matched anime battle music, sidechain-duck under dialogue, normalize to -14 LUFS.

Preserves video frames untouched via `-c:v copy`. Optionally remuxes the exact
same mixed audio track onto a rendered 9:16 social-prompt Short MP4.
"""

from __future__ import annotations

import argparse
import os
import re
import shutil
import subprocess
import tempfile
from pathlib import Path


def probe_duration(path: Path) -> float:
    res = subprocess.run(
        [
            "ffprobe",
            "-v",
            "error",
            "-show_entries",
            "format=duration",
            "-of",
            "default=noprint_wrappers=1:nokey=1",
            str(path),
        ],
        capture_output=True,
        text=True,
        check=True,
    )
    return float(res.stdout.strip())


def download_youtube_wav(url: str, target_wav: Path) -> None:
    stem = target_wav.with_suffix("")
    subprocess.run(
        [
            "yt-dlp",
            "--no-playlist",
            "-x",
            "--audio-format",
            "wav",
            "-o",
            f"{stem}.%(ext)s",
            url,
        ],
        check=True,
    )
    if not target_wav.exists():
        raise FileNotFoundError(f"Expected downloaded wav at {target_wav}")


def print_volume_stats(mp4: Path) -> None:
    res = subprocess.run(
        ["ffmpeg", "-i", str(mp4), "-af", "volumedetect", "-f", "null", os.devnull],
        capture_output=True,
        text=True,
    )
    for line in (res.stderr or "").splitlines():
        if re.search(r"mean_volume|max_volume", line):
            print(line.strip())


def main() -> None:
    parser = argparse.ArgumentParser(description="Mix ducked battle BGM at -14.0 LUFS (-c:v copy)")
    parser.add_argument("--video", required=True, type=Path, help="Input 16:9 MP4 (usually subtitled)")
    src = parser.add_mutually_exclusive_group(required=True)
    src.add_argument("--youtube-url", help="YouTube URL for show-matched OST")
    src.add_argument("--music-file", type=Path, help="Local WAV/MP3/M4A battle music file")
    parser.add_argument("--start-sec", type=float, default=0.0, help="Timestamp in track to begin (e.g. 22.0)")
    parser.add_argument("--volume", type=float, default=0.24, help="Base BGM volume before ducking (default: 0.24)")
    parser.add_argument("--fade-in", type=float, default=0.3, help="BGM fade-in seconds (default: 0.3)")
    parser.add_argument("--fade-out", type=float, default=1.2, help="BGM fade-out seconds (default: 1.2)")
    parser.add_argument("--out", required=True, type=Path, help="Output 16:9 MP4 with mixed BGM")
    parser.add_argument("--short-mp4", type=Path, help="Optional 9:16 social-prompt Short to remux with same audio")
    args = parser.parse_args()

    vid_dur = probe_duration(args.video)
    fade_out_start = max(0.0, vid_dur - args.fade_out)
    args.out.parent.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory() as tmp:
        if args.youtube_url:
            music_path = Path(tmp) / "ost.wav"
            download_youtube_wav(args.youtube_url, music_path)
        else:
            music_path = args.music_file

        track_dur = probe_duration(music_path)
        if track_dur < args.start_sec + vid_dur:
            raise ValueError(
                f"Music track too short ({track_dur:.1f}s) for start={args.start_sec:.1f}s + video={vid_dur:.2f}s"
            )

        filter_complex = (
            f"[0:a]asplit=2[vo][sc];"
            f"[1:a]aformat=sample_rates=48000:channel_layouts=stereo,"
            f"volume={args.volume},"
            f"afade=t=in:st=0:d={args.fade_in},"
            f"afade=t=out:st={fade_out_start:.2f}:d={args.fade_out}[bgm_raw];"
            f"[bgm_raw][sc]sidechaincompress=threshold=0.04:ratio=3.5:attack=40:release=250[bgm_duck];"
            f"[vo][bgm_duck]amix=inputs=2:duration=first:dropout_transition=0:normalize=0,"
            f"loudnorm=I=-14:TP=-1.5:LRA=11[aout]"
        )

        subprocess.run(
            [
                "ffmpeg",
                "-y",
                "-v",
                "error",
                "-i",
                str(args.video),
                "-ss",
                f"{args.start_sec:.3f}",
                "-t",
                f"{vid_dur:.3f}",
                "-i",
                str(music_path),
                "-filter_complex",
                filter_complex,
                "-map",
                "0:v",
                "-map",
                "[aout]",
                "-c:v",
                "copy",
                "-c:a",
                "aac",
                "-b:a",
                "192k",
                "-ar",
                "48000",
                "-movflags",
                "+faststart",
                str(args.out),
            ],
            check=True,
        )

    print(f"Mixed 16:9 output ({vid_dur:.2f}s): {args.out}")
    print_volume_stats(args.out)

    if args.short_mp4:
        tmp_short = args.short_mp4.with_name(f"_tmp_{args.short_mp4.name}")
        subprocess.run(
            [
                "ffmpeg",
                "-y",
                "-v",
                "error",
                "-i",
                str(args.short_mp4),
                "-i",
                str(args.out),
                "-map",
                "0:v",
                "-map",
                "1:a",
                "-c:v",
                "copy",
                "-c:a",
                "copy",
                "-shortest",
                "-movflags",
                "+faststart",
                str(tmp_short),
            ],
            check=True,
        )
        shutil.move(str(tmp_short), str(args.short_mp4))
        print(f"Remuxed audio into 9:16 Short: {args.short_mp4}")


if __name__ == "__main__":
    main()
