"""Generate locked anime broadcast ASS subtitles + SRT, preview 1 frame, or burn full MP4.

Locked style (calibrated at 848x480 and scaled proportionally to video height):
  Font: Trebuchet MS Bold
  Fontsize: ~5.8% of frame height (28 at 480p, 63 at 1080p)
  Primary: white (&H00FFFFFF), Outline: black (&H00000000), Shadow: soft black (&H80000000)
  Outline width: 2.2 (scaled), Shadow: 1.2 (scaled), Alignment: 2 (bottom-center), MarginV: 24 (scaled)
  BorderStyle: 1 (zero dark box behind text)

Cues JSON format:
  [
    {"start": 0.35, "end": 3.10, "text": "Back off! I have eight thousand men waiting!"},
    {"start": 3.26, "end": 4.70, "text": "Oh yeah? Nobody's here."}
  ]
"""

from __future__ import annotations

import argparse
import json
import subprocess
import tempfile
from pathlib import Path


def probe_size(video: Path) -> tuple[int, int]:
    res = subprocess.run(
        [
            "ffprobe",
            "-v",
            "error",
            "-select_streams",
            "v:0",
            "-show_entries",
            "stream=width,height",
            "-of",
            "csv=p=0:s=x",
            str(video),
        ],
        capture_output=True,
        text=True,
        check=True,
    )
    w_s, h_s = res.stdout.strip().split("x")
    return int(w_s), int(h_s)


def fmt_ass_time(sec: float) -> str:
    cs = max(0, int(round(sec * 100)))
    h, rem = divmod(cs, 360000)
    m, rem = divmod(rem, 6000)
    s, c = divmod(rem, 100)
    return f"{h}:{m:02d}:{s:02d}.{c:02d}"


def fmt_srt_time(sec: float) -> str:
    ms = max(0, int(round(sec * 1000)))
    h, rem = divmod(ms, 3600000)
    m, rem = divmod(rem, 60000)
    s, ml = divmod(rem, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ml:03d}"


def build_ass(width: int, height: int, cues: list[dict], font: str = "Trebuchet MS") -> str:
    scale = height / 480.0
    fontsize = round(28 * scale)
    outline = round(2.2 * scale, 1)
    shadow = round(1.2 * scale, 1)
    margin_lr = round(48 * scale)
    margin_v = round(24 * scale)

    lines = [
        "[Script Info]",
        "ScriptType: v4.00+",
        f"PlayResX: {width}",
        f"PlayResY: {height}",
        "ScaledBorderAndShadow: yes",
        "",
        "[V4+ Styles]",
        "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, "
        "Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, "
        "Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
        f"Style: Default,{font},{fontsize},&H00FFFFFF,&H000000FF,&H00000000,&H80000000,"
        f"-1,0,0,0,100,100,0,0,1,{outline},{shadow},2,{margin_lr},{margin_lr},{margin_v},1",
        "",
        "[Events]",
        "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text",
    ]
    for cue in cues:
        text = str(cue["text"]).replace("\n", r"\N")
        lines.append(
            f"Dialogue: 0,{fmt_ass_time(float(cue['start']))},{fmt_ass_time(float(cue['end']))},"
            f"Default,,0,0,0,,{text}"
        )
    return "\n".join(lines) + "\n"


def build_srt(cues: list[dict]) -> str:
    blocks = []
    for idx, cue in enumerate(cues, start=1):
        blocks.append(
            f"{idx}\n"
            f"{fmt_srt_time(float(cue['start']))} --> {fmt_srt_time(float(cue['end']))}\n"
            f"{cue['text']}\n"
        )
    return "\n".join(blocks)


def main() -> None:
    parser = argparse.ArgumentParser(description="Render anime-broadcast ASS subtitles (preview or full)")
    parser.add_argument("--video", required=True, type=Path, help="Input MP4 video")
    parser.add_argument("--mode", choices=["preview", "full"], required=True)
    parser.add_argument("--out", required=True, type=Path, help="Output PNG (preview) or MP4 (full)")
    parser.add_argument("--cues", type=Path, help="JSON file with [{start, end, text}, ...]")
    parser.add_argument("--srt", type=Path, help="Optional .srt export path (full mode)")
    parser.add_argument("--ass-out", type=Path, help="Optional .ass save path")
    parser.add_argument("--sample-ts", type=float, default=2.0, help="Timestamp for 1-frame preview (default: 2.0)")
    parser.add_argument("--sample-text", default="Sample anime subtitle preview!", help="Line for 1-frame preview")
    parser.add_argument("--crf", type=int, default=18, help="x264 CRF for full burn (default: 18)")
    parser.add_argument("--font", default="Trebuchet MS", help="Font name (default: Trebuchet MS)")
    args = parser.parse_args()

    width, height = probe_size(args.video)
    args.out.parent.mkdir(parents=True, exist_ok=True)

    if args.mode == "preview":
        cues = [{"start": 0.0, "end": 5.0, "text": args.sample_text}]
    else:
        if not args.cues:
            parser.error("--cues is required for --mode full")
        cues = json.loads(args.cues.read_text(encoding="utf-8"))

    ass_text = build_ass(width, height, cues, font=args.font)

    with tempfile.TemporaryDirectory() as tmp:
        ass_dir = args.ass_out.parent if args.ass_out else Path(tmp)
        ass_dir.mkdir(parents=True, exist_ok=True)
        ass_path = args.ass_out if args.ass_out else ass_dir / "subs.ass"
        ass_path.write_text(ass_text, encoding="utf-8")

        # Run ffmpeg from ass_path.parent with bare filename so Windows colons/backslashes never break libass
        if args.mode == "preview":
            cmd = [
                "ffmpeg",
                "-y",
                "-v",
                "error",
                "-ss",
                f"{args.sample_ts:.3f}",
                "-i",
                str(args.video.resolve()),
                "-vf",
                f"ass={ass_path.name}",
                "-frames:v",
                "1",
                str(args.out.resolve()),
            ]
        else:
            cmd = [
                "ffmpeg",
                "-y",
                "-v",
                "error",
                "-i",
                str(args.video.resolve()),
                "-vf",
                f"ass={ass_path.name}",
                "-c:v",
                "libx264",
                "-crf",
                str(args.crf),
                "-preset",
                "medium",
                "-pix_fmt",
                "yuv420p",
                "-c:a",
                "copy",
                "-movflags",
                "+faststart",
                str(args.out.resolve()),
            ]
        subprocess.run(cmd, cwd=str(ass_dir), check=True)

    if args.mode == "full" and args.srt:
        args.srt.parent.mkdir(parents=True, exist_ok=True)
        args.srt.write_text(build_srt(cues), encoding="utf-8")

    print(f"Done ({width}x{height}): {args.out}")
    if args.srt and args.mode == "full":
        print(f"SRT exported: {args.srt}")


if __name__ == "__main__":
    main()
