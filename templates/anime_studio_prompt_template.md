# Official 8-Block Anime Studio Prompt Template

Copy, fill in the brackets, verify exact Python `len(prompt) < 5000` (aim `< 4,600`), and pass `params.run_id` from `get_preset_instructions("/anime-studio")`.

**Locked API settings:**
- `model`: `"animation_studio_video"`
- `direction`: `"fight"`
- `fps`: `24`
- `language`: `"ja"`
- `sound`: `true`
- `style`: `{"source": "higgsfield", "id": "modern_tv"}`
- `tempo`: **omit**
- `palette`: **omit**
- `resolution`: `"480p"` draft first (`1.0 cr/s`), then upgrade winner via `draft_job_id` alone (`2.5 cr/s`)

---

```text
SOUND. No music. <ambient tone, 2-3 action-caused sfx, and where sound drops out>.
REFERENCES. @image1 <Fighter A>. @image2 <Fighter B>. @image3 <Safe visual description of prop, no franchise/spell names>. @image4 <Safe visual description of companion>. <Single clean setting with left/center/right landmarks>. Empty except active subjects.
<duration>-second <comedic-action / dramatic> anime fight: <objective, obstacle, planted visual clue, dramatic turn>.
CHARACTERS. <NAME A> (@image1, left, looks right): <exact sheet outfit colors, held prop/companion state, voice>. <NAME B> (@image2, right, looks left): <exact sheet outfit colors, held prop/companion state, voice>. Damage stays once done. Nobody else anywhere.
EDITING. Keep exactly <3 / 5-6 / 7-8 / 8-9> shots at written times. Frame 1 is mid-action; final frame cuts on peak impact (or crisp ~0.8s snap-reaction CU). Chain load, contact, displacement, and reaction inside each 4-7s shot. Single-axis camera moves and hard cuts on motion. Lock L/R hand, key-light side, eye-angle, and scale contrast across CU-to-medium cuts. Faces clear inside center third (31.6% width, 9:16 safe).
LOOK. Hand-drawn 2D modern TV anime cel style matching @image1 and @image2. Thin clean contour lines, clean flat cel fills, one simple shadow tone, <lighting cue per continuous scene>. Fluid sakuga on ones with smears and secondary motion; unobstructed silhouettes at contact. Reserve two B&W ink frames and one gold frame for Shot <#> only. Pure 2D cel animation; clean frame free of text, subtitles, or 3D shading.
SHOTS.
1 (0-5.0s) <Framing + macro ECU or mid-action opening, exact grip anchored, load->contact->recoil->environment reaction>. <NAME A>: 「<Japanese line, <=6-7 morae/s, spoken mid-motion>」
2 (5.0-10.0s) <Dedicated single-character CU or reaction + counter exchange, bangs/ornament anchored, gaze direction locked>. <NAME B>: 「<Japanese line>」
3 (10.0-15.0s) <Escalated exchange / tactic fails / character NOTICES the planted clue>.
4 (15.0-20.0s) <Setup & reversal using the noticed counter>.
5 (20.0-25.0s) <Climax hit — single shot with 2 B&W ink + 1 gold impact frame, clear silhouettes, no dialogue after final blow>.
6 (25.0-30.0s) <Aftermath / crisp snap-reaction CU or peak-impact loop ending>.
TALK. Japanese dialogue with accurate lip sync in Shots <list> (spoken while moving); closed mouths on thoughts; no captions or subtitles.
```
