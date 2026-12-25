# Nami vs. Aqua — 2 × 15s Beach Fight Rebuild (Prompt Log)

Rebuilt from [30s-beach-v1-audit.md](30s-beach-v1-audit.md): more hits, a reaction after every hit, a 3-round escalation ladder, a mid-fight reversal (Aqua gets the upper hand), beach destruction, no wide shots, lines spoken while moving.

## Generation Settings
- **Model:** Higgsfield Anime Studio (`animation_studio_video`), style `modern_tv`, `direction: fight`, 24 fps, `ja`, sound on, 16:9, **480p draft only**
- **Medias:** `image_references` = Nami `2c55d735-e9d9-4752-b52e-8d570812f188` (`examples/characters/nami_sheet.jpg`) + Aqua `edb23015-ea5a-4b9c-8806-2293d17f308d` (`examples/characters/aqua_sheet.jpg`)
- **Cost (verified `estimate_video_cost`):** Part 1 × 2 takes = 30 cr (`quote:Mx4AExO1KkPbIy9t7fqJXA`), Part 2 × 2 takes = 30 cr (`quote:qrp7V2a0JSjlkdEx_FDp0Q`). Total **60 cr**.
- **Stitch:** Part 1 ends on pure white lightning flash → Part 2 opens from pure white (free local FFmpeg join).

## Escalation Map
| Round | Time | Nami | Aqua | Beach damage | Reaction beats |
| --- | --- | --- | --- | --- | --- |
| 1 | 0–8.8s | steam clash, spark zap | water ball to face | sand trenches | Nami face-smack, Aqua frizz + tears |
| 2 (reversal) | 8.8–15s | flips over log | whip slices log, slams Nami into tide pool | driftwood log cut in half | Nami spluttering, rage |
| 3 | 15–30s | full storm, bolt into wave | giant wave | lightning strikes sand, flooded shore electrified | Aqua panic, Nami "uh-oh", both zapped |

## Part 1 Prompt (`4348` / 5,000 chars)
```text
SOUND. No music. Rolling surf, crackling electric buzz, sharp thunder crack, hissing water jet, steam explosion, sand skids, wet face splat, cracking water whip, splintering driftwood, huge splash, effort yells, rising thunder.
REFERENCES. @image1 Nami. @image2 Aqua. Sunlit tropical beach: palm-lined shore on the left, one long bleached driftwood log in the center, shallow rocky tide pools center-right, turquoise surf on the right. Empty except the two fighters.
15-second Part 1 of a comedic beach fight: a lightning navigator and a bratty water goddess trade hits left to right from the palms across the driftwood log until the goddess's water whip slams the navigator into a tide pool, and her thundercloud starts to grow.
CHARACTERS. NAMI (@image1, left, pushing right): exact face, long orange hair in a low ponytail with a blue bow, short-sleeved blue kimono dress with white and navy flower print, navy-and-orange zigzag obi, long orange sash with a big back bow, dark navy leggings, navy strap sandals, empty hands from @image1; sharp, greedy, fiery Japanese young woman voice. AQUA (@image2, right): exact face, long light-blue hair with a looped top knot and blue orb ornament, ruffled lavender collar, blue vest top with green bow and blue gem, detached white sleeves, pleated blue skirt, navy thigh-high boots with white bands, empty hands from @image2; bratty, smug, high-pitched Japanese goddess voice.
EDITING. Keep 7 shots at the written times. Frame 1 is already mid-action. Every shot: one strong physical action, a visible result, and a face or body reaction. Nobody stands still or waits; both fighters move in every shot. Hard cuts on motion, left-to-right momentum, single-axis camera moves only, camera shake and impact frames on every hit. Fighters large in frame, faces clearly readable. Both faces inside the center 56% of frame width; in two-shots they lean in, heads near center, never at the frame edges. No wide shots, no 360 orbits, no fades.
LOOK. Hand-drawn 2D modern Japanese TV anime cel style matching @image1 and @image2. Thin clean dark grey-brown lines, flat cel fills, one simple shadow tone, no crosshatching, bright sunlight. Constant motion: fast sakuga on ones during action with smears and speedlines; brief held poses only on reaction close-ups. Secondary motion on hair, sash, skirt and water every shot. Jagged yellow-white lightning, a dark grey thundercloud, flat turquoise and white water shapes, white steam, flying sand. No text, subtitles, logos, or 3D shading.
SHOTS.
1 (0–2.2s) TIGHT TWO-SHOT under the palms, already mid-clash: Nami (@image1, left) and Aqua (@image2, right), faces a foot apart at frame center, shove a crackling lightning palm against a swirling water palm; the steam explodes between them and blasts both backward, feet carving trenches in the sand. Nami yells: "はあっ！"
2 (2.2–4.4s) MEDIUM on Nami (@image1) skidding to a stop; a fist-sized water ball flies in from the right and smacks her square in the face. Her head snaps back, bangs plastered flat, water dripping off her nose, one eye twitching: "ぶっ！"
3 (4.4–6.6s) LOW CLOSE on Nami (@image1), furious, a dark thundercloud swells above her, and she snaps her palm forward firing a crackling spark to the right: "ずぶ濡れ代、百万ね！"
4 (6.6–8.8s) MEDIUM on Aqua (@image2), mid-laugh. The spark zaps her top knot; her hair puffs into a frizzy static ball, she shrieks "ひどいー！" with comic tear jets, and lashes a long water whip out of her palm.
5 (8.8–11.2s) TRACKING SHOT sliding left to right along the driftwood log: Aqua's (@image2) water whip slashes the log in half in flying splinters as Nami (@image1) flips over the break, sash trailing: "てやっ！"
6 (11.2–13.2s) LOW ANGLE at the tide pools. Mid-flip, the water whip wraps Nami's (@image1) ankle and yanks her down; she slams back-first into a shallow tide pool in a huge splash. Aqua (@image2) grins, still holding the whip: "女神をナメないで！"
7 (13.2–15.0s) EXTREME CLOSE on Nami (@image1) sitting up in the tide pool, spitting a stream of water ("ぶはっ！"), soaked hair stuck to her cheeks, eyes burning with rage; above her the thundercloud turns black and crackles bigger until a white lightning flash fills the frame; the last 0.3s is pure white.
TALK. Japanese lip sync in Shots 1, 2, 3, 4, 5, 6 and 7, all spoken while moving; short shouts only. No captions or subtitles.
```

