# Guide 05 — Real Anime Cinematography, Close-Ups & Failure Archive

What separates broadcast-feeling AI anime from flat, forgettable clips is **shot scale contrast, close-ups, and physical weight**.

---

## 1. Mandatory Close-Up Quota (Never Shoot 100% Two-Shots)

Every `30–45s` fight MUST include:
1. **≥ 1 single-character Close-Up (CU/ECU) per lead fighter** — face large, crisp eyes, matching gaze direction, softly blurred background. **Anchor hair/bangs/bow** (`"on-model face, bangs and blue bow intact"`) so expressive screams don't blow hair bald.
2. **≥ 1 Macro / Detail ECU** — hand gripping weapon ring, boot heel pivoting in sand, eye glint, companion puffing cheeks.
   - **HARD RULE:** **NEVER mix a face AND a hand/foot inside one static close-up.** (Caused a giant sandal + disembodied head glitch on wet sand!) A continuous pull-back from macro grip → medium is OK.

---

## 2. Shot-Scale Ladder & Show Grammars

| Scale | Coverage | Best Job |
| --- | --- | --- |
| **ECU** | Eyes, mouth, grip, boot pivot | Tension trigger, realization, comedic micro-reaction |
| **CU** | Head & shoulders | Personality, trash talk, panic, shock |
| **MCU / Medium** | Waist-up / knees-up | Clear exchanges, dialogue mid-motion |
| **Low Hero / Diagonal** | Knees-up looking up | Power reveal, weapon draw, threat |
| **Wide (`0–1` per 30s max)** | Full arena | Environmental scale ONLY — never hide hits/gags here |

Translate iconic show grammar into **pure visual terms** (never name shows in the prompt):
- **Grand Scale (*One Piece*):** Microscopic detail → huge wave/pillar scale snap-cut; fierce eye-to-eye clash CUs.
- **Kinetic CQC (*Jujutsu Kaisen*):** Macro grip/foot pivot → single-axis tracking shot with foreground blur/parallax.
- **Comedic Subversion (*KonoSuba*):** Dramatic serious wind-up → abrupt flat pastel/abstract background reaction CU (restore locked lighting next cut!).
- **Elastic Speed (*Mob Psycho 100*):** Curved rubbery smears on ones → deadpan flat-shaded stillness snap.

---

## 3. 180° Axis, Gaze Lines & 9:16 Center-Third Safety

- **180° Axis:** Fighter A left (looks right), Fighter B right (looks left) until an on-screen crossing.
- **Gaze, Eye-Angle & Light Lock:** Keep key-light side, rim hue, bokeh color, and opposing eye angles (`A low looking up-right ↔ B high looking down-left`) consistent across `CU ↔ medium` cuts.
- **9:16 Safe Crop:** A vertical center crop of 16:9 keeps only **`31.6%`** of horizontal width. Keep key faces inside the center third.

---

## 4. The 4-Part Impact Formula (Zero Turn-Based Waiting)

Chain every major blow inside one shot, keeping **both** fighters active:
1. **Load / Anticipation** — foot plants, knees compress, weapon coils.
2. **Contact** — steady camera, clear silhouettes, **effects away from contact point**.
3. **Body Deformation / Force Travel** — hair/cloth whips, torso recoils, optional 1–3 frame hitstop.
4. **Environment Reaction** — sand trench, water burst, splintered wood, shifted light.

**Impact-frame restraint:** Reserve **2–3 stark B&W/ink/gold impact frames** for the **single hardest hit only**.

**Causal Turn Rule (Plan Backward):** `Setup → Tactic fails → Character NOTICES the counter → Uses it → Aftermath`. (Never rely on random luck — our Saitama vs. Kazuma sneeze jump only landed after adding the `"これだ…！"` palm-inspection grin beat.)

---

## 5. Complete Live Failure Archive (Never Repeat These)

| Case & Timestamp | What Broke | Root Cause | Rule Locking It Out |
| --- | --- | --- | --- |
| `nami_vs_aqua_30s_v2` | Zero character CUs; Nami cast bare-handed | 6/6 shots were two-shots; skipped prop/companion sheets | Close-Up Quota + Signature Asset Gate |
| `nami_vs_aqua_2x15` `P2A 8.67s` | Giant sandal + disembodied head | Asked for face AND sandals in one CU | Never mix face + hand/foot in static CU |
| `nami_vs_aqua_2x15` `P1B 4.21s / 13s` | Stray foot insert; upside-down chin | Overloaded `1.8–2.2s` micro-cuts | `4–7s` shots with 1 clean exchange |
| `nami_vs_aqua_2x15` `P1B 2.7s / 11.5s` | White radial flashes hid punches | Asked for `"impact frames on every hit"` | 2–3 ink/gold frames on climax hit ONLY |
| `nami_vs_aqua_2x15` seam `13s` | Lightning looked like it struck Nami | Seam bolt centered over lightning user | Never center seam lightning on caster |
| `nami_vs_aqua_30s` `T1 Shot 7` | Aqua looked bald (~2s) | Cry CU lacked hairline anchor | Anchor bangs/bow/top-knot in CUs |
| `nami_vs_aqua_30s` AUDIT | Static talking heads (`4/10` action) | Dialogue in `11/13` shots + pose verbs | `5–7` lines mid-motion; active defense |
| `nami_vs_aqua_30s` `T4` | Warped hand Frame 0; melted cartwheel | Hand-to-lens + wide acrobatics at 480p | Cap wides `0–1/30s`; keep hits medium/close |
| `kazuma_vs_usopp` bar/market/goo | Blocked `nsfw` (`0 cr` refunded) | `bar`, `bare`, `splits`, `violently`, hat-steal, white goo | Follow Guide 02 word bans + empty hands |
| `kazuma_vs_usopp` & `nami` `2×15s` | Take A blocked, identical Take B passed | Stochastic safety sampling | Check refund + 5s isolation |
