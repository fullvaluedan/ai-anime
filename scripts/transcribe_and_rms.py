"""Transcribe Japanese anime audio with faster_whisper and print 0.1s RMS onsets.

Never time subtitles from the written script alone — AI anime models shift
speech delivery times. Run this on the rendered MP4 first, then lock every
subtitle cue to the actual spoken word timestamps and RMS energy spikes.
"""

from __future__ import annotations

import argparse
import json
import math
import struct
import subprocess
import sys
import wave
from pathlib import Path


def extract_wav(video: Path, wav_out: Path) -> None:
    subprocess.run(
        [
            "ffmpeg",
            "-y",
            "-v",
            "error",
            "-i",
            str(video),
            "-ac",
            "1",
            "-ar",
            "16000",
            str(wav_out),
        ],
        check=True,
    )


def analyze_rms(wav_path: Path, step_sec: float = 0.1) -> list[dict]:
    with wave.open(str(wav_path), "rb") as wf:
        n = wf.getnframes()
        sr = wf.getframerate()
        data = struct.unpack(f"<{n}h", wf.readframes(n))

    step = max(1, int(sr * step_sec))
    bins = []
    for i in range(0, n, step):
        seg = data[i : i + step]
        if not seg:
            break
        rms = math.sqrt(sum(x * x for x in seg) / len(seg))
        bins.append({"t": round(i / sr, 2), "rms": round(rms, 1)})
    return bins


def print_rms_window(bins: list[dict], t0: float, t1: float, scale: float = 600.0) -> None:
    print(f"=== RMS ({t0:.2f}s - {t1:.2f}s) ===")
    for b in bins:
        if t0 <= b["t"] <= t1:
            bar = "#" * min(40, int(b["rms"] / scale))
            print(f"{b['t']:5.2f}s {b['rms']:6.0f} {bar}")


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")

    parser = argparse.ArgumentParser(description="Transcribe anime video + RMS onset map")
    parser.add_argument("--video", required=True, type=Path, help="Input MP4 video path")
    parser.add_argument("--out-dir", required=True, type=Path, help="Directory for audio.wav + transcript.json")
    parser.add_argument("--model", default="base", help="faster_whisper model size (default: base)")
    parser.add_argument("--language", default="ja", help="Spoken language code (default: ja)")
    parser.add_argument(
        "--window",
        action="append",
        default=[],
        help="Optional RMS zoom window as start:end (repeatable, e.g. --window 0.0:3.2)",
    )
    args = parser.parse_args()

    args.out_dir.mkdir(parents=True, exist_ok=True)
    wav_path = args.out_dir / "audio.wav"
    extract_wav(args.video, wav_path)

    from faster_whisper import WhisperModel

    model = WhisperModel(args.model, device="cpu", compute_type="int8")
    segments, _ = model.transcribe(
        str(args.video),
        language=args.language,
        word_timestamps=True,
        vad_filter=False,
    )

    seg_records = []
    print("=== TRANSCRIPT SEGMENTS ===")
    for s in segments:
        words = []
        if s.words:
            for w in s.words:
                words.append({"start": round(w.start, 2), "end": round(w.end, 2), "word": w.word})
        rec = {
            "start": round(s.start, 2),
            "end": round(s.end, 2),
            "text": s.text.strip(),
            "words": words,
        }
        seg_records.append(rec)
        print(f"SEG [{rec['start']:.2f} -> {rec['end']:.2f}] {rec['text']}")
        for w in words:
            print(f"   W [{w['start']:.2f} -> {w['end']:.2f}] {w['word']}")

    bins = analyze_rms(wav_path, step_sec=0.1)
    max_t = bins[-1]["t"] if bins else 0.0
    print()
    if args.window:
        for win in args.window:
            t0_s, t1_s = win.split(":", 1)
            print_rms_window(bins, float(t0_s), float(t1_s))
    else:
        print_rms_window(bins, 0.0, max_t)

    json_out = args.out_dir / "transcript_rms.json"
    json_out.write_text(
        json.dumps({"video": str(args.video), "segments": seg_records, "rms_0_1s": bins}, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    print(f"\nSaved: {json_out}")


if __name__ == "__main__":
    main()