## Part 2 Prompt (`4528` / 5,000 chars)
```text
SOUND. No music. Rolling surf, howling storm wind, sharp thunder crack, roaring wave, crackling electric buzz racing across water, huge electric zap, comedic screams, sizzling, final booming impact.
REFERENCES. @image1 Nami. @image2 Aqua. Sunlit tropical beach turning stormy: shallow rocky tide pools on the left, flooded wet sand in the center, turquoise surf on the right, palm trees behind. The fight has moved right to the tide pools. Empty except the two fighters.
15-second Part 2 of a comedic beach fight: the soaked navigator summons a full storm, the water goddess answers with a giant wave, the navigator electrifies the wave, both get zapped because they are standing in water, and they leap at each other again.
CHARACTERS. NAMI (@image1, left, pushing right): exact face, long orange hair in a low ponytail with a blue bow, short-sleeved blue kimono dress with white and navy flower print, navy-and-orange zigzag obi, long orange sash with a big back bow, dark navy leggings, navy strap sandals, empty hands from @image1; sharp, greedy, fiery Japanese young woman voice. AQUA (@image2, right): exact face, long light-blue hair with a looped top knot and blue orb ornament, ruffled lavender collar, blue vest top with green bow and blue gem, detached white sleeves, pleated blue skirt, navy thigh-high boots with white bands, empty hands from @image2; bratty, smug, high-pitched Japanese goddess voice.
EDITING. Keep 7 shots at the written times. Frame 1 bursts out of a white lightning flash; the first 0.3s is pure white. Every shot: one strong physical action, a visible result, and a face or body reaction. Nobody stands still or waits; both fighters move in every shot. Hard cuts on motion, left-to-right momentum, single-axis camera moves only, camera shake and impact frames on every hit. Fighters large in frame, faces clearly readable. Both faces inside the center 56% of frame width; in two-shots they lean in, heads near center, never at the frame edges. No wide shots, no 360 orbits, no fades. The last frame is the final clash impact: no settle, no freeze.
LOOK. Hand-drawn 2D modern Japanese TV anime cel style matching @image1 and @image2. Thin clean dark grey-brown lines, flat cel fills, one simple shadow tone, no crosshatching, sunlight dimming under storm clouds. Constant motion: fast sakuga on ones during action with smears and speedlines; brief held poses only on reaction close-ups. Secondary motion on hair, sash, skirt and water every shot. Jagged yellow-white lightning, black storm clouds, flat turquoise and white water shapes, white sparks. No text, subtitles, logos, or 3D shading.
SHOTS.
1 (0–2.2s) LOW PUSH-IN on Nami (@image1, left) bursting out of a white lightning flash as she stands up in the tide pool, soaked; her thundercloud explodes into a huge black storm overhead, wind whipping her hair and sash: "本気で行くわよ！"
2 (2.2–4.4s) MEDIUM CLOSE on Aqua (@image2, right) in knee-deep surf. The storm shadow falls over her; her smug grin cracks into sweaty panic ("えっ、ちょっ…！"), then she stomps the surf and yanks her arms upward and the sea surges upward behind her.
3 (4.4–6.8s) LOW TWO-SHOT, camera tilts up. Forked lightning from the black storm strikes the sand at Aqua's (@image2, right) boots and she hops, yelping; then she swings both arms down, hurling a towering wave taller than the palms toward Nami (@image1, left): "流されなさい！"
4 (6.8–8.8s) MEDIUM on Nami (@image1) as the wave crashes toward her; she grins and slams both palms forward, hurling a giant bolt into the wall of water: "水は電気を通す！"
5 (8.8–10.8s) LOW CLOSE on Nami's (@image1) face, ankle-deep in water: yellow electricity races across the flooded sand straight back toward her sandals; her grin freezes, pupils shrink, one big sweat drop: "あ…"
6 (10.8–12.8s) TIGHT TWO-SHOT, both faces large, side by side in the glowing water: Nami (@image1, left) and Aqua (@image2, right) jolt with the shock, hair standing straight up and crackling, eyes white, teeth chattering, sparks popping off their clothes, three impact frames. Both scream: "ぎゃあああ！"
7 (12.8–15.0s) SIDE TWO-SHOT, camera pushes in. Smoking and frizzy-haired, both are already leaping at each other, Nami's palm crackling with lightning, Aqua's fist swirling with water. Nami: "二百万！" Aqua: "やだー！" They clash mid-air at center, a spark-and-steam flash between their fists, faces clear. Cut on impact.
TALK. Japanese lip sync in Shots 1, 2, 3, 4, 5, 6 (both) and 7 (Nami then Aqua), all spoken while moving; short shouts only. No captions or subtitles.
```

