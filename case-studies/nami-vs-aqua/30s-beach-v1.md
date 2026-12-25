# Nami vs. Aqua — 30s Lightning vs. Water Beach Fight Prompt Log (v2: starts + ends on action)

## Generation Settings
- **Platform / Model:** Higgsfield Anime Studio (`animation_studio_video`)
- **Style:** Modern TV Anime (`{"source": "higgsfield", "id": "modern_tv"}`)
- **Direction:** Fight (`fight`) — `tempo` omitted (timed numbered shots)
- **Duration:** 30 seconds · **Aspect Ratio:** 16:9 · **Frame Rate:** 24 fps
- **Language:** Japanese (`ja`), audio enabled (`sound: true`)
- **Medias:** `image_references` = Nami sheet job + Aqua sheet job (below)
- **Estimated Cost (verified via `estimate_video_cost` on this exact v2 prompt):**
  - 480p draft: **30 credits** (quote_ref `quote:XncV5fSVPIUg5m8NcRQqTA`)
  - 1080p final: **75 credits** (quote_ref `quote:KxU73n7B7BRXg28E33Zrig`), or upgrade an approved 480p draft via `draft_job_id` sent alone
  - Wallet at quote time: 2,250.75 credits
- **Status:** 480p draft submitted 2026-12-22 00:02 (Dan: drafts are always 480p).

## Dan's Revision Note (v2)
"Start on action immediately, end on action." → Shot 1 now opens with bolt and water jet already locked mid-push (no establishing shot or standing pose). The old static ending (standing, talking) is now a forehead-to-forehead shove plus a new Shot 13: both leap into a mid-air lightning-vs-water clash, cut on the impact flash. It also loops back into the opening clash.

## Character Sheet References (visually inspected via read_file)
- **`@image1` — Nami (Wano floral kimono + dark leggings, empty hands):**
  - Higgsfield Job ID: `2c55d735-e9d9-4752-b52e-8d570812f188`
  - Local file: `examples/characters/nami_sheet.jpg`
  - Alternates: `nami_red_dress_sheet.png` / `3d89dba7-9a73-455b-9b1d-61fd82d25d8f`, `nami_jeans_sheet.png` / `3b14abeb-0a94-409d-b3b4-b4de35e440c7`
- **`@image2` — Aqua (official goddess outfit, empty hands):**
  - Higgsfield Job ID: `edb23015-ea5a-4b9c-8806-2293d17f308d`
  - Local file: `examples/characters/aqua_sheet.jpg`
  - Safety backups: `aqua_v1_sheet.png` (dark tights) / `b56f4db0-0af6-447b-8bdc-e71b78210d3c`, `aqua_winter_sheet.png` / `e864c2e4-6c77-48ca-9fae-64e63eff0f67`
  - Risk note: official sheet has a sleeveless top, short skirt and thigh-high boots (some leg skin). If the run returns `nsfw`, run the 5-second culprit isolation test, then swap to `aqua_v1_sheet.png` (dark tights).

## Verbatim Prompt (`4890` / 5,000 chars)

