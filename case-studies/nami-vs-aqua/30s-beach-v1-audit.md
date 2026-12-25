# Nami vs. Aqua (Beach, 30s): Script Audit

**What I checked:** the final cut `nami_vs_aqua_beach_30s_480p_BEST.mp4` (take 2, trimmed), viewed frame by frame at 2 frames per second, plus the other 3 takes and the prompt we sent.
**Bottom line:** The model mostly did what we wrote. The trouble is that we wrote a *conversation with special effects*, not a *fight*. Most of the sloppiness comes from the script.

---

## 1. Scorecard

| Area | Score | Why |
| --- | --- | --- |
| Action | 4/10 | Only **2 real hits land in 30s** (Nami's bolt on Aqua at ~11s, and the final clash). Aqua never lands a hit on Nami. Everything else is ranged blasts that miss, or people standing. |
| Reactions | 3/10 | Only **1 reaction shot** (Aqua crying). Nobody reacts on camera when they get hit, soaked, dodged or zapped. |
| Escalation | 4/10 | The power level stays flat: bolt → water → bolt → wave → bolt. There's no clear "small → bigger → disaster" ladder, and the beach never gets damaged. |
| Tension | 3/10 | Nami is winning the whole time. Nobody is ever in real trouble, so there's no comeback moment. |
| Visual clarity | 5/10 | 4 wide shots make the fighters tiny. Several shots show someone just standing still for 2–3 seconds. |
| Comedy | 6/10 | Fake-cry flip, "water conducts", "pay up!/never!" all work. The "viewing fee" joke reads as friendly, not snarky. |

---

## 2. What Went Wrong in the Video (with timestamps)

| Time | What we see | What caused it in the script |
| --- | --- | --- |
| 0.5–2.0s | Good clash, then **1.5s of frozen steam**, with nothing changing | Shot 1 had one action ("both pushing") and no outcome (who wins the push? who gets knocked back?) |
| 3.0–6.0s | **Two talking heads in a row.** Aqua points, Nami smiles with her palm out. Zero tension. | Shots 2–3 were dialogue shots with tiny gestures. "Palm out like a cashier" made Nami look friendly. |
| 6.0–8.5s | Wide shot, tiny figures. **Nami's cartwheel melts into a blur.** | "WIDE SIDE VIEW" + an acrobatic move = too few pixels per body at 480p |
| 9.0–11.5s | Log run is nice, but **Aqua stands idle in the tide pool**, waiting to be hit | Script never told Aqua what to do while Nami ran at her |
| 10.5–12.5s | The only real hit of the fight happens **far away and tiny**, with no close-up of it landing | Shot 6 was wide/low, and there's no reaction shot right after the hit |
| 13.0–15.0s | Crying close-up holds **4 almost identical frames** | Only one action written (wailing), so the model held the pose |
| 15.0–17.5s | Aqua smiles and raises her arms like she's cheering. **No sense of power building.** | "Raising both arms" with no wind-up, glow, wind, shaking ground, etc. |
| 19.5–22.0s | **Nami stands stiff, full body, for ~3s.** The sweat-drop realization is too small to see. | Medium/full shot for a facial joke. The realization needed an extreme close-up. |
| 22.0–24.0s | **The big payoff doesn't land.** A yellow flash, then both standing far apart in the surf. Nobody visibly gets shocked. | Shot 11 was a wide shot with "both jolt white-eyed". Too small, and no close-up reactions. |
| 24.5–27.0s | Forehead shove is good but holds too long | One action across 2.8s |
| 27.0–29.2s | Charge + clash: **best part of the video** | Clear motion, both large, a strong physical verb ("leap") and an impact |

**Pattern:** every shot that had **one clear motion, both fighters big, and a physical verb** looked good (0s, 9s, 24.5s, 27s). Every shot that was **wide, or dialogue-led, or had a pose instead of a motion** looked sloppy.

---

## 3. Root Causes in the Script

1. **Too much talking.** 11 of 13 shots had dialogue, so the model staged them as "character stands and speaks". Fights need grunts, effort yells and pain sounds, with lines spoken *while* moving.
2. **Poses instead of motions.** Words like "points", "holds out palm", "raises arms", "smirks" make the model *hold still*. Words like "slams", "skids", "ducks under", "gets flung" make it *move*.
3. **No hit → reaction pairs.** Every hit should be followed by a short shot of the person getting hit (face, body jolt, hair, soaked clothes).
4. **Ranged attacks only.** Bolt vs. water at a distance means the characters never touch. There's no close-quarters exchange (block, dodge, counter, grab).
5. **One-sided fight.** Nami dominates start to finish. No reversal = no tension.
6. **Too many wide shots** (Shots 4, 6, 9, 11). The "fighters large in center third" instruction lost to "WIDE".
7. **"Held comedic poses on twos" in the LOOK line** literally told the model to freeze between bursts. That's good for comedy, but it hurts a fight.
8. **No beach destruction.** Palms, log and tide pools were just scenery. Smashing them is the cheapest way to show escalation.
9. **No outcome per shot.** Shots say what someone *does*, but not what *happens because of it* (knocked back, soaked, skids, crashes into the log).

---

## 4. Fixes for the Next Version (Instructions to Add)

### A. Every shot needs 3 things
`ACTION (strong physical verb) → CONTACT or OUTCOME → REACTION (face or body)`
Example: *"Aqua's water ball smacks Nami square in the face; Nami's head snaps back, bangs plastered flat, water dripping off her nose, eye twitching."*

### B. Hit → reaction rhythm
After every big hit, cut to a **1.5–2s reaction close-up** of whoever got hit. Plan **5–6 reaction beats** in 30s, not 1.

### C. Escalation ladder (power and damage go up every round)
| Round | Nami | Aqua | Beach damage |
| --- | --- | --- | --- |
| 1 (0–8s) | small spark zap | water ball to the face | sand blasted |
| 2 (8–18s) | bolt from thundercloud | water whip / torrent | driftwood log split in half, palm tree scorched |
| 3 (18–30s) | full storm | giant wave | whole shoreline flooded and electrified |

### D. Add a reversal (tension)
Around 12–16s, **Aqua gets the upper hand.** Example: her water whip wraps Nami's ankle and slams her into the tide pool, and Nami is soaked and spluttering. *Then* Nami turns it around ("Water conducts!"). Avoid any wording about holding someone underwater or choking, because the safety filter blocks it.

### E. Add one close-quarters exchange (sakuga moment)
One 2.5s tracking shot of a fast exchange: Nami's crackling palm strike, Aqua ducks, Aqua's water-fist swing, Nami blocks, both skid back. A single camera setup with multiple beats inside it.

### F. Camera rules to add
- **At most 1 wide shot** in the whole video. The rest are medium, close or low hero angles.
- Big comedic realizations = **extreme close-up on the face**.
- Add **camera shake on impacts** and **impact frames on every contact**, not just 2 shots.

### G. Dialogue rules to add
- Cut to **5–6 short lines** total. Replace the rest with effort yells (`はっ！`, `てやっ！`), pain sounds (`ぎゃっ！`, `ぶはっ！`) and reaction noises.
- Every line is spoken **during a motion**, never standing still.
- Make Nami's money joke sharper and more aggressive (e.g. `ずぶ濡れ代、百万ね！`, "Soaking fee, a million!"), shouted while she attacks, not with a friendly smile.

### H. Fix the payoff (Shot 11)
Write it as **two close-ups**, not a wide: (1) electricity racing across the water toward both of them, (2) a tight two-shot with both faces large, hair standing straight up and crackling, eyes white, teeth chattering, sparks popping off their clothes.

### I. LOOK line change
Replace `Held comedic poses on twos broken by sakuga bursts on ones` → `Constant motion: fast sakuga on ones during action, brief held poses only for reaction close-ups. Secondary motion on hair, sash, skirt and water every shot. Camera shake and impact frames on every hit.`

### J. Give the idle character a job
Whenever one fighter is attacking, write what the other is doing (bracing, dodging, charging up, getting hit). No one waits.

---

## 5. Two Ways to Rebuild (when you're ready)

| Option | How | Pros | Cons |
| --- | --- | --- | --- |
| **A. One 30s video, 13 shots** | Rewrite with the fixes above | Same workflow, 30 cr per draft | Model still compresses a lot into 30s |
| **B. Two 15s parts (recommended)** | Part 1 = Rounds 1–2 + reversal; Part 2 = Round 3 + payoff + final clash. 6–7 shots each. | Each part gets more attention per shot, so cleaner action | Need to stitch 2 clips (free, local) |

Both stay at 480p drafts (1 credit per second).

---

## 6. Keep From This Version
- Frame-0 clash opening
- Log run tracking shot (9–11s)
- Fake-cry → "just kidding" flip
- Forehead shove + "Pay up!" / "Never!" leap into the mid-air fist clash
- Both outfits stayed accurate in every take, and nothing was blocked by the safety filter