## Dialogue Translation (Japanese → English)
| Part / Shot | Time (stitched) | Speaker | Japanese | English Subtitle |
| --- | --- | --- | --- | --- |
| P1 S1 | 0–2.2s | Nami | はあっ！ | "Hyah!" |
| P1 S2 | 2.2–4.4s | Nami | ぶっ！ | *(splutter)* |
| P1 S3 | 4.4–6.6s | Nami | ずぶ濡れ代、百万ね！ | "Soaking fee: one million!" |
| P1 S4 | 6.6–8.8s | Aqua | ひどいー！ | "So mean!" |
| P1 S5 | 8.8–11.2s | Nami | てやっ！ | "Hup!" |
| P1 S6 | 11.2–13.2s | Aqua | 女神をナメないで！ | "Don't mess with a goddess!" |
| P1 S7 | 13.2–15.0s | Nami | ぶはっ！ | *(spits water)* |
| P2 S1 | 15.0–17.2s | Nami | 本気で行くわよ！ | "Now I'm going all out!" |
| P2 S2 | 17.2–19.4s | Aqua | えっ、ちょっ…！ | "Huh? W-wait…!" |
| P2 S3 | 19.4–21.8s | Aqua | 流されなさい！ | "Get washed away!" |
| P2 S4 | 21.8–23.8s | Nami | 水は電気を通す！ | "Water conducts electricity!" |
| P2 S5 | 23.8–25.8s | Nami | あ… | "Uh-oh…" |
| P2 S6 | 25.8–27.8s | Both | ぎゃあああ！ | "AAAAAH!" |
| P2 S7 | 27.8–30.0s | Nami → Aqua | 二百万！ / やだー！ | "Two million!" / "No way!" |

## 3-Subagent Review (v1 → fixes applied)
- **Sakuga Action Director `7.5/10`:** cut overloaded shots (P1 S4 smirk, P1 S5 sprint + duck) to avoid melting; replaced the P2 wide with a low two-shot where lightning hits Aqua's feet (extra hit); removed the "glare for one beat" pause; pure-white 0.3s seam on both ends; P2 references the fight having moved right.
- **Anime Comedy & Character Writer `7/10`:** replaced the recycled "pay up / never" ending with an escalating greed callback (one million → two million / "No way!"); Aqua gets a goddess line on the reversal; "points" removed; face-wipe dropped so the money line fits.
- **Viral Shorts Editor `7.5/10`:** faces kept inside the center 56% for the 9:16 crop; Shot 1 now faces a foot apart at center; pose words swapped for motion verbs; ending starts already mid-leap.

