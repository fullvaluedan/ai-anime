# AI Anime — The Field-Tested Creation Playbook

A practical, beginner-friendly guide to making consistent, broadcast-style AI anime fights in **Higgsfield Anime Studio** — with **0-credit outfit customization in Gemini Nano Banana**, live-verified **safety-filter workarounds**, **official 8-block prompt templates**, **real logged case studies**, and **free local finishing scripts** (synced English subtitles, ducked anime battle music at `-14.0 LUFS`, and 9:16 vertical Short packaging).

Everything here comes directly from real test runs, blocked takes, audits, and finished renders — no theory, no fluff.

---

## Visual Highlights From Our Runs

### 1. Save Credits With Gemini Nano Banana (0 Higgsfield Credits)
Build **one** base turnaround sheet in Higgsfield Anime Cast (`~1.75 cr`), then remix outfits, logos, and props directly in **Gemini Nano Banana** for **0 Higgsfield credits**:

| 1. Base Sheet (Higgsfield Anime Cast, `1.75 cr`) | 2. Peanut Logo Swap (Nano Banana, `0 HF cr`) | 3. Master Roshi Hawaiian (`0 HF cr`) |
| :---: | :---: | :---: |
| ![Anya DBZ base sheet](examples/anya-nano-banana/01_anya_dbz_higgsfield.jpg) | ![Anya DBZ peanut logo](examples/anya-nano-banana/02_anya_dbz_peanut_nanobanana.jpg) | ![Anya Master Roshi Hawaiian](examples/anya-nano-banana/03_anya_roshi_hawaiian_nanobanana.jpg) |

| 4. Roshi Retro Shirt + Pendant (`0 HF cr`) | 5. Roshi Kung Fu Outfit (`0 HF cr`) |
| :---: | :---: |
| ![Anya Roshi retro shirt](examples/anya-nano-banana/04_anya_roshi_retro_nanobanana.jpg) | ![Anya Roshi kung fu](examples/anya-nano-banana/05_anya_roshi_kungfu_nanobanana.jpg) |

### 2. Why Outfit Safety Matters (Verified Live)
One risky outfit detail on a sheet can block an entire 30–45s video (`nsfw`, auto-refunded `0 cr`). Switching to fully clothed streetwear with **empty hands** fixed it immediately:

| BLOCKED (`nsfw`, `0 cr` refunded) — Cream tee + suspenders + held slingshot | PASSED (`5 cr` test, then 30s & 45s runs) — Streetwear + empty hands |
| :---: | :---: |
| ![Blocked Usopp sheet](examples/safety-before-after/usopp_blocked_suspenders_slingshot.jpg) | ![Passed Usopp streetwear sheet](examples/safety-before-after/usopp_passed_streetwear_empty_hands.jpg) |

### 3. Reusable Empty Location Sheets
Keep fighters sharp by building empty, clean backgrounds you can reuse across episodes (`"Nobody else anywhere."`):

| Downtown City (Empty) | Downtown Shadow Commuters | Quiet Street |
| :---: | :---: | :---: |
| ![Downtown city location](examples/locations/downtown_city_location.jpg) | ![Downtown shadow crowd](examples/locations/downtown_city_shadow_crowd.jpg) | ![Street location](examples/locations/street_location.jpg) |

---

## Start Here: Quick 6-Step Workflow