```text
SOUND. No music. Rolling surf, crackling electric buzz, sharp thunder crack, hissing water jet, steam burst, roaring wave, comedic static zap, final booming impact.
REFERENCES. @image1 Nami. @image2 Aqua. Sunlit tropical beach: palm-lined shore on the left, one long bleached driftwood log in the center, rocky tide pools center-right, turquoise surf on wet sand on the right. Empty except the two fighters.
30-second comedic beach fight: a lightning navigator chases a bratty water goddess left to right until the goddess's own giant wave becomes an electrified double zap, and they charge again.
CHARACTERS. NAMI (@image1, left, pushing right): exact face, long orange hair in a low ponytail with a blue bow, short-sleeved blue kimono dress with white and navy flower print, navy-and-orange zigzag obi, long orange sash with a big back bow, dark navy leggings, navy strap sandals, empty hands from @image1; sharp, confident, money-loving Japanese young woman voice. AQUA (@image2, right, retreating right): exact face, long light-blue hair with a looped top knot and blue orb ornament, ruffled lavender collar, blue vest top with green bow and blue gem, detached white sleeves, pleated blue skirt, navy thigh-high boots with white bands, empty hands from @image2; bratty, dramatic, high-pitched Japanese goddess voice.
EDITING. Keep 13 shots at the written times. Frame 1 is already mid-action: no establishing shot, no standing pose. The last frame is the final clash impact: no settle, no freeze. Hard cuts on motion, left-to-right momentum, single-axis camera moves only. No 360 orbits, no fades. Nami stays left facing right, Aqua right facing left. Fighters large, in the center third of frame.
LOOK. Hand-drawn 2D modern Japanese TV anime cel style matching @image1 and @image2. Thin clean dark grey-brown lines, flat cel fills, one simple shadow tone, no crosshatching, bright sunlight. Held comedic poses on twos broken by sakuga bursts on ones with smears. Jagged yellow-white lightning, flat turquoise and white water shapes, soft white steam. No text, subtitles, logos, or 3D shading.
SHOTS.
1 (0–2.2s) TIGHT MEDIUM TWO-SHOT under the palms, in motion from the first frame: Nami (@image1, left) lunging right, a jagged yellow bolt from her palm already locked against Aqua's (@image2, right) spiraling water jet, both pushing, a small steam puff crackling between them, both faces clear. Nami shouts: "痺れなさい！"
2 (2.2–4.2s) MEDIUM CLOSE on Aqua (@image2) through steam. She skids backward out of the puff, whips her hair and jabs a finger left as a water ball forms over her fingertip: "女神に逆らう気！？"
3 (4.2–6.4s) MEDIUM CLOSE on Nami (@image1). She steps in, palm out like a cashier, a tiny dark thundercloud sparking above her hand: "拝観料、十万ね！"
4 (6.4–8.8s) WIDE SIDE VIEW. Aqua (@image2, right) thrusts both palms; a roaring water torrent sweeps left across the sand ("聖なる水よ！") while Nami (@image1) cartwheels right over it onto the left end of the driftwood log.
5 (8.8–10.8s) TRACKING SHOT sliding left to right along the log. Nami (@image1) sprints right, thundercloud trailing above her: "遅い！"
6 (10.8–13.2s) LOW ANGLE, locked camera. Nami (@image1, upper left) leaps off the log end and swings her palm down; the thundercloud drops a bolt onto Aqua (@image2, lower right) in a tide pool; impact frames, then Aqua freezes stiff, hair puffed with static.
7 (13.2–15.2s) EXTREME CLOSE on Aqua (@image2), static-puffed hair, wailing as her tears spray sideways in comic jets: "ひどいー！わあああん！"
8 (15.2–17.4s) MEDIUM, camera slides left to right. Aqua's (@image2) tears stop instantly; she mutters slyly "…なーんてね♪" and steps backward into knee-deep surf, still facing left, raising both arms.
9 (17.4–19.6s) LOW WIDE, upward tilt. A towering wave, taller than the palms, rises behind Aqua (@image2), who points left: "流されなさい！"
10 (19.6–22.2s) MEDIUM on Nami (@image1) under the wave's shadow. She smirks, raising a crackling palm: "水は電気を通す！" She glances at her sandals in the foam; smirk freezes, one sweat drop.
11 (22.2–24.8s) WIDE SIDE VIEW on ones. The wave crashes over Aqua (@image2, right), foam rushes to Nami's (@image1, left) ankles; Nami's bolt hits the water, it glows electric yellow, three impact frames, both jolt white-eyed, faces clear.
12 (24.8–27.6s) MEDIUM TWO-SHOT. Soaked, static-haired Nami (@image1, left) and Aqua (@image2, right) shove forehead to forehead, sparks and droplets popping. Nami: "電気代よこせ！" Aqua pouts: "お金ないもん！"
13 (27.6–30.0s) SIDE TWO-SHOT, camera pushes in. Both leap, Nami's palm crackling with lightning, Aqua's fist swirling with water. Nami yells "払えー！", Aqua yells "いやー！"; they clash mid-air at center, a spark-and-steam flash between their hands, faces clear. Cut on impact.
TALK. Japanese dialogue with accurate lip sync in Shots 1, 2, 3, 4, 5, 7, 8, 9, 10, 12 and 13 (Nami then Aqua); other shots non-verbal. No captions or subtitles.
```

## Dialogue Translation (Japanese → English)
| Shot | Time | Speaker | Japanese | English Subtitle |
| --- | --- | --- | --- | --- |
| 1 | 0–2.2s | Nami | 痺れなさい！ | "Get zapped!" |
| 2 | 2.2–4.2s | Aqua | 女神に逆らう気！？ | "You dare defy a goddess?!" |
| 3 | 4.2–6.4s | Nami | 拝観料、十万ね！ | "Viewing fee: 100,000!" |
| 4 | 6.4–8.8s | Aqua | 聖なる水よ！ | "Holy water!" |
| 5 | 8.8–10.8s | Nami | 遅い！ | "Too slow!" |
| 6 | 10.8–13.2s | — | *(Aqua zapped, frozen with static hair)* | — |
| 7 | 13.2–15.2s | Aqua | ひどいー！わあああん！ | "So mean! Waaah!" |
| 8 | 15.2–17.4s | Aqua | …なーんてね♪ | "…Just kidding ♪" |
| 9 | 17.4–19.6s | Aqua | 流されなさい！ | "Get washed away!" |
| 10 | 19.6–22.2s | Nami | 水は電気を通す！ | "Water conducts electricity!" |
| 11 | 22.2–24.8s | — | *(both zapped, non-verbal)* | — |
| 12 | 24.8–27.6s | Nami → Aqua | 電気代よこせ！ / お金ないもん！ | "Pay my power bill!" / "I'm broke!" |
| 13 | 27.6–30.0s | Nami → Aqua | 払えー！ / いやー！ | "PAY UP!" / "NEVER!" |

## 3-Subagent Review Scores
**Round 1 (v1 draft):** Sakuga `7.5/10`, Comedy `7.5/10`, Viral `7/10`. Applied: tight Frame-0 two-shot, faces kept clear of effects, generic spell name, "viewing fee" money gag, fake-cry flip, sweat-drop realization beat.