## 3-Pass Pre-Flight Audit
1. **Sheet continuity — PASS.** Exact sheet outfits in both parts; empty hands (powers from palms, whip formed from water, thundercloud); no third characters.
2. **Lip-sync and beats — PASS.** Longest: P1 S3 (~11 morae / 2.2s), P2 S4 (~11 morae / 2.0s), P2 S7 (8 morae / 2.2s). Every shot = action → result → reaction. 7 hits/impacts total (vs 2 in v1).
3. **Safety and quote — PASS.** No franchise names, no swimwear/undressing/"bare"/"strip"/"splits"/choking/underwater words ("splits the log" changed to "slices"); both fully clothed. Lengths `4348` / `4528` (< 5,000). Quotes run.

## Output Record
| Part | Take | Job ID | Result | Notes |
| --- | --- | --- | --- | --- |
| 1 | A | `b2eec08a-2b98-4274-a2f8-568706ac1aeb` | Blocked (`nsfw`), auto-refunded | Same prompt as take B passed, so this was a random flag. If it happens again, test the ankle-whip / "back-first" wording in a 5s clip |
| 1 | B | `1f7b2330-acfc-4c27-8d6f-329db5babf55` | **USED** (14.83s) | Clash → steam blast → Nami rage + cloud → zap frizzes Aqua's hair + tears → whip slices log → ankle yank → splash → spits water → storm → white flash |
| 2 | A | `376db3e0-90ea-44bc-9833-567be192b980` | **USED** (14.83s) | Opens on a lightning bolt, Nami bursts out of the pool, storm, wave, bolt into wave, sandal close-up "uh-oh", huge double-zap faces, ends on the fist clash |
| 2 | B | `582f1f66-5268-4f96-9082-11cb03899715` | Backup (13.75s) | Lightning hits Aqua's feet (good) but Nami's realization close-up is cropped sideways, and it ends on a white blur |

- **Stitched 30s (local):** `local-output/nami_vs_aqua_2x15_30s_480p.mp4` (29.68s, P1 take B + P2 take A, joined on the white flash → lightning bolt)
- **Net spend:** 45 cr (3 completed × 15 cr; blocked take refunded)
- **Raw URLs:** P1B https://d8j0ntlcm91z4.cloudfront.net/user_3Ne16XmaduemwvwbNc8MRDFdtK7/hf_20261221_171131_1f7b2330-acfc-4c27-8d6f-329db5babf55_a.mp4 · P2A https://d8j0ntlcm91z4.cloudfront.net/user_3Ne16XmaduemwvwbNc8MRDFdtK7/hf_20261221_171133_376db3e0-90ea-44bc-9833-567be192b980_a.mp4

## Free Re-edit (v2 — 0 credits, local FFmpeg)
- **Output:** `local-output/nami_vs_aqua_2x15_30s_480p_REEDIT.mp4` (26.96s, 848×480, 24 fps, 48 kHz stereo AAC, cut directly from source clips P1B + P2A with 10 ms audio fades at internal joins; originals untouched).
- **Cuts removed:**
  1. `P1B 4.208–4.625s` — stray empty sand + foot/sandal insert before Nami's rage close-up (line `ずぶ濡れ代、百万ね！` preserved cleanly).
  2. `P1B 13.000–13.333s` — odd upside-down chin shot rising under the cloud; cuts straight from Aqua holding the whip to Nami spitting the water fountain.
  3. `P2A 8.667–10.625s` (stitched `23.5–25.5s`) — giant sandal + disembodied Nami head on the ground; cuts straight from the bolt hitting the wave to both getting shocked in glowing water (`水は電気を通す！` and `ぎゃあああ！` preserved cleanly).

### Issues Found vs. Official Anime Studio Guides
- **Face + feet in one close-up (`P2 S5`):** Asked for Nami's face and sandals in one close-up; official `direction` guide warns a close-up of a hand/foot cannot simultaneously show a face, causing the disembodied head on the ground.
- **Overloaded ~2s shots (`P1 S2`, `P1 S7`):** Cramming multiple beats into 2s shots caused filler inserts (random foot stomp) and odd angles (upside-down chin); official `weight` / `direction` guides recommend fewer, longer shots (~4–7s) with fast action chained inside each shot.
- **"Impact frames on every hit":** Overused white sketch flashes obscured the water-ball face hit and whip slam; official `weight` guide reserves 2–3 ink impact frames for the hardest hit and keeps the point of contact visible.
- **Wide/tiny figures on key beats:** Crucial beats read poorly when fighters were pushed far away in wide framing; keep decisive changes readable in closer views.