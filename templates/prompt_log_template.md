# <Char A> vs. <Char B> — <Duration>s <Theme> Prompt Log

## Generation Settings
- **Platform / Model:** Higgsfield Anime Studio (`animation_studio_video`)
- **Run ID:** `<run_id from get_preset_instructions("/anime-studio")>`
- **Style:** Modern TV Anime (`{"source": "higgsfield", "id": "modern_tv"}`)
- **Palette:** Omitted (faithful reference colors)
- **Direction:** Fight (`fight`) — `tempo` omitted (timed numbered shots)
- **Duration:** `<30 / 35 / 40 / 45>` seconds · **Shots:** `<5–6 for 30s / 7–8 for 35–40s / 8–9 for 45s>` (`4–7s` each)
- **Resolution:** `480p` draft (upgradeable via `model` + `draft_job_id` only, outer `run_id`/`folder_id` allowed, to `1080p` at `2.5 cr/s`)
- **Aspect Ratio:** `16:9` (center-third 9:16 safe) · **Frame Rate:** `24 fps`
- **Language:** Japanese (`ja`), audio enabled (`sound: true`)
- **Input Route:** `image_references` (OR `start_image` / `end_image` for a boundary-matched patch — never mix)
- **Quote Ref & Estimated Cost:** `<quote_ref>` — `<duration>` credits video (`1 cr/s` at 480p) + `<sheet_credits>` sheets (`~1.75 cr/sheet`)

## Character, Prop & Companion Sheet References (Visually Inspected)
- **`@image1` — <Fighter A> (`animation_studio_image`, `modern_tv`, empty hands):**
  - Higgsfield Job ID: `<job_id_1>` · Local file: `<path_to_sheet_1.png>`
- **`@image2` — <Fighter B> (`animation_studio_image`, `modern_tv`, empty hands):**
  - Higgsfield Job ID: `<job_id_2>` · Local file: `<path_to_sheet_2.png>`
- **`@image3` — <Signature Prop> (`animation_studio_prop`, `modern_tv`, isolated, no hands):** *(omit ONLY if unarmed brawl approved)*
  - Higgsfield Job ID: `<job_id_3>` · Local file: `<path_to_prop_sheet.png>`
- **`@image4` — <Living Companion> (`animation_studio_prop` for non-human companions, `animation_studio_image` for humanoids, `modern_tv`):** *(omit if none)*
  - Higgsfield Job ID: `<job_id_4>` · Local file: `<path_to_companion_sheet.png>`

## Signature Asset & Close-Up Quota Audit
- **Fighter A signature weapon/companion:** `<prop/companion + safe visual description>` → attached as `@imageN` (grip anchored to hand)
- **Fighter B signature weapon/companion:** `<prop/companion + safe visual description>` → attached as `@imageN`
- **Establishing CU — Fighter A:** Shot `<#>` (`CU/ECU`, face large, gaze right)
- **Establishing CU — Fighter B:** Shot `<#>` (`CU/ECU`, face large, gaze left)
- **Macro/Detail ECU:** Shot `<#>` (zero face + hand/foot mixing)
- **Impact-Frame Climax (single hardest hit only):** Shot `<#>`

## Verbatim Prompt (`<char_count>` / 5,000 chars)

```text
SOUND. No music. <ambient tone, 2–3 action-caused sfx, silence beat if any>.
REFERENCES. @image1 <Name A>. @image2 <Name B>. @image3 <Safe prop description>. @image4 <Safe companion description>. <single clean setting with left/center/right landmarks>. Empty except active subjects.
<duration>-second <comedic-action / dramatic> anime fight: <objective, obstacle, planted visual clue, dramatic turn>.
CHARACTERS. <NAME A> (@image1, left, looks right): <exact sheet cues, held prop/companion state, voice>. <NAME B> (@image2, right, looks left): <exact sheet cues, held prop/companion state, voice>.
EDITING. Keep exactly <3 / 5–6 / 7–8 / 8–9> shots at written times. Frame 1 is mid-action; final frame cuts on peak impact (or crisp ~0.8s snap-reaction CU). Chain load, contact, displacement, and reaction inside each 4–7s shot. Single-axis camera moves and hard cuts on motion. Lock L/R hand, key-light side, eye-angle, and scale contrast across CU↔medium cuts. Faces clear inside center third (31.6% width, 9:16 safe).
LOOK. Hand-drawn 2D modern TV anime cel style matching @image1 and @image2. Thin clean contour lines, clean flat cel fills, one simple shadow tone, <lighting cue per continuous scene>. Fluid sakuga on ones with smears and secondary motion; unobstructed silhouettes at contact. Reserve two B&W ink frames and one gold frame for Shot <#> only. Pure 2D cel animation; clean frame free of text, subtitles, or 3D shading.
SHOTS.
1 (0–5.0s) <Framing + action-first opening> ...
...
TALK. Japanese dialogue with accurate lip sync in Shots <list> (spoken while moving); closed mouths on thoughts; no captions or subtitles.
```

## Dialogue Translation (Japanese → English)
| Shot | Time | Speaker | Japanese | English Subtitle |
| --- | --- | --- | --- | --- |
| 1 | 0–5.0s | `<Speaker>` | `<Japanese>` | `"<English>"` |

## 3-Reviewer Audit Scores (`≥ 8/10` required across all 3)
- **Sakuga Action Director:** `__/10` — `<key fix applied>`
- **Anime Comedy & Character Writer:** `__/10` — `<key fix applied>`
- **Viral Shorts Editor:** `__/10` — `<key fix applied>`

## Gate B Hard-Stop Binary Pre-Flight Audit
- [ ] **Gate A Approved:** `<Sakuga _/10, Writer _/10, Shorts _/10 — all ≥ 8/10>`
- [ ] **Assets & Inspection:** `<sheets visually inspected; distinct prop/companion @imageN attached OR unarmed approved; zero suspender/held-weapon sheets; zero un-sheeted extras>`
- [ ] **Close-Up Quota:** `<Lead A CU Shot # (gaze R, hair/ornament locked); Lead B CU Shot # (gaze L, eye-angle/light matched); Macro ECU Shot # (zero face+hand/foot mix)>`
- [ ] **Action & Contact:** `<4–7s shots; load→contact→displacement→reaction; max 0–1 wide/30s; center third 31.6% width; L/R hand + length locked; companion clearance locked; weather/wetness steady; single impact-frame Shot #>`
- [ ] **Muted & Voice-Actor Timing:** `<readable muted; Japanese lines mid-motion ≤6–7 morae/s OR "No dialogue or captions."; ending-first clue pays off>`
- [ ] **Safety Hygiene:** `<zero franchise/spell names, alcohol/bar words, bare/strip/stripes/undress/choking/gagging/nose yank/ripping/violently/brawl/blood/gore/stab/wound/decapitate/splits/drown/underwater/foam geyser/sticky white goo/slime/explosion-on-face; positive phrasing>`
- [ ] **Preflight & `run_id`:** `<exact Python len(prompt) < 5,000 incl. line breaks; params.run_id set; estimate_image_cost + estimate_video_cost quoted>`

## Output Record
- **Status:** `<Pending / Rendering / Completed / Blocked & auto-refunded>`
- **Job ID:** `<job_id>`
- **Local File:** `<path_raw.mp4>`
- **Raw Video URL:** `<url>`
- **Subtitled + BGM Local File:** `<path_en_sub_bgm.mp4>`
- **BGM Track & Start Offset:** `<title / URL @ Xs>`