1. **Create Character Sheets (`modern_tv`):** Upload a clean full-body reference photo into Anime Cast (`animation_studio_image`), lock style to **`modern_tv`**, omit custom eye overrides so original anime eyes stay intact, keep **hands empty**, and inspect the sheet visually before spending video credits. Once a sheet passes, reuse its Job ID forever for **0 extra sheet credits**.
2. **Test Safety in 5-Second Clips First:** Never risk 30–45 credits blindly. Run **5-second 480p tests (`5 cr` pass / `0 cr` refunded)** to isolate suspicious sheets or prompt wording. If an AI assistant refuses to submit a harmless test, understand the **2 Gatekeepers** (assistant policy vs. Higgsfield's filter) — running directly on Higgsfield or drafting with neutral visual placeholders often works.
3. **Customize Outfits for 0 Higgsfield Credits:** Feed your locked turnaround sheet into **Gemini Nano Banana** to swap logos, outfits, glasses, or accessories while keeping proportions and pose consistent.
4. **Separate Props, Companions & Locations:** Put iconic weapons and floating non-human companions on isolated **`animation_studio_prop`** sheets (plain field, no hands). Attach up to **10 reference sheets** (`@image1`–`@image10`) and anchor every grip and clearance in prose.
5. **Prompt Using Higgsfield's Official 8-Block Order:** Stay under **5,000 characters**, use **`4–7s` shot pacing**, hit the **Close-Up Quota**, write in **Japanese (`language: "ja"`)**, run a **3-reviewer audit** (`≥ 8/10`), draft at **`480p` (`1.0 cr/s`)**, and upgrade winners only to **`1080p` (`2.5 cr/s`)** via `draft_job_id`.
6. **Finish Locally for 0 Extra Credits:** Transcribe the real Japanese audio (`faster_whisper` + `0.1s` RMS onsets), approve **1 preview frame**, burn clean boxless English subtitles, mix show-matched ducked battle music at **`-14.0 LUFS`**, and package into a 9:16 vertical Short.

---

## Credit Math at a Glance

| Step | Tool / Setting | Typical Cost |
| --- | --- | --- |
| Character / prop / location sheet | Anime Cast / Assets / Locations (`modern_tv`) | `~1.75 cr / sheet` *(Nano Banana 3: `0.75 cr / sheet`)* |
| Outfit / logo remix | Gemini Nano Banana direct | **`0 Higgsfield credits`** |
| Safety / vibe test | `5s` `480p` draft | `5 cr` pass / **`0 cr` if blocked** |
| Full fight draft | `30–45s` `480p` (`1.0 cr/s`) | `30–45 cr` |
| Approved winner upgrade | `1080p` Finalize via `draft_job_id` (`2.5 cr/s`) | `75–112.5 cr` |
| Subtitles + OST + 9:16 packaging | Local Python scripts in [`scripts/`](scripts/) | **`0 extra credits`** |

> Real completed benchmark: **Saitama vs. Kazuma (40s, 1080p Finalize)** = `3.5` sheets + `40` draft + `100` Finalize = **`143.5 credits`** total.

---

## Repository Map

### Guides ([`guides/`](guides/))
- [`01-character-sheets-and-customization.md`](guides/01-character-sheets-and-customization.md) — `modern_tv` setup, original eyes, empty hands, and the 0-credit Gemini Nano Banana workflow
- [`02-safety-filter-and-troubleshooting.md`](guides/02-safety-filter-and-troubleshooting.md) — Verified live pass/block matrix, 2 Gatekeepers, 5s isolation, word bans, and safe swaps
- [`03-props-companions-and-locations.md`](guides/03-props-companions-and-locations.md) — 10-slot reference budget, prop/companion isolation, empty location sheets, grip & clearance locks
- [`04-prompting-anime-studio.md`](guides/04-prompting-anime-studio.md) — Official 8-block prompt structure, `4–7s` pacing, Japanese audio, `draft_job_id` upgrade, viral TikTok benchmarks
- [`05-cinematography-and-closeups.md`](guides/05-cinematography-and-closeups.md) — Close-Up Quota, shot-scale ladder, show grammars, 180° axis, 9:16 center-third safety, live failure archive
- [`06-3-reviewer-audit-and-preflight.md`](guides/06-3-reviewer-audit-and-preflight.md) — 3-reviewer scoring rubric (`≥ 8/10`) + hard-stop binary pre-flight gate
- [`07-free-local-finishing.md`](guides/07-free-local-finishing.md) — Cut the slow shots, synced English subtitles, 1-frame approval gate, `-14.0 LUFS` ducked OST, 9:16 Short packaging
- [`08-director-mode-fast-action.md`](guides/08-director-mode-fast-action.md) — **Director Mode (`kling_4_5_preview`, `prompt_mode: "director"`) vs. Anime Studio**, API/MCP access disclosure, `16:9` `40% / 60%` Master Blueprint Sheet, `1.5–2.0s` depth cuts, and `"suspended micro-beat"` dodges

### Copy-Paste Templates ([`templates/`](templates/))
- [`anime_studio_prompt_template.md`](templates/anime_studio_prompt_template.md) — Clean 8-block prompt skeleton (Anime Studio guided UI)
- [`director_mode_prompt_template.md`](templates/director_mode_prompt_template.md) — Universal 8-block Kling 4.5 Director Mode fast-action prompt template (`1.5–2.0s` cuts + `16:9` Blueprint Sheet)
- [`prompt_log_template.md`](templates/prompt_log_template.md) — Full project log with Gate A & Gate B checklists
- [`social_prompt_job_template.json`](templates/social_prompt_job_template.json) — 9:16 vertical Short config template

### Free Local Finishing Scripts ([`scripts/`](scripts/))
- [`transcribe_and_rms.py`](scripts/transcribe_and_rms.py) — Local `faster_whisper` Japanese transcription + `0.1s` RMS onset bars
- [`burn_subtitles.py`](scripts/burn_subtitles.py) — 1-frame preview + boxless broadcast anime ASS/SRT burner
- [`mix_bgm.py`](scripts/mix_bgm.py) — Sidechain-ducked OST mixer normalized to `-14.0 LUFS` (`-c:v copy`)

### Real Case Studies ([`case-studies/`](case-studies/))
Full logged prompts, audit scorecards, blocked take post-mortems, and outputs across 7 projects:
- **[One Per Customer: Master Roshi vs. Bang](case-studies/roshi-vs-bang/)**: the fight from the full YouTube video. The version that broke, the version that worked, every prompt, and the 157.75 credits it cost
- **[Saitama vs. Kazuma](case-studies/saitama-vs-kazuma/)** — 10s English voice test, 20s draft, 30s grocery coupon, **40s grilled skewer (`1080p` Finalize)**
- **[Kazuma vs. Usopp](case-studies/kazuma-vs-usopp/)** — 30s Market Square (passed), Pirate Tavern (blocked analysis), Village Market (blocked analysis), 2×15s stochastic proof, **45s cabbage slapstick (final)**
- **[Nami vs. Aqua](case-studies/nami-vs-aqua/)** — Beach 30s v1 + 4/10 audit, 2×15s re-edit failure analysis, **30s v2 Official Rebuild (10 / 9.9 / 10)**
- **[Midoriya vs. Rock Lee](case-studies/midoriya-vs-rock-lee/)** — 40s 2×20s dead-serious sakuga v7 (`9.83/10` audited, ready to render)
- **[Saitama vs. Vegeta](case-studies/saitama-vs-vegeta/)** — 9s opening + 45s downtown crosswalk comedy fight + 5s text-only test
- **[Naruto Die Hard Christmas](case-studies/naruto-die-hard-christmas/)** — 5 cast sheets (`3.75 cr`) + 10-slot prop & location budget

### Sample Sheets Gallery ([`examples/`](examples/))
See [`examples/README.md`](examples/README.md) for all 28 optimized character sheets, before/after safety pairs, Anya Nano Banana swaps, reusable locations, and contact sheet.

---

## Real Viral TikTok Benchmarks We Studied

| Creator | Matchup | Views | Length | Res | Key Takeaway |
| :--- | :--- | ---: | ---: | :--- | :--- |
| `@animethrr` | Minato vs Itachi | **20.8M** | 106s | 1080p | Iconic close-up Frame 0 + dream matchup |
| `@medziper4` | Minato vs Pain | **5.5M** | 44s | 1080p | Rain atmosphere + `"who would win?"` comment hook |
| `@animethrr` | Tobirama vs Kinkaku & Ginkaku | **2.5M** | — | 1080p | Unseen lore confrontation |
| `@medziper4` | Madara vs Anya Forger | **984K** | 60s | 1080p | Absurd comedy crossover hook |
| `@yenmaybeyen` | Garou vs Toji Fushiguro | **958K** | 89s | 1080p | Tagged `#higgsfield #kling4.5`; clean arena duels |
| `@it.be.like.that.bruh` | SSJ4 Goku saves Thors | **862K** | 45s | **480p** | Even a raw **480p draft** can near 1M views when the hook hits |

---

## License & Disclaimer
Original guides, templates, and Python scripts are MIT-licensed (see [`LICENSE`](LICENSE)). Sample fan/parody character sheets in `examples/` are included solely as educational AI workflow references; underlying characters and franchises remain the property of their respective owners.
