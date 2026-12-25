# Kazuma vs. Usopp — Fast-Cut 2×15s Village Market Fight Prompt Log (24 Shots, ~1.25s/Shot)

## Generation Settings
- **Platform / Model:** Higgsfield Anime Studio (`animation_studio_video`)
- **Mode:** Fast-Cut 2×15s Split (`Part 1: 0–15s` + `Part 2: 15–30s`, stitched locally via FFmpeg)
- **Style:** Modern TV Anime (`modern_tv`)
- **Direction:** Fight (`fight`)
- **Resolution:** 480p draft (`15 cr` × 2 parts = `30 cr` per full 30s option; `2 takes each` = `60 cr` total)
- **Aspect Ratio:** 16:9 · **Frame Rate:** 24 fps · **Language:** Japanese (`ja`), audio enabled

## Character Sheet References (Verified Passing)
- **`@image1` — Kazuma (Modern TV Anime):** `ac1b9e09-95b9-40df-8e79-4528ca58986a` (`examples/characters/kazuma_sheet.jpg`)
- **`@image2` — Usopp Streetwear (Modern TV Anime):** `7b9287de-3acb-4b37-9527-28f4188c2f30` (`examples/safety-before-after/usopp_passed_streetwear_empty_hands.jpg`)

## Part 1 Prompt (0–15s · 12 Shots · ~1.25s avg)
```text
SOUND. No music. Tearing cabbage leaves, loud rubber-band twang, roaring pressurized water jet, splashing purple berries, rolling wooden cart crash, barrel splinters, glowing magic chime, fast whoosh, chaotic Japanese shouting.
REFERENCES. @image1 Kazuma. @image2 Usopp. Sunlit fantasy village market lane in golden afternoon sun: timber-and-thatch cottages, pastel cloth bunting, overflowing green cabbage cart on left, purple berry crates center-left, wet cobblestones in center, overhead striped canvas awning spanning the lane. Empty except both fighters.
15-second rapid-fire slapstick anime fight opening across a fantasy village market over one giant prize cabbage, ending on a magic Steal green flash.
CHARACTERS. KAZUMA (@image1, left): exact face, spiky brown hair, teal gold-trimmed cape, white laced tunic, grey sleeves, brown belt, dark grey trousers, brown boots from @image1; deadpan Japanese teen voice. USOPP (@image2, right): exact face, wide white eyes, long nose, thick lips, goatee, curly black hair, white floppy sun hat, orange ear headphones, orange neck goggles, mustard zip hoodie over dark green tee, charcoal joggers, brown sneakers, striped wristband from @image2; loud boastful Japanese teen voice.
EDITING. Keep 12 rapid shots at written times (~1.25s each). Snappy hard cuts on motion, fast sakuga on ones, left-to-right kinetic velocity, single-axis moves only. Zero held pauses, no 360 orbits, no fades.
LOOK. Hand-drawn 2D modern Japanese TV anime cel style matching @image1 and @image2. Thin clean dark grey-brown contour lines, smooth flat cel fills, one simple shadow tone, no crosshatching, sunlit painted borderless village backgrounds, fine grain. Bold speedlines and impact smears. Bright red rubber band, cobalt-blue water jet, purple berry splashes, green cabbages, bright gold-wood slingshot with red bands, vivid emerald magic sparks. No text, subtitles, logos, or 3D shading.
SHOTS.
1 (0–1.2s) TIGHT TWO-SHOT mid-action. Kazuma (@image1, left) and Usopp (@image2, right) yank opposite sides of one giant green cabbage with tearing leaves and speedlines; Kazuma snaps deadpan: "俺のだ！"
2 (1.2–2.5s) LOW CLOSE on Usopp (@image2, right). Grinning wildly, he stretches a thick bright-red rubber band huge across the lens yelling: "輪ゴム！"
3 (2.5–3.5s) FAST WHIP-PAN LEFT on ones. A thick glowing bright-red rubber-band smear zips hard left across the lane.
4 (3.5–4.7s) MEDIUM CLOSE on Kazuma (@image1, left). The red band flicks his cheek; silent furious eye-twitch as he throws both palms forward into fighting stance.
5 (4.7–5.9s) FAST WHIP-PAN RIGHT on ones. Kazuma (@image1) blasts a roaring cobalt-blue water jet off-frame right shouting: "ウォーター！"
6 (5.9–7.3s) FAST TRACKING SHOT RIGHT. The cobalt torrent launches Usopp (@image2) off his feet hugging the giant green cabbage like a surfboard straight through bursting purple berry crates.
7 (7.3–8.6s) MEDIUM-LOW on Usopp (@image2, right). Lightly berry-splashed Usopp pops up outraged yelling "ずるいぞ！" and kicks a cabbage-loaded wooden produce cart hard left.
8 (8.6–9.6s) FAST FLOOR TRACK LEFT on ones. The rolling wooden cart rockets left across wet cobbles with green cabbages bouncing upward.
9 (9.6–10.9s) HIGH STATIC ANGLE. Kazuma (@image1, left) springs deftly onto a tall wooden crate as the rolling cart smashes a wooden barrel underneath him in flying splinters.
10 (10.9–12.2s) LOW PUSH-IN on Usopp (@image2, right). Already holding up a bright gold-wood slingshot with thick red bands aimed left, Usopp boasts fiercely: "必殺…！"
11 (12.2–13.6s) DUTCH-ANGLE CLOSE on Kazuma (@image1, left). Smirking deadpan atop the crate, he snaps glowing emerald fingers right interrupting him: "スティール！"
12 (13.6–15.0s) FAST WHIP-PAN LEFT on ones. A vivid emerald magic tether snatches the gold-wood slingshot straight left out of Usopp's (@image2) shocked hands, whipping across into a full-frame bright emerald light smear.
TALK. Crisp Japanese lip-sync shouts in Shots 1, 2, 5, 7, 10, and 11; Shots 3, 4, 6, 8, 9, and 12 non-verbal action/reactions only. No captions or subtitles.
```

