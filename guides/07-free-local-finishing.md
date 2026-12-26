# Guide 07 — Free Local Finishing (0 Extra Credits)

Never spend extra AI video credits on tightening, sound effects, subtitles, music, or vertical formatting. Run the full **post-approval polish pass** on your own computer once you're happy with the rough cut.

**Prerequisites:** `ffmpeg` + `ffprobe` on PATH, Python 3.10+, `faster-whisper`, and `yt-dlp` (optional if passing a local `--music-file`).

---

## Step 0 — Frame-by-Frame Cut-on-Action Tightening (After Rough Cut Approval)

AI anime renders often linger 0.5–1.5s too long before or after a beat. Once the rough cut is approved, tighten it frame-by-frame before adding music or subtitles:

1. **Map exact shot cuts:** Run `ffmpeg -i clip.mp4 -vf "select='gt(scene,0.28)',showinfo" -f null -` to list every cut timestamp.
2. **Cut on action, never linger:** Trim dead lead-ins and frozen tails across every shot (typically tightening a 60s rough cut down to a punchy **45–48s**).
3. **Clean internal joins:** Add a `10 ms` audio fade to both ends of every piece (`afade=t=in:d=0.01` at the start, `afade=t=out:st=<length minus 0.01>:d=0.01` at the end) before concatenating so there are zero audio clicks.

Want your AI to do it? The prompt is in [the free sample fight](../case-studies/roshi-vs-bang/#fixing-it-in-the-edit).

---

## Step 1 — Transcribe Actual Audio + RMS Onsets

AI anime models shift spoken line timings away from your written script. Always align subtitles to the **real generated Japanese audio**:

```bash
python scripts/transcribe_and_rms.py --video path/to/raw.mp4 --out-dir ./scratch
```

Outputs `audio.wav` + `transcript_rms.json` with word timestamps and `0.1s` RMS energy bars. Build a `cues.json` array matching the real speech windows:

```json
[
  {"start": 0.45, "end": 2.90, "text": "Mine! I saw it first!"},
  {"start": 7.60, "end": 8.95, "text": "Gotcha!"}
]
```

---

## Step 2 — 1-Frame Preview Approval Gate + Burn Subtitles

Always render and inspect **1 preview frame** before burning the whole clip:

```bash
python scripts/burn_subtitles.py \
  --video path/to/raw.mp4 \
  --mode preview \
  --sample-ts 2.0 \
  --sample-text "Mine! I saw it first!" \
  --out ./scratch/subtitle_preview.png
```

Locked broadcast anime style (calibrated at `848×480` and scaled proportionally to video height):
- **Font:** `Trebuchet MS` Bold (`Fontsize=28` at 480p, `63` at 1080p)
- **Colors:** White fill (`&H00FFFFFF`), black outline (`2.2` scaled), soft black shadow (`1.2` scaled)
- **Layout:** Bottom-center (`Alignment=2`), `MarginL/R=48`, `MarginV=24`, **zero dark box**

Once approved, burn the full video and export `.srt`:

```bash
python scripts/burn_subtitles.py \
  --video path/to/raw.mp4 \
  --cues ./scratch/cues.json \
  --mode full \
  --out path/to/clip_en_sub.mp4 \
  --srt path/to/clip_en_sub.srt
```

Spot-check 3 burned frames visually before moving on.

---

## Step 3 — Show-Matched Music, Hard-Cut Comedy Silence & Custom SFX (`-14.0 LUFS`)

Match the OST to the featured anime universe and tone (e.g., *One Punch Man - Peaceful Days* for playful city/slice-of-life comedy, *One Piece* battle theme for Kazuma vs. Usopp):

- **Hard-cut silence for comedy:** On sudden freeze-frames, aura-kills, or deadpan punchlines, **hard-cut the music (`30 ms` fade) to dead silence** instead of letting it play over the joke.
- **Custom frame-timed SFX:** Layer missing signature sound effects (such as a crisp metallic toaster-oven *DING!* placed at the exact millisecond a freeze-frame triggers) on top of the native SFX track.
- **Watch for music claims:** songs from a real anime are copyrighted. YouTube and TikTok can claim, mute or block the video. Use music you have the rights to if you plan to earn from it.
- **Loudness & ducking:** Duck music under speech + SFX (`sidechaincompress`), normalize the final mix to **`-14.0 LUFS`** (`48 kHz` stereo `192k` AAC), and copy video untouched (`-c:v copy`):

```bash
python scripts/mix_bgm.py \
  --video path/to/clip_en_sub.mp4 \
  --youtube-url "https://www.youtube.com/watch?v=YOUR_TRACK_ID" \
  --start-sec 22.0 \
  --out path/to/clip_en_sub_bgm.mp4
```

*(Or use `--music-file path/to/track.wav` instead of `--youtube-url`. Optional flags: `--volume 0.24`, `--fade-in 0.3`, `--fade-out 1.2`, `--short-mp4`.)*

---

## Step 4 — 9:16 Vertical Short Packaging

Use [`templates/social_prompt_job_template.json`](../templates/social_prompt_job_template.json) to package the finished clip for TikTok, Instagram Reels, and YouTube Shorts:
- Point `source` at `*_en_sub_bgm.mp4` and keep **`"captions": []`** (prevents double subtitles!).
- Pick a sharp, **subtitle-free** frame for `cover.ts` (choose a gap between subtitle cues or temporarily point cover generation at the raw un-subtitled MP4).
- Display **real verified credit counts** (`credits_start` = sheets used; `credits_end` = sheets + video credits).
- Keep the downloadable prompt + sheets zip bundle strictly **under `18 MB`** for smooth Auto-DM delivery.
- Verify output specs: `1080×1920`, `30 fps`, stereo audio, clean cover thumbnail.
