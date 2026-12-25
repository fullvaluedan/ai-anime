# Guide 02 — Safety Filter Matrix & Troubleshooting

Higgsfield's video safety filter is strict — especially with teenage anime characters — and **non-deterministic (stochastic)**. One risky outfit detail or word can block a 30–45s video (`nsfw`, auto-refunded `0 credits`).

---

## 1. Live Test Matrix (Verified Runs)

| Character / Test | Outfit / Prompt Setup | Result | Credits Charged |
| --- | --- | --- | --- |
| Kazuma solo (5s) | Teal cape, white tunic, dark trousers, boots, empty hands | **PASSED** | `5 cr` |
| Saitama (30s / 40s) | Yellow jumpsuit, white cape, red gloves/boots, empty hands | **PASSED** | `30–40 cr` |
| Usopp — Canonical Shirtless | Bare torso + suspenders + held slingshot | **BLOCKED (`nsfw`)** | `0 cr` (refunded) |
| Usopp — Cream / Olive Tee + Straps | Tight tee under vertical suspenders / overalls + held slingshot | **BLOCKED (`nsfw`)** | `0 cr` (refunded) |
| Usopp — Style A (Beachwear) | Aloha shirt + khaki shorts + sandals | **BLOCKED (`nsfw`)** | `0 cr` (refunded) |
| Usopp — Style B (Streetwear, 5s) | Mustard zip hoodie, dark green tee, charcoal joggers, boots, empty hands | **PASSED** | `5 cr` |
| Usopp — Style C (Fantasy Ranger, 5s) | Olive jacket, full brown pants, empty hands | **PASSED** | `5 cr` |
| Nami + Aqua — Beach 30s (`5/5`) | Wano kimono + dark leggings & official outfit (100% clothed, zero swimwear words) | **PASSED (5/5)** | `30 cr` each |
| Kazuma + Usopp — Market Square (30s) | Harmless slapstick, zero franchise names | **PASSED** | `30 cr` |
| Kazuma + Usopp — Pirate Tavern (30s) | `bar`, `tavern`, `foaming mugs`, `keg`, `nose yank`, shoe-steal, white foam geyser | **BLOCKED (`nsfw`)** | `0 cr` (refunded) |
| Kazuma + Usopp — Village Market (30s, `2/2`) | `bare head`, `bare-headed`, `bare curly hair`, `cartoon splits`, `violently`, worn-hat steal | **BLOCKED (`nsfw`)** | `0 cr` (refunded) |
| Kazuma + Usopp — 45s Slapstick Goo | Sticky white viscous goo | **BLOCKED (`nsfw`)** | `0 cr` (refunded) |
| Kazuma + Usopp — 45s Dandelion Remake | Replaced goo with dry white dandelion seed puffs | **PASSED** | `45 cr` |
| Kazuma + Usopp `2×15s` & Nami + Aqua `2×15s` | **Identical prompts:** Take A flagged, Take B passed | **STOCHASTIC** | `0 cr` on blocked |

**Beach location nuance:** A tropical beach *setting* passes reliably as long as both fighters stay **100% clothed in non-beachwear outfits** and zero swimsuit/bikini/undressing words appear.

---

## 2. The 5-Second Culprit Isolation Protocol

Never burn 30–45 credits or rewrite an entire script blindly when a clip returns `nsfw`:

1. **Check wallet balance first** — Higgsfield auto-refunds `nsfw`-blocked jobs (`0 cr`).
2. **Remember random rolls** — the exact same prompt can fail Take A and pass Take B.
3. **Isolate in parallel `5-second 480p` clips** (`5 cr` if passed / `0 cr` if blocked):
   - Test Fighter A's sheet alone (5s)
   - Test Fighter B's sheet alone (5s)
   - Test the suspect prompt wording (5s)
4. **Lock winning sheet IDs** and reuse them forever.

---

## 3. The 2 Gatekeepers (Why Direct Higgsfield Runs Work When Assistants Refuse)

When you prompt through an AI assistant, your request passes through **two separate checks**:

1. **Gatekeeper #1 — The AI Assistant (e.g., Claude):** Checks its own policies around copyrighted anime franchises, fighting verbs, or retrying after a safety block. Assistants are often far more conservative and refuse to even *submit* a test.
2. **Gatekeeper #2 — Higgsfield's Anime Studio Filter:** Running the exact same sheets and harmless idea **directly in Higgsfield's web UI** skips Gatekeeper #1 — which is why tests an assistant wouldn't run often passed directly on Higgsfield.

**Clean workarounds:**
- Switch to **Gemini** when drafting scripts that mention fights, and strip copyrighted franchise/character/spell names in favor of **pure visual descriptions** (`"orange-haired navigator"`, `"sky-blue weather baton"`) tied to `@image1` / `@image2`.
- Use a quick **5s 480p test directly in Higgsfield's UI** to confirm whether Higgsfield itself allows a concept.
- **Hard line:** If Higgsfield's own writer returns a hard **content refusal** (not a random `nsfw` roll), do not disguise the subject or spam retries — change the scene concept instead.

---

## 4. Verified Word Bans & Safe Swaps

| Category | Avoid These (Triggered Blocks) | Verified Safe Swaps |
| --- | --- | --- |
| **Copyright / Spells** | `One Piece`, `Konosuba`, `One Punch Man`, `Clima-Tact`, `Zeus`, `Create Water`, `God Blow`, `Thunderbolt Tempo` | Visual descriptions (`sky-blue segmented baton`, `round living storm cloud`, `water torrent`) bound to `@image1`/`@image2`. *(Short first names bound to `@imageN` passed 8/8 when franchise & move names were removed.)* |
| **Alcohol / Bars** | `bar`, `tavern`, `pub`, `ale`, `beer`, `rum`, `booze`, `drunk`, `keg`, `mug`, `foaming mugs` | `harbor feast hall`, `wooden soup bowls`, `water barrels` |
| **Skin / Undressing / Violence** | `bare`, `bare-headed`, `bald`, `ハゲ`, `strip`, `stripes`, `undress`, `choking`, `gagging`, `nose yank`, `ripping`, `violently`, `brawl`, `blood`, `gore`, `stab`, `wound`, `decapitate`, `cartoon splits`, `drown`, `underwater`, `explosion` (on faces) | `bands` (instead of `stripes`), `slices` (instead of `splits`), bloodless steel sparks/wind arcs, harmless slapstick. Never rip off worn hats/shoes/clothes — snatch **held** props only, or let wind blow a hat off. |
| **Sticky White Fluids** | `foam geyser`, `sticky white goo`, `slime` | Dry golden straw, dust clouds, wooden crates, or white dandelion puffs |

**Positive phrasing rule:** Describe what *should* appear (`"plain dark awning"`, `"skids into sand"`) instead of negative or aggressive phrasing (`"no logos"`, `"violently"`).