## Part 2 Prompt (15–30s · 12 Shots · ~1.25s avg)
```text
SOUND. No music. Emerald magic snap, palm slap on puddle, cracking electric ice, frantic sneaker skids, smashing watermelons, slingshot twang, snapping awning rope, heavy canvas boing, mid-air comic collision, bouncing cabbage avalanche, hay wagon crash, cabbage bonk, Japanese shouting.
REFERENCES. @image1 Kazuma. @image2 Usopp. Sunlit fantasy village market lane in golden afternoon sun: timber-and-thatch cottages, pastel cloth bunting, wet cobblestones in center, wide striped canvas awning spanning overhead across the lane, stacked striped watermelons center-right, tall wooden hay wagon far right. Empty except both fighters.
15-second rapid-fire slapstick anime fight finale continuing from a bright emerald flash as Kazuma catches a stolen slingshot, freezes the lane, backfires the awning, and both crash into a hay wagon.
CHARACTERS. KAZUMA (@image1, left): exact face, spiky brown hair, teal gold-trimmed cape, white laced tunic, grey sleeves, brown belt, dark grey trousers, brown boots from @image1; deadpan Japanese teen voice. USOPP (@image2, right): exact face, wide white eyes, long nose, thick lips, goatee, curly black hair, white floppy sun hat, orange ear headphones, orange neck goggles, mustard zip hoodie over dark green tee, charcoal joggers, brown sneakers, striped wristband from @image2; loud boastful Japanese teen voice.
EDITING. Keep 12 rapid shots at written times (~1.25s each). Snappy hard cuts on motion, fast sakuga on ones, left-to-right domino momentum, single-axis moves only. Zero held pauses, no 360 orbits, no fades.
LOOK. Hand-drawn 2D modern Japanese TV anime cel style matching @image1 and @image2. Thin clean dark grey-brown contour lines, smooth flat cel fills, one simple shadow tone, no crosshatching, sunlit painted borderless village backgrounds, fine grain. Bold speedlines and impact smears. Vivid emerald flash, electric-cyan ice, bright green cabbages, bright gold-wood slingshot with red bands, striped watermelons, golden straw. No text, subtitles, logos, or 3D shading.
SHOTS.
1 (0–1.1s) TIGHT CLOSE on Kazuma (@image1, left). Emerging straight from a bright emerald light smear, the stolen bright gold-wood slingshot with red bands smacks cleanly into Kazuma's open palm as he smirks.
2 (1.1–2.3s) LOW PUSH-IN on Kazuma (@image1, left). Dropping fast, he slaps his other palm into the wet cobblestone puddle yelling: "フリーズ！"
3 (2.3–3.2s) FAST FLOOR TRACK RIGHT on ones. Jagged electric-cyan ice spikes race hard right across the wet cobblestones in sharp frost bursts.
4 (3.2–4.5s) FAST SIDE TRACK RIGHT on ones. Usopp (@image2, right) loses footing on the glowing cyan ice, sneakers pedaling wildly in mid-air screaming: "うわぁぁ！"
5 (4.5–5.7s) LOW WIDE by right stalls. Usopp (@image2) rockets backward into towering stacked striped watermelons, blasting green-and-red chunks skyward.
6 (5.7–6.9s) MEDIUM CLOSE on Kazuma (@image1, left). Jamming a giant green cabbage awkwardly into the stolen gold-wood slingshot, Kazuma grins wildly yelling: "食らえ！"
7 (6.9–8.0s) FAST UPWARD TILT on ones. The giant cabbage rockets crookedly skyward, whizzing past Usopp (@image2) and snapping the thick overhead striped awning rope in a bright yellow spark.
8 (8.0–9.2s) DYNAMIC LOW-TO-HIGH SNAP ANGLE across the lane. The overhead striped canvas awning drops taut onto Kazuma (@image1, left) like a giant slingshot trampoline, rocketing him hard right across the lane.
9 (9.2–10.4s) FAST TRACK RIGHT — IMPACT. Airborne Kazuma (@image1) collides head-on with Usopp (@image2) mid-air—flashing three crisp anime impact frames (black on white, white on teal-gold, rough ink radial sketch).
10 (10.4–11.6s) FAST WIDE PAN RIGHT on ones. A roaring avalanche of bouncing green cabbages sweeps both tumbling fighters left-to-right across the sunlit lane.
11 (11.6–12.9s) LOW WIDE on far right. Both fighters slam straight into the tall wooden hay wagon in a huge golden straw burst.
12 (12.9–15.0s) TIGHT LOW TWO-SHOT by wrecked hay wagon. Already poking out of the straw, dusted Kazuma (@image1, left) and lightly berry-smudged Usopp (@image2, right) glare as one pristine green cabbage bonks cleanly between them; both eyes widen and they instantly lunge to grab it shouting together: "俺のだ！"
TALK. Crisp Japanese lip-sync shouts in Shots 2, 4, 6, and 12 (both together); other shots non-verbal action/reactions only. No captions or subtitles.
```

