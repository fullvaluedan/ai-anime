# Guide 06 — 3-Reviewer Audit & Binary Pre-Flight Gate

Never spend video credits on a first draft. Both **Gate A** (3 independent reviewers) and **Gate B** (hard-stop binary checklist) must pass before calling `estimate_video_cost` or generating video.

---

## Gate A — 3-Reviewer Blind Audit (`≥ 8/10` Required From All 3)

Run 3 focused reviews (or separate fresh subagents in parallel) on every script:

1. **Sakuga Action Director (`/10`)**
   - `4–7s` pacing (no crowded micro-cuts, no travel filler)
   - 4-part impact (`load → contact → displacement → reaction`)
   - Unobstructed contact silhouettes + single impact-frame climax
   - Locked L→R 180° axis, gaze lines, hand/weapon continuity, zero morph risk
2. **Anime Comedy & Character Writer** *(or Dramatic Story Writer)* **`(/10)`**
   - Iconic character traits, moves, props, and expressive CU personality
   - Real causal turn (`Setup → Tactic fails → Notice counter → Use counter → Aftermath`)
   - Escalation ladder + zero recycled gags or text-dependent jokes
   - Natural Japanese lines (`≤ 6–7 morae/s`, spoken mid-motion, zero lines post-climax)
3. **Viral Shorts Editor (`/10`)**
   - Frame-0 mid-action hook (zero empty standing intros)
   - Mandatory Close-Up Quota hit
   - Center-third (`31.6%` width) 9:16 vertical crop safety
   - Zero dead retention dips + strong ending payoff / seamless loop

Apply the top fixes and re-score until **all 3 hit `≥ 8/10`**. Record all scores in your project log (`templates/prompt_log_template.md`).

---

## Gate B — Hard-Stop Binary Pre-Flight Gate

**STOP** before spending credits unless **every** box is verified with concrete proof:

- [ ] **Gate A Approved:** All 3 reviewer scores `≥ 8/10` logged.
- [ ] **Assets Visually Inspected:** Every `@image1+` sheet inspected; distinct prop/companion sheets attached (`animation_studio_prop` for non-human companions) **OR** unarmed brawl approved; zero suspender/held-weapon character sheets; zero un-sheeted extras.
- [ ] **Close-Up Quota:** Lead A CU `Shot #` (gaze R, hair/ornament locked) + Lead B CU `Shot #` (gaze L, opposing eye-angle/light matched) + Macro ECU `Shot #` (zero face+hand/foot mix).
- [ ] **Action & Contact:** `4–7s` shots (`load → contact → displacement → reaction`); max `0–1` wide shot per 30s; faces inside center third (`31.6%` width); L/R hand + weapon length locked; companion clearance locked; weather/wetness steady; single impact-frame climax `Shot #`.
- [ ] **Muted & Voice-Actor Check:** Reads clearly muted; Japanese lines mid-motion `≤ 6–7 morae/s` (or `No dialogue or captions.` for silent duels); ending-first clue pays off.
- [ ] **Safety Hygiene:** Zero franchise/spell names; zero alcohol/bar words (`bar`, `tavern`, `pub`, `ale`, `beer`, `rum`, `booze`, `drunk`, `keg`, `mug`, `foaming mugs`); zero banned terms (`bare`, `bare-headed`, `strip`, `stripes`→`bands`, `undress`, `choking`, `gagging`, `nose yank`, `ripping`, `violently`, `brawl`, `blood`, `gore`, `stab`, `wound`, `decapitate`, `splits`→`slices`, `drown`, `underwater`, `foam geyser`, `sticky white goo`, `slime`, `explosion` on faces); positive phrasing everywhere else.
- [ ] **Preflight & `run_id`:** Exact Python `len(prompt) < 5000` (including line breaks); `params.run_id` set (not `preset_session_id`); cost quoted for both `480p` draft and `1080p` final.
