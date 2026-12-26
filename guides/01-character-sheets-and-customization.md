# Guide 01 — Character Sheets & 0-Credit Customization

A single 3-view character turnaround sheet (front, back, 3/4 portrait) locks your fighter's face, hair, eyes, colors, and proportions so **Higgsfield Anime Studio** stops morphing characters between cuts.

---

## 1. Why Sheets Beat Text-Only Prompts

In our 5-second text-only test (`examples/tests/saitama_vs_vegeta_5s_text_only_contact.jpg`), Vegeta's widow's peak and facial structure shifted within seconds. Turnaround sheets eliminate that drift and cost only **`~1.75 credits`** per Anime Cast sheet (or **`0.75 credits`** with Nano Banana 3). Once a sheet passes safety checks, save its Job ID and reuse it across unlimited episodes for **0 extra sheet credits**.

---

## 2. Step-by-Step Anime Cast Setup (`animation_studio_image`)

1. **Pick a clean full-body reference image** — front-facing, well-lit, showing head, outfit, pants, and shoes clearly.
2. **Upload cleanly** — `media_upload` (matching `image/png` or `image/jpeg`) → HTTP `PUT` → `media_confirm` (`type: "image"`).
3. **Lock style to `modern_tv`** — set `style: {"source": "higgsfield", "id": "modern_tv"}` on **sheets, props, locations, and videos**.
   - *Why `modern_tv`:* Thin dark grey-brown contour lines, smooth flat cel fills, one simple shadow tone.
   - *Avoid `shounen`:* Heavy thick black ink and crosshatching clash with clean TV-anime video motion.
4. **Preserve original anime eyes** — pass `use_case: "characters"` and basic `character: {age, build, gender}`, and **omit** `face.eye_shape` and `face.eye_color` overrides. Anime Cast preserves iconic eyes far more accurately from the reference photo alone.
5. **Keep hands empty** — never bake swords, staffs, slingshots, or guns into a character sheet. Put weapons and living non-human companions on separate `animation_studio_prop` sheets (see [Guide 03](03-props-companions-and-locations.md)).
6. **Keep outfits fully clothed and simple** — dark or contrasting top + full-length pants/leggings + closed shoes/boots. Avoid tiny buckles/straps that smear at 480p.
7. **Visually inspect every sheet** before spending video credits: empty hands? fully clothed? accurate face and colors?

---

### Make the whole sheet in Gemini

You can also make a new character for 0 Higgsfield credits. Give Gemini 2 pictures: a finished white-background sheet for the layout and style, and a clear picture of your character for the face, hair and body. Then check the eyes, facial hair, glasses and height in every view. The video copies any mistake on the sheet.

---

## 3. Customize Outfits & Logos for 0 Higgsfield Credits (Gemini Nano Banana)

Once you have **one** clean turnaround sheet with locked pose, proportions, and face, take it directly into **Gemini Nano Banana** to create alternate outfits, parody logos, glasses, and accessories for **0 Higgsfield credits**.

### Real Example: Anya Forger 5-Sheet Progression

| Step | Image | Tool & Cost | Exact Change |
| --- | --- | --- | --- |
| 1 | `examples/anya-nano-banana/01_anya_dbz_higgsfield.jpg` | Higgsfield Anime Cast (`1.75 cr`) | Base orange gi turnaround, navy undershirt/sash/boots, diamond emblem, empty hands, big green eyes preserved |
| 2 | `examples/anya-nano-banana/02_anya_dbz_peanut_nanobanana.jpg` | Gemini Nano Banana (`0 HF cr`) | Swapped chest, back, and close-up diamond logo to a **black peanut silhouette** in a white circle |
| 3 | `examples/anya-nano-banana/03_anya_roshi_hawaiian_nanobanana.jpg` | Gemini Nano Banana (`0 HF cr`) | Full Master Roshi outfit: orange floral Hawaiian shirt, white tee, red sunglasses, purple turtle shell backpack, olive pants, closed shoes |
| 4 | `examples/anya-nano-banana/04_anya_roshi_retro_nanobanana.jpg` | Gemini Nano Banana (`0 HF cr`) | Golden retro shirt with purple triangles & black letters, orange star-ball pendant, green sunglasses, purple turtle shell, dark pants |
| 5 | `examples/anya-nano-banana/05_anya_roshi_kungfu_nanobanana.jpg` | Gemini Nano Banana (`0 HF cr`) | Golden frog-button kung fu jacket with white cuffs, purple baggy trousers, green sunglasses, dark shoes |

### Practical Checklist for Nano Banana Remixes
- Keep the **3-view layout** (front, back, 3/4 close-up) intact so Anime Studio still reads every angle.
- Keep **hands empty** and **body fully clothed** (avoid shorts/suspenders/exposed midriffs if going into Anime Studio).
- Match `modern_tv` flat cel shading and thin contour lines.
- Save the remixed image, upload it to Higgsfield (`media_upload` → `PUT` → `media_confirm`), and run a **`5s 480p` safety test** (`5 cr` pass / `0 cr` refunded) before building a full 30–45s scene.

---

## 4. Alternate Forms & Expression Sheets

For transformations or major mode shifts (like our **Saitama vs. Vegeta** library in `examples/characters/`), generate dedicated variant sheets rather than hoping text alone keeps the look steady:
- Saitama: `saitama_sheet.jpg` (deadpan oval eyes) vs. `saitama_serious_sheet.jpg` (chiseled shadowed serious face)
- Vegeta: armor (`base`, `ssj_gold`, `ssb_blue`) + casual bomber jacket (`casual_base`, `casual_ssj_gold`)

---

## 5. Wiring Sheets Into a Video Call

Attach sheets with `role: "image_references"` (up to 10 total):

```text
REFERENCES. @image1 Saitama (left). @image2 Kazuma (right).
```

Never pass `reference_focus`, `character`, or custom style IDs to `animation_studio_video`.