## Dialogue Translation (Japanese → English)
| Part / Shot | Time | Speaker | Japanese | English Subtitle |
| --- | --- | --- | --- | --- |
| P1 S1 | 0–1.2s | Kazuma | `俺のだ！` | "Mine!" |
| P1 S2 | 1.2–2.5s | Usopp | `輪ゴム！` | "Rubber band!" |
| P1 S5 | 4.7–5.9s | Kazuma | `ウォーター！` | "Water!" |
| P1 S7 | 7.3–8.6s | Usopp | `ずるいぞ！` | "No fair!" |
| P1 S10 | 10.9–12.2s | Usopp | `必殺…！` | "Secret move—!" |
| P1 S11 | 12.2–13.6s | Kazuma | `スティール！` | "Steal!" |
| P2 S2 | 16.1–17.3s | Kazuma | `フリーズ！` | "Freeze!" |
| P2 S4 | 18.2–19.5s | Usopp | `うわぁぁ！` | "Waaah!" |
| P2 S6 | 20.7–21.9s | Kazuma | `食らえ！` | "Take this!" |
| P2 S12 | 27.9–30.0s | Both | `俺のだ！` | "Mine!" |

## 3-Subagent Review & 3-Pass Audit Summary
- **Sakuga Action Director (Angles 8.5 / Speed 8 / Momentum 9):** Added whip-match emerald flash seam (`P1 S12 → P2 S1`), upgraded slingshot to bright gold-wood with thick red bands (already raised in `P1 S10`), widened `P1 S7` to Medium-Low, locked `P1 S9` to High Static, spanned overhead awning across the full lane (`P2 S7–S8`).
- **Anime Comedy Writer (8.5/10):** Split `P1 S4`→`S5` audio so `"ウォーター！"` hits cleanly on the water jet, upgraded `P1 S10` to `"必殺…！"` cut off mid-boast by `"スティール！"`, trimmed `P1 S7` to `"ずるいぞ！"`, and closed `P2 S12` with full-circle callback `"俺のだ！"`.
- **Viral Shorts Editor (Momentum 9/10):** Flash-masked 15.0s stitch with full-frame emerald light smear, trimmed travel beats (`P1 S3`, `P1 S8`, `P2 S3`) to ~0.9–1.0s to give finale `P2 S12` a full `2.1s` to land and loop seamlessly back into `P1 S1`.
- **Safety Hygiene Pass:** Zero franchise names, zero bar/alcohol words, zero `"bare"` / `"splits"` / `"violently"` / clothing removal; Steal grabs the held gold-wood slingshot cleanly.

## Output Record
- **Status:** Completed (1× Part 1 + 1× Part 2 completed = **30 credits net**; the other 2 takes were blocked & auto-refunded for 0 credits)
- **Part 1 Take A (COMPLETED):** `402c4f22-1af2-4da9-ac24-bee4b2b23e1c` — https://d8j0ntlcm91z4.cloudfront.net/user_3Ne16XmaduemwvwbNc8MRDFdtK7/hf_20261221_143308_402c4f22-1af2-4da9-ac24-bee4b2b23e1c_a.mp4
- **Part 1 Take B:** `5aab7153-fbfc-4d55-9a60-58653619de4f` (`nsfw`, auto-refunded)
- **Part 2 Take A:** `f3c99e2b-26aa-4f92-b26c-172778c83cc6` (`nsfw`, auto-refunded)
- **Part 2 Take B (COMPLETED):** `7646df08-4cfb-4c0e-8f50-6c4792c42a30` — https://d8j0ntlcm91z4.cloudfront.net/user_3Ne16XmaduemwvwbNc8MRDFdtK7/hf_20261221_143310_7646df08-4cfb-4c0e-8f50-6c4792c42a30_a.mp4
- **Stitched Full 30s Local MP4:** `local-output/kazuma_vs_usopp_fast_30s_480p.mp4`
- **Stitched Full 30s Browser URL:** https://d2ol7oe51mr4n9.cloudfront.net/user_3Ne16XmaduemwvwbNc8MRDFdtK7/b881992b-f971-4f1c-b2b2-e7497d5de104.mp4
