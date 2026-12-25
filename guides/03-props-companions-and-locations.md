# Guide 03 — Props, Companions & Reusable Locations

Higgsfield Anime Studio accepts up to **10 `image_references`** per video call (`@image1` through `@image10`). Splitting characters, weapons, living companions, and settings into separate sheets keeps outfits safe, eliminates morphing, and lets you reuse backgrounds across episodes.

---

## 1. The Three Sheet Types (All Locked to `modern_tv`)

| Asset Type | Higgsfield Tool | Key Rules |
| --- | --- | --- |
| **Humanoid Fighter** | `animation_studio_image` | `use_case: "characters"`, **empty hands**, fully clothed, 3-view turnaround, omit eye overrides |
| **Weapon / Tool / Prop** | `animation_studio_prop` | `use_case: "product"`, **one isolated object on a plain field**, NO hands, NO people, NO action, clear grip point, state body-relative scale |
| **Living Non-Human Companion** | `animation_studio_prop` | Primary route for floating clouds, orbs, and spirits — avoids humanoid Cast duplicating weird arms/legs |
| **Reusable Empty Setting** | `animation_studio_location` | Empty wide view, fixed left/center/right landmarks that survive a central 9:16 crop |

> **Signature Asset Gate:** Never force a weapon/tool/companion fighter to fight bare-handed unless you specifically want an unarmed brawl. Attach each visually distinct weapon and companion as its own sheet. (Two identical katanas can share 1 sheet; two different designs need 2 sheets.)

---

## 2. How to Wire `@image1`–`@image10` (Real Example)

From our **Naruto Die Hard Christmas** project (`case-studies/naruto-die-hard-christmas/`):
- **Slots 1–5 (filled, `3.75 cr` total via Nano Banana 3):** Minato (McClane), Hiruzen (Hans Gruber), Kid Naruto, Danzo (Security Chief), ANBU Black Ops Goon
- **Slots 6–10 (open for props & empty locations):**
  - `@image6`: Flying Raijin Kunai (isolated prop)
  - `@image7`: Monkey King Enma Staff (isolated prop)
  - `@image8`: Tower Penthouse Christmas Party (empty location)
  - `@image9`: Dim Janitor's Closet (empty location)
  - `@image10`: Dark Half-Finished Glass Office Floor (empty location)

*(Never mix `image_references` with `start_image` / `end_image` on the same video call.)*

---

## 3. Anchoring Grips, Scale & Companion Clearance in Prose

AI video models drop, mirror, or float detached objects unless you anchor them explicitly in every shot:

- **Grip anchor:** `"right hand locked firmly around the sky-blue baton's orange center ring"`
- **Two-handed brace:** `"both hands bracing the staff across her chest"`
- **Scale & hand lock:** Lock L/R hand and body-relative length (e.g., `"forearm-to-knee"`) across cuts — never swap hands without an on-screen transfer beat.
- **Companion clearance:** `"basketball-sized living storm cloud hovering half a head-width clear of her left shoulder, eyebrows furrowed, never crossing her face"`
- **Tight close-ups:** State `"companion cropped out"` or `"edge of cloud visible only"` so faces stay unobstructed.

---

## 4. Empty Backgrounds Win Every Time

Check our reusable city locations in `examples/locations/`:
- **`downtown_city_location.jpg`** — Default choice. Completely empty street + glass towers + crosswalk. Write `"Nobody else anywhere."` so the model devotes 100% of its detail budget to your two fighters.
- **`downtown_city_shadow_crowd.jpg`** — Use only when a city needs ambient commuters. Featureless blue-grey silhouettes prevent the AI from melting random background faces.
- **`street_location.jpg`** — Clean quiet side street for grounded chases or confrontations.

*(On image generation calls, `reference_focus` accepts up to 5 index-aligned notes ≤ 500 chars each — use `""` to keep a full ref without shifting later notes. Never send `reference_focus` to `animation_studio_video`.)*