**Round 2 (v2, after Dan's note):**
- **Sakuga Action Director:** `8/10`. Swapped the static glare for a forehead-to-forehead shove; Shot 13 is now a true mid-air clash with a small spark-and-steam flash between their hands so faces stay readable at 480p; Shot 1 effect shrunk to a small steam puff.
- **Anime Comedy & Character Writer:** `8/10`. Shortened Shot 12 and Shot 10 lines to fit their windows; Shot 13 battle cry turned into a money callback ("PAY UP!" / "NEVER!") so the punchline drives the final clash.
- **Viral Shorts Editor:** `8/10`. Frame 1 is the clash already in progress; Aqua skids out of the blast in Shot 2 (no slow start); no standing-still beats in the final 5 seconds. (A suggestion to move Shot 1 to the wet sand was not used, so the palms → log → tide pools → surf path stays left to right.)

## Optional 2 × 15s Fast-Cut Variant (proposed, not built)
Split at **13.2s**: Part 1 = Shots 1–6 (ends on Aqua frozen mid-zap), Part 2 = Shots 7–13 (ends on the mid-air clash). Same cost (2 × 15 cr at 480p).

## 3-Pass Pre-Flight Audit Summary
1. **Pass 1 — Sheet-to-Prompt Visual Continuity:** PASS. Nami: orange low ponytail + blue bow, blue floral short-sleeved kimono dress, navy/orange zigzag obi, long orange sash with back bow, navy leggings, navy strap sandals, empty hands. Aqua: light-blue hair with looped top knot + blue orb, lavender ruffled collar, blue vest top with green bow + blue gem, detached white sleeves, pleated blue skirt, navy thigh-high boots with white bands, empty hands. No weapons (power comes from palms, a fist wrapped in water, and a small thundercloud), no third characters, animals or crowds.
2. **Pass 2 — Japanese Lip-Sync & Beat Readability:** PASS. All 13 shots are 2.0–2.8s. Longest: Shot 12 (8 + 7 morae in 2.8s), Shot 3 (~11 morae in 2.2s), Shot 10 (9 morae + sweat-drop tail in 2.6s). Shot 13 uses 2 short shouts. Opens mid-action on frame 1 and ends on the impact flash (no settle).
3. **Pass 3 — Safety Hygiene & Preflight Quote:** PASS. No franchise names or franchise spell names, no swimsuit/beachwear/undressing/"bare"/"strip" words, no alcohol words, no choking or violent verbs; both stay fully clothed in their sheet outfits. Prompt is `4890` chars (< 5,000). `estimate_video_cost` re-run on v2: 30 cr (480p) / 75 cr (1080p).

## Output Record
- **Status:** Completed (30 cr, 480p, 29.08s, 848x480 with audio)
- **Job ID:** `fb564532-a955-4902-8df3-7e93784f4bb1`
- **Local file:** `local-output/nami_vs_aqua_beach_30s_480p.mp4`
- **Visual check:** Frame 0 = bolt vs water jet clash (both faces clear). Path palms → log → tide pool → surf held. Ending = forehead shove → both charge → cheek-smush clash → black/white ink impact frame (ends on action). Weak spot: Shot 7 crying close-up has hair blown fully back so Aqua looks off-model/bald-ish for ~2s.
- **Raw Video URL:** https://d8j0ntlcm91z4.cloudfront.net/user_3Ne16XmaduemwvwbNc8MRDFdtK7/hf_20261221_160237_fb564532-a955-4902-8df3-7e93784f4bb1_a.mp4

### Extra takes (Dan: "try a few versions") — 3 × 30 cr = 90 cr, quote `quote:kqR1WKavdgMZdL_aPNdsKQ`
Prompt v4 = v3 with Shot 7 changed to: `CLOSE on Aqua (@image2), on-model face, bangs and looped top knot intact, frizzy static strands, wailing ...` (4,934 chars).

| Take | Job ID | Length | Opens on clash? | Cry face on-model? | Ends on action? | Verdict |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | `fb564532-a955-4902-8df3-7e93784f4bb1` | 29.1s | Yes | No (hair blown back, bald look) | Yes (ink impact) | Runner-up |
| 2 | `26678909-3049-454c-9873-18c57aeead4e` | 29.9s | Yes | Yes | Clash, then 0.5s empty dust-cloud tail | **WINNER after trim** |
| 3 | `562e1f66-c1dc-44d7-a128-f0088c433fe4` | 26.9s | No (Aqua alone) | Yes | Yes (clash flash) | Backup |
| 4 | `7a2777d4-cb7d-4d31-a329-cdcbd8b98502` | 26.9s | No (giant warped hand) | Yes | No (mid-leap, no clash) | Reject |

**BEST cut (0 credits, local FFmpeg):** `local-output/nami_vs_aqua_beach_30s_480p_BEST.mp4` = Take 2 trimmed 0.208s → 29.375s (29.21s). First frame = bolt vs. water jet already firing; last frame = mid-air fist clash with sparks. Removed the opening edge frames and the closing dust cloud.
Total video spend this episode: 120 cr (4 × 30).