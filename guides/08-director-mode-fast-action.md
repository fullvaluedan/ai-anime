# Guide 08 - Director Mode for Fast-Paced Action (`kling_4_5_preview`)

**Anime Studio (`animation_studio_video`) is great if you don't know what you're writing** - you drop in loose character sheets and an idea, and a built-in AI helper rewrites your scene and packs its own internal reference sheet.

**If you DO know what you're writing, Director Mode (`kling_4_5_preview` with `prompt_mode: "director"`) is better for fast-paced action** because you write every shot yourself and Anime Studio doesn't rewrite it. We can't see what Higgsfield does with the prompt after that, but in our tests with a sheet as the first frame, the cuts landed within `0.02s` of the times we wrote. It can still add small things you didn't ask for. Even then, **getting broadcast-level action still depends on feeding it the right blueprint**.

---

## 0. What You Need & Tool Stack

### What You Need
- **A computer** (don't run this workflow on a phone).
- **Gemini or ChatGPT** (free tier works) to build your 3-angle character sheets and combine them into one `16:9` Master Blueprint Sheet for `0 credits`.
- **Higgsfield** (paid plan, `$19/month` works) to render the video on Kling 4.5 (`1.0 cr/s` at `480p` Draft, `2.5 cr/s` at `1080p` Finalize).
- **An AI app connected to Higgsfield MCP** (**Antigravity, Claude, ChatGPT, or Cursor**) to unlock the full `16:9` Blueprint `start_image` + `prompt_mode: "director"` route and run the `$0` local FFmpeg + `faster_whisper` post-edit pass.

### End-to-End Tool Pipeline (Idea -> Viral Post)
1. **Plan:** `vidIQ` (find matchups and hooks people already search/watch)
2. **16:9 Blueprint Sheet:** `Gemini` or `ChatGPT` (`0 credits` - cast + props on left `40%`, empty 3D set on right `60%`)
3. **Timed Shot List:** `Claude` or `Gemini` (`1.5-2.0s` cuts in 3D depth, close-ups, `"suspended micro-beat"` dodges)
4. **Generate (Director Mode):** Connected AI + `Higgsfield` (`kling_4_5_preview`, `480p` Draft first -> `1080p` Finalize last)
5. **Voice:** `Kling 4.5 Japanese` (5-second full-name voice test) + `Fish Audio` (optional voice swaps/dubs)
6. **Polish & Sound:** `FFmpeg` + `faster_whisper` via your AI (`0 credits` - shave dead holds, `1:1` short subs, climax-drop music, contact-frame hit SFX)
7. **Package:** `vidIQ` (title, thumbnail, description)
8. **Post:** `Postiz` (schedule across platforms)
9. **DM Resource:** Comment keyword auto-DM with your prompt & sheet pack

---

## 1. How to Access Director Mode (API / Connected AI vs. Website)

| Access Route | Model & Settings | Supports `16:9` Blueprint Start Frame + Director Mode Together? | Cost (Checked Dec 29, 2026) |
| --- | --- | --- | --- |
| **Connected AI App (MCP) or API** *(Antigravity, Claude, ChatGPT, Cursor connected to Higgsfield MCP)* | `model: "kling_4_5_preview"`, `prompt_mode: "director"`, `medias: [{"role": "start_image", "value": "<16:9_blueprint_sheet>"}]` | **Yes (Full Broadcast Workflow)** - runs your Frame 0 Blueprint and your own shot list in Director Mode | **`1.0 cr/s`** (`480p` Draft) / **`2.5 cr/s`** (`1080p` Finalize) |
| **Higgsfield Website (`Video -> Kling 4.5 Preview`)** | Left panel splits **Frames** (`Start frame`) and **Reference** (`@image1..10`, where the `Director / Precision` switch lives) | **Partial Workaround** - use **Frames -> Start frame** with your 16:9 Blueprint Sheet first. In **Reference**, pick **Precision** for a detailed shot list and **Director** for a short idea | Check live button price before clicking |
| **Higgsfield Website (`Anime Studio`)** | `animation_studio_video` (guided UI) | **No** - runs the hidden prompt rewriter and auto-sheet builder (best for simple dialogue or first tries) | `1.0 cr/s` (`480p`) / `2.5 cr/s` (`1080p`) |

> **Important:** Sending **one combined `16:9` Blueprint Sheet as `start_image` together with `prompt_mode: "director"`** is **only available via Higgsfield MCP or API**. You do not need to write code - connect Claude, ChatGPT, Cursor, or Antigravity to your Higgsfield account and let your AI send the request after quoting the price.

### Director vs. Precision: What We Tested (Dec 31, 2026)

Same 6-second, 4-shot prompt and the same character sheet, at `480p`. We asked for cuts at 1.4s, 3.2s and 4.4s.

| Setup | Mode | Cuts Landed At | Length | What It Added |
| --- | --- | --- | --- | --- |
| Sheet as first frame | Director | 1.42, 3.21, 4.42 | 6.0s | The ticket showed up 1 shot early |
| Sheet as first frame | Precision | 1.42, 3.21, 4.42 | 6.0s | Nothing big |
| Reference | Director | 0.88, 2.88, 4.00 | 6.7s | Neon signs, heavy rain, early ticket |
| Reference | Precision | 1.67, 3.75, 5.17 | 7.0s | Early ticket, he kicked a crate |

- **Using the sheet as the first frame mattered more than the mode.** That's the setup this guide uses.
- This is only 1 clip per setup, so some of it could be luck. Draft at `480p` and check your own cuts.
- Higgsfield's instructions for connected AI apps use `director` with a timed shot list. Their [website guide](https://higgsfield.ai/blog/kling-4-5-multi-shot-video) says to switch to Precision if Director changes your shot order.

---

## 2. The 4 Visual Steps for Broadcast-Speed Action

```text
[Step 1: Free 16:9 Blueprint Sheet]      [Step 2: 8-Block Fast-Cut Script]
+---------------+---------------------+   - <= 800 words & < 5,000 chars
| Fighter A x3  |                     |   - >= 60% of words inside SHOTS
|---------------|   Empty 3D Set      |   - Cut every 1.5-2.0s in 3D depth
| Fighter B x3  |   (Right 60%,       |   - "Suspended micro-beat" dodges
|---------------|    deep perspective)|     (never write "slow motion")
| Weapons/Props |                     |   - 1 short face-visible shout/cut
+---------------+---------------------+
 (Left 40% on #E9E7E2, zero text)
                 |                                       |
                 +-------------------+-------------------+
                                     v
             [Step 3: Kling 4.5 Director Mode (480p Draft)]
             - Pilot 15-20s first (1 cr/s), watch real video + sound
             - Finalize winning draft_job_id to 1080p (2.5 cr/s)
                                     |
                                     v
             [Step 4: Free Local Post-Edit Polish (0 Credits)]
             - Trim first ~0.5s silent Blueprint Sheet frame
             - Shave 0.5s dead pauses between hits; keep comedy holds
             - Match 1:1 short 2-4 word subtitles inside camera cuts
             - Duck music on speech only; snap hit SFX to contact frames
```

### Step 1 - Build One `16:9` Master Blueprint Sheet (`0 Credits` in Gemini / ChatGPT)
- **Canvas:** `1920x1080` (`16:9`) on plain warm-grey (`#E9E7E2`) with **zero text labels anywhere**.
- **Left `40%` (`0..768px`):**
  - Stack **2 to 3 characters max per sheet** (each row = full-body front, full-body back, face/shoulders close-up, **empty hands**, scaled to their real height difference with feet aligned).
  - Bottom-left row: isolated cells for **every weapon and every story-critical small prop** at true scale so Kling never guesses or invents oversized items.
- **Right `60%` (`768..1920px`, full height):**
  - Full-bleed wide 2D anime painting of the **empty starting set in deep 3D perspective** (looking down a street, alley, or arena - never a flat side-view brick wall), completely free of people.
- **Post-render trim:** Kling holds Frame 0 silently for `~0.5s` before hard-cutting into Shot 1. Trim that first half-second locally after download.

### Step 2 - Write `1.5-2.0s` Depth Cuts & Speed-Ramp Dodges
- **Cut every `1.5-2.0 seconds`** (`10s ≈ 6 shots`, `18s ≈ 10 shots`, `20s ≈ 11 shots`). Long `4.5s` shots force Kling to pad time with slow floating.
- **Stage in 3D depth:** Use `OVER-THE-SHOULDER past <A> at <B>`, diagonal charges toward/away from lens, `BODY CAMERA` tracking, and `LOW ANGLE CLOSE` vs `HIGH ANGLE CLOSE`. Never write *"runs horizontally along the wall"* or chain 3-4 solo single-character shots.
- **Ban `"slow motion"`:** Writing `"slow motion"` makes neighboring cuts sluggish. Instead write a **`"suspended micro-beat"`** dodge: *"spikes rush in a high-speed blur; in a suspended micro-beat he twists mid-air as a spike tip shaves inches past his cheek, then counters in 0.4s."*
- **Write each move ONCE across cuts:** End Shot A on the trigger (`"Cut on downward plunge."`); open Shot B on the eruption/impact.
- **Short face-visible speech + 5-second full-name voice test:** 1 speaker per cut, face and mouth unobstructed, `5-8 morae` (`~1.0s`, 2-4 English words). Testing the character's full name + Japanese dialogue in a `5s` `480p` clip first often pulls a voice remarkably close to the known character (keep a backup name ready in case a famous name gets flagged).
- **Sneaky filter word swaps:** Swap `"behind bars"` -> `"behind iron cell rods"`, `"explosion" / "detonates"` -> `"erupts" / "shockwave"`, Japanese `変態` -> `"現行犯だぞ"`, and draw small gag props cleanly in the bottom-left Blueprint Sheet cell instead of describing risky clothing in text.
- **2 ink impact frames on the single peak hit only:** List them explicitly in `LOOK` and on that peak shot (`one white-on-black silhouette ink drawing, one black-crack-on-white ink drawing`).

### Step 3 - Audit Before Credits, Pilot `480p`, Then Finalize Winners
- Never generate straight from `estimate_video_cost`'s `quote_ref` on `kling_4_5_preview` (because `quote_ref` omits `prompt_mode: "director"` and `medias`) - quote first, then submit the full `generate_video` payload with `params.run_id`.
- Pilot `15-20s` at `480p` (`15-20 credits`) first and **watch actual video playback + audio** (never trust a still contact sheet alone).
- For 50-60s fights, split into **3-4 clips (`10-20s` each)** grouped by cast/location (`2-3 characters per sheet`), then run **1080p Finalize (`draft_job_id`)** on your locked winners before adding subtitles.

### Step 4 - Free Local Finishing (`0 Credits`)
- Trim `0.5-0.8s` dead pauses between fight exchanges, **but keep `1.5-2.0s` silent holds on comedy endings** so punchlines breathe.
- Keep English subtitles **1:1 with the actual short spoken burst** (`2-4 words`, zero subtitles on wordless screams, clamped strictly inside each speaker's camera cut).
- Duck music smoothly **only during spoken dialogue windows**, drop music to silence on comedy twists/arrests, and align punch/clang SFX to exact contact frames at `-14.0 LUFS`.

---

## 3. Copy-Paste Template
 grab [`../templates/director_mode_prompt_template.md`](../templates/director_mode_prompt_template.md).
