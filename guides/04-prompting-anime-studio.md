# Guide 04 — Prompting Higgsfield Anime Studio

Freeform paragraphs make AI anime feel floaty and random. Follow Higgsfield's official `/anime-studio` 8-block blueprint to turn every prompt into a tight storyboard.

---

## 1. Locked Generation Parameters

Always load Higgsfield's official `/anime-studio` guides (`direction`, `video`, `weight`, plus `cast`/`finishing` as needed) first and pass the returned **`run_id`** in `params.run_id` on every quote and generation call (never in `preset_session_id`).

| Parameter | Value | Why |
| --- | --- | --- |
| `model` | `"animation_studio_video"` | Director-mode Kling 4.5 Anime Studio |
| `direction` | `"fight"` | Locks kinetic combat choreography |
| `fps` | `24` | Broadcast anime framerate |
| `language` | `"ja"` | Japanese voices hit WAY harder than flat English (verified in 10s test) |
| `sound` | `true` | Native voices + SFX (`No music.` lets us mix real OST later) |
| `style` | `{"source": "higgsfield", "id": "modern_tv"}` | Matches sheets cleanly; avoid `shounen` |
| `tempo` | **Omit** | Required whenever writing numbered shot timestamps |
| `palette` | **Omit** | Preserves reference sheet colors faithfully |
| `duration` | `3–45s` (`5s` test, `30–45s` full) | One continuous clip preferred up to `45s` |
| `resolution` | `"480p"` draft first | Upgrade winners only to `"1080p"` via `draft_job_id` |

**Hard prompt limits:** **`< 5,000 characters`** (including line breaks — aim `< 4,600`) and **`≤ 800 words`**, with `SHOTS.` carrying at least 60% of the words.

---

## 2. Official 8-Block Prompt Order

1. **`SOUND.`** — Policy first (`No music.`), ambient tone, 2–3 action-caused SFX, and where sound drops out.
2. **`REFERENCES.`** — Bind `@image1`, `@image2`, `@image3`… in exact attachment order + left/center/right setting landmarks.
3. **1-Line Premise** — Runtime, physical objective, obstacle, and dramatic turn *(no `PREMISE.` label in the raw API prompt)*.
4. **`CHARACTERS.`** — Short stable name, key sheet silhouette/outfit colors, empty-vs-holding state, voice style, plus `Damage stays once done. Nobody else anywhere.`
5. **`EDITING.`** — Exact shot count, preserve written times, match on action, locked screen side/eyelines, single-axis moves, center-third (`31.6%` width) framing.
6. **`LOOK.`** — Observable drawing techniques (`thin clean contour lines, flat cel fills, one shadow tone`), light cue, accent colors, single impact-frame shot. End with: `Pure 2D cel animation; clean frame free of text, subtitles, or 3D shading.`
7. **`SHOTS.`** — Consecutive `0 → duration` ranges (`4–7s` per shot). Lead each shot with framing, inherited pose, physical cause, visible effect, outgoing cue, and Japanese speech spoken mid-motion.
8. **`TALK.`** — Language (`ja`), speaker order, lip sync, closed mouths on thoughts, ending with `No captions or subtitles.` *(or `No dialogue or captions.` for silent duels)*.

---

## 3. Pacing: Why `4–7s` Shots Beat Rapid Micro-Cuts

Earlier tests tried cramming `1.5–2.2s` micro-cuts into 15–30s clips, which forced the model to pad with stray foot inserts and upside-down chin glitches. Letting each beat breathe for **`4–7s`** lets one full exchange play cleanly (`load → contact → recoil → environment reaction`):

- **`15s`:** ~3 shots
- **`30s`:** ~5–6 shots *(fold establishing CUs via continuous pull-back/rack-focus into Shots 1–2)*
- **`35–40s`:** ~7–8 shots *(recommended when standalone establishing CUs for both leads + 3+ exchanges are needed)*
- **`45s`:** ~8–9 shots

**Shorter shots can work if each one does less.** Our [free sample fight](../case-studies/roshi-vs-bang/) ran 10 shots in 30 seconds and came out clean. The version before it ran at almost the same speed and fell apart. What changed:

- **1 attack, 1 answer and 1 result per shot.** Name the hand and where it goes.
- **No tiny prop held through the whole fight.** Drop it in the first 7 to 10 seconds so their hands are free.
- **Ask for `Solid, countable hands`** in the LOOK block.
- **1 big moving thing at a time.** A wave of 100 shopping carts turns to mud.
- **End each shot with a cut cue**, like `Cut on the jump.`

**Japanese morae timing:** Keep spoken lines at **`≤ 6–7 morae/sec`** with ~0.3s breathing room, delivered **mid-motion**. Cut dialogue down to **5–7 short lines** total and keep **zero lines after the climax blow** so punchlines and aftermath hit cleanly.

---

## 4. Draft-First & `draft_job_id` Upgrade Workflow

1. **Test cheaply:** Start new sheets/concepts with **`5s 480p` (`5 cr`)**.
2. **Draft at `480p` (`1.0 cr/s`):** Check timing, acting, lip-sync, and continuity across the full clip.
3. **Upgrade winners only (`2.5 cr/s`):** Call `animation_studio_video` with **`model` + `draft_job_id` only** (outer `run_id`/`folder_id` allowed; omit prompt, duration, and medias). Never regenerate from scratch when the draft already nailed the motion.
4. **Know when 480p is enough:** A raw `45s 480p` draft (`848×480`) pulled **862K views** on TikTok (`@it.be.like.that.bruh`) — spend `1080p` credits on your proven winners.

---

## 5. Multi-Part Splits (>45s) & Patching One Bad Shot

- **Splitting longer fights:** Mask the seam with a deliberate `0.3s` full-frame flash/smear (never aim lightning directly on the lightning user's head at the seam), match lighting/state across parts, and trim locally with `~10 ms` audio fades.
- **Patching one shot:** Feed a verified clean anime frame as `start_image` (+ optional `end_image`) — **never mix `start_image` with `image_references`**.
