# One Per Customer: Master Roshi vs. Bang (the fight from the YouTube video)

2 old masters fight over the last free sample in a warehouse store. This is the project from the full video, start to finish, with the mistakes left in.

**Where it stands:** finished in 480p. The first full try broke, so we rewrote it and ran it again. That version worked, and an AI edit cut it from 59 seconds to 48.

## What it cost

| Step | Credits |
| --- | ---: |
| 3 character sheets, made in Gemini | 0 |
| Warehouse background, made in Gemini | 0 |
| Warehouse background, made in Higgsfield | 1.75 |
| First 12-second test, 480p | 12 |
| Second 12-second test, 480p | 12 |
| First full try: clip A and clip B, 36 seconds each, 480p | 72 |
| Fixed version: 2 clips, 30 seconds each, 480p | 60 |
| The edit, music and oven ding | 0 |
| **Total** | **157.75** |

1080p would be 75 more for each clip, 150 for both. You send the finished draft, so the motion stays the same.

## Who did what

1. **Gemini (Nano Banana, inside Antigravity)** made the 3 character sheets, copying the layout of a Higgsfield sheet.
2. **Claude** came up with story ideas. The free sample idea came from its "last pork bun" idea.
3. **Claude** read Anime Studio's own instructions first, then wrote the prompts. The limits it found: 5,050 characters or 800 words for a video prompt, 3,000 characters for a character design.
4. Claude used made-up names and left the 2 character sheets out, because the characters are copyrighted.
5. **Gemini** rewrote the prompts with the character names and linked the sheets.
6. **Antigravity** sent the job to Higgsfield through the Higgsfield MCP. That's a connection that lets your AI use Higgsfield for you.
7. **Gemini** watched the results and listed what was wrong.

This one went through. Famous characters can still get blocked or taken down, and you don't own them. If you're building a channel, make up your own.

## What we used, and what you can swap

- **Kling 4.5** is the video model. Higgsfield's Anime Studio runs it. Other sites have it too, but they set it up differently, so results can change.
- **Claude Opus 5.6** wrote better scenes than Gemini Neon.
- **Gemini Neon** is loose with instructions, so tell it exactly what to change and what to leave alone. The $20 plan was enough for the pictures and for checking the videos.
- **Waiting:** the full run took about 7 minutes. The second test took more than 40, partly because Antigravity didn't notice it was finished. Ask it to check.
- A plain fight outside is easier. A sample cart, a tray and a toothpick give the AI more to get wrong.

## The pictures

| Master Roshi | Bang | The clerk |
| :---: | :---: | :---: |
| ![Master Roshi sheet](../../examples/one-per-customer/roshi_sheet.jpg) | ![Bang sheet](../../examples/one-per-customer/bang_sheet.jpg) | ![Clerk sheet](../../examples/one-per-customer/clerk_sheet.jpg) |

| Gemini background, 0 credits | Higgsfield background, 1.75 credits (the one we used) |
| :---: | :---: |
| ![Gemini store](../../examples/one-per-customer/store_gemini.jpg) | ![Higgsfield store](../../examples/one-per-customer/store_higgsfield.jpg) |

The Higgsfield one won because it's simpler. The more there is in the background, the more the AI has to guess.

All of it goes into 1 combined picture. It's the first frame of the video, so cut it off afterwards.

![Combined sheet](../../examples/one-per-customer/combined_sheet.jpg)

## Getting past the 45-second limit

Anime Studio stops at 45 seconds, so make 2 clips and join them. The first try was 2 clips of 36 seconds, and the fixed one is 2 clips of 30. Both use the same combined picture.

## The first test, and what we changed

| What was wrong | What we asked for |
| --- | --- |
| The toothpick held the dumpling up from below | Dumpling flat on the tray, toothpick straight up from the top |
| 4 hands cupped around the dumpling | 2 hands only, thumb and index finger |
| A row of parked carts and no customers | Blurred shoppers walking in the background |
| Hands blurred across the clerk's face | Hands stay below his chest |

## What went wrong in the full run

- The dumpling disappears off the toothpick for most of clip A.
- The baguettes grow out of their heads for a moment.
- They swap sides in the massage chairs.
- The dumpling turns into a soup bun, then a yellow puddle.
- The wave of shopping carts turns into a grey blur.
- The oven ding never happened. Add it in the edit.

**Why:** 15 or 16 shots in 36 seconds is about 2.2 seconds a shot. That's too many props moving too fast. Holding the toothpick the whole time also meant they couldn't fight.

## The fixed version

Claude read Higgsfield's guides again, watched where it broke, and rewrote the fight. Antigravity ran it. Both clips worked the first time.

| First full try | Fixed version |
| :---: | :---: |
| ![First try, the carts turn to mud](../../examples/one-per-customer/fight_first_try.jpg) | ![Fixed version, clean energy ball](../../examples/one-per-customer/fight_fixed.jpg) |

| What broke | What we changed |
| --- | --- |
| Both of them held 1 toothpick for 25 seconds | No toothpick. The dumpling is gone by 7.5 seconds, so their hands are free |
| Vague moves, like "slap, parry and deflect in tight martial bursts" | 1 attack, 1 answer and 1 result in each shot. Say which hand and where it goes |
| Extra hands | "Solid, countable hands" in the LOOK part |
| The shopping carts turned to mud | 1 cart at a time. No crowds of small things |
| They swapped sides | Roshi on the left and Bang on the right in every shot |
| Bang had glasses in 1 small picture on the sheet | Fixed the sheet first. The video copies its mistakes |

It wasn't about making fewer shots. The fixed clips have 10 shots in 30 seconds. Each one just has less going on.

![Fixed sheet](../../examples/one-per-customer/combined_sheet_v3.jpg)

## Fixing it in the edit

The fixed version was good, but some shots were too long and the oven ding was missing. So I asked Antigravity to edit it. It took about 2 minutes and 0 credits. Here's a cleaned-up version of what I asked:

```text
This take is pretty good, but some shots feel too long. Go through it frame by frame and make it shorter and punchier. Cut on the action and don't hold too long. Add an oven ding right when they stop and smell the new batch, and cut the music at that moment. Add fun, easygoing city music under the rest. Save it as a new video and keep the original.
```

It cut 59 seconds down to 48, added the music, and stopped it dead on the ding.

**About the music:** we used a song from the One Punch Man soundtrack. YouTube and TikTok can claim or mute a video for that. If you want to make money from yours, use music you have the rights to.

If you have more than 1 version, you can also mix them. Do it in an editor like DaVinci Resolve, or ask your AI to do it with FFmpeg, a free tool:

```text
Look through these versions of my anime video. List every shot with its start and end time, and say which ones have mistakes. Wait for me to pick. Then use FFmpeg to join the shots I picked into 1 new video. Keep the original files.
```

## Prompts we used

### Sample cart (picture)

```text
A small stainless steel food sample cart on four black wheels on a pure solid white background, crisp modern TV anime cel art. A compact toaster oven with a glass door and warm orange glow sits on the left half of the top. The right half is a flat steel counter with one shallow round black tray holding golden pan-fried dumplings resting flat on the tray, each with a wooden toothpick stabbed into the top and sticking straight up vertically. Waist high on an adult. Plain dark-red side panels. No people, no hands, no lettering, no logos, no borders.
```

### Warehouse store (picture)

```text
Empty interior of a giant wholesale warehouse store, wide view at eye level, theatrical modern TV anime cel background art. Polished grey concrete floor. Towering orange steel pallet racks form one long central aisle running straight to a distant wall. Near left, an open space where a food sample cart can stand. Mid right, a display of two brown massage chairs. Farther back on the left, racks of baguettes in baskets, then a wall of stacked white toilet paper packs. A row of silver shopping carts waits at the far end. High white ceiling with steel beams and bright even daylight lamps. Blank signs, blank packages, no people, no lettering, no logos.
```

### Fix the sheet (picture, attach the old sheet)

```text
Edit this reference sheet. Keep the layout, every character, all colours and the drawing style exactly as they are. Change only these things:
1. Second row, small front view of the white-haired man in the black turtleneck: remove his glasses, so his face matches his close-up on the right.
2. Sample cart: replace the pile of dumplings with a flat black tray holding one plain golden crescent dumpling, with no toothpick.
3. Beside the cart, in the empty space to its left, add one larger view of that same single golden crescent dumpling on its own.
4. Store on the right: remove the bread, the baskets, the wooden counter and the brown massage chair. Put plain orange racks with closed cardboard boxes in their place. Keep the stacked white paper rolls.
No text, letters, numbers or logos anywhere. Same 16:9 shape.
```

### Fixed version, clip 1, 30 seconds (use this one)

```text
SOUND. No music of any kind: no score, instruments, drums, singing or drones, first frame to last. Only voices, breathing and sound effects. Chewing, palm slaps, shoe squeaks, a squeaky cart wheel. Dead quiet in shot 4.

REFERENCE SHEET. The first frame is not part of the film: it is a reference sheet. Left column, top to bottom: Master Roshi, Bang, the Clerk, a steel sample cart with a black tray. Right side: the warehouse store. The sheet is silent. Hold it for an instant, then hard cut to the film, full frame; never show the sheet or its panels again.

30-second hand-drawn anime comedy fight: in a warehouse store, two old masters with full cheeks reach for the last free dumpling, lose it under a cart wheel, and fight over it with deadly serious faces.

CHARACTERS. MASTER ROSHI (top row): short, bald, red sunglasses, long white beard, orange tunic, purple trousers. BANG (second row): tall, lean, spiky white hair, white mustache, black turtleneck, off-white trousers. Both empty-handed. A few blurred shoppers far behind. No blood. Damage stays once done.

EDITING. 10 shots, hard cuts only, continuity editing: each cut picks up the last move from a new angle. No jump cuts, repeats, fades or black frames. Screen direction kept across cuts: Master Roshi on the left, moving left to right; Bang on the right, moving right to left. Bright even store light throughout.

LOOK. Hand-drawn 2D anime, with the character designs of the sheet: clean thin even outline, flat colour, one hard-edged shadow tone, painted backgrounds. Solid, countable hands; a short smear only on the fastest limb. Bang's wind is thin flat white ribbons. Grey floor, orange racks. No text, subtitles or captions. No glow, no lens flares.

SHOTS.
1 (0-2.5s) Hard cut from the sheet straight into CLOSE on a black tray, fast PULL-BACK: one plain golden crescent dumpling sits alone on it, steaming. Behind the tray Master Roshi and Bang lean in, cheeks stuffed, chewing fast, both staring down at it. Cut on the stare.
2 (2.5-4.5s) EXTREME CLOSE-UP at tray height, LOCKED: one hand in an orange sleeve shoots in from the left, one hand in a black sleeve from the right. They smack together above the dumpling. The tray tips and the dumpling hops off its edge. Cut on the hop.
3 (4.5-7.5s) FLOOR CAMERA, short PUSH-IN: 0-1.2s the same small dumpling lands whole on grey concrete and rocks to a stop -> 1.2-3s one shopping cart wheel rolls across and presses it flat, no wider than the wheel, then rolls on. Cut on the flat dumpling.
4 (7.5-10s) STEEP LOW ANGLE from the floor, HANDHELD: Master Roshi near the lens, Bang taller behind him, both looking down in horror, cheeks still full. The chewing stops. Bang's mustache trembles. Their heads snap toward each other. Cut on the snap.
5 (10-13s) OVER-THE-SHOULDER past Master Roshi, fast PUSH-IN: his right palm snaps at Bang's chest. Bang, upright and calm, catches the wrist with his left hand and turns it past his ribs, one white ribbon curling off his fingers. Master Roshi stumbles a step forward. Cut on the step.
6 (13-16s) LOW ANGLE MEDIUM, TRACKING: Bang's open right palm drives at Master Roshi's face. Master Roshi bends far backward from the knees and it passes over his nose, beard whipping. He grins, still chewing. Behind him a stack of white paper rolls topples. Cut on the lean.
7 (16-18.5s) FLOOR CAMERA, quarter WHIP PAN: Master Roshi drops onto one hand and sweeps his purple shoe low across the floor at Bang's ankles. Bang's black shoes spring off the concrete and the sweep passes under them. Cut on the jump.
8 (18.5-21.5s) STEEP HIGH ANGLE above Bang's shoulder, fast CRANE DOWN: Bang falls palm first toward Master Roshi. Below, Master Roshi plants both feet wide, bends his knees and raises two open palms. Clear air between their hands. Cut just before they touch.
9 (21.5-24s) CLOSE on the hands, HANDHELD jolt: Bang's palm slams into Master Roshi's two palms. At contact, one stark black-and-white ink drawing, then full colour again. Master Roshi's knees sink, the concrete cracks under his shoes and a ring of dust bursts outward. Cut on the burst.
10 (24-30s) LOW WIDE down the aisle, short PULL-BACK: 0-2s the push throws them apart, shoes squeaking, Master Roshi sliding left, Bang sliding right -> 2-4s both stop in low guards and swallow their mouthfuls at the same moment, eyes locked -> 4-6s grey dust rolls toward the lens until it fills the frame.

TALK. Nobody speaks.
```

### Fixed version, clip 2, 30 seconds (use this one)

```text
SOUND. No music of any kind: no score, instruments, drums, singing or drones, first frame to last. Only voices, breathing and sound effects. Shoes, slaps, wind building to a roar; total silence from shot 7.

REFERENCE SHEET. The first frame is not part of the film: it is a reference sheet. Left column, top to bottom: Master Roshi, Bang, the Clerk, a steel sample cart with a black tray. Right side: the warehouse store. The sheet is silent. Hold it for an instant, then hard cut to the film, full frame; never show the sheet again.

30-second hand-drawn anime comedy fight: in a warehouse store, two old masters power up, smell fresh dumplings, stop dead, and are refused by a tired clerk.

CHARACTERS. MASTER ROSHI (top row): short, bald, red sunglasses, long white beard, orange tunic, purple trousers. BANG (second row): tall, lean, spiky white hair, white mustache, black turtleneck, off-white trousers. CLERK (third row): tired young man, red vest, blue polo, flat voice. A few blurred shoppers far behind. No blood. Damage stays once done.

EDITING. 10 shots, hard cuts only, continuity editing: each cut picks up the last move from a new angle. No jump cuts, repeats, fades or black frames. Screen direction kept across cuts: Master Roshi on the left, moving left to right; Bang on the right, moving right to left. Bright even store light throughout.

LOOK. Hand-drawn 2D anime, with the character designs of the sheet: clean thin even outline, flat colour, one hard-edged shadow tone, painted backgrounds. Solid, countable hands; short smears only on the fastest limb. Energy is a flat blue ball, wind is thin flat white ribbons. No text, subtitles or captions. No glow, no flash frames.

SHOTS.
1 (0-3s) Hard cut from the sheet straight into MEDIUM, TRACKING: grey dust fills the frame. Master Roshi bursts out of it, right fist first, at Bang. Bang steps back and knocks the fist upward with his left forearm. The dust streams off both of them. Cut on the knock.
2 (3-5.5s) OVER-THE-SHOULDER past Bang, HANDHELD: Bang spins and his heel whips round at head height. Master Roshi drops under it, beard flicking, one hand touching the floor, and springs backward out of reach. Cut on the spring.
3 (5.5-8.5s) LOW ANGLE WIDE, fast PUSH-IN: Bang sweeps both open hands in one big circle. A white ribbon of wind rolls off them and shoves Master Roshi back left, purple shoes squeaking, until his back bumps one shopping cart. He grins. Cut on the grin.
4 (8.5-11.5s) LOW ANGLE on Master Roshi alone, PUSH-IN: he drops into a deep wide stance and cups both hands at his right hip. A flat blue ball swells between his palms. Tunic and beard snap in the wind. Cut on the ball.
5 (11.5-14.5s) EXTREME LOW ANGLE on Bang alone, QUARTER ORBIT: he sinks low, two open hands drawing circles. White ribbons wrap round him, hair whipping upward, eyes narrow. Quarter turn only. Cut as he pushes off.
6 (14.5-17s) BODY CAMERA beside Master Roshi's shoulder, fast PUSH-IN: he charges down the aisle, blue ball held forward in both hands. Bang races straight at the lens, white ribbons streaming behind his palm. The gap closes in a split second. Cut just before they touch.
7 (17-20.5s) CLOSE two-shot in depth, LOCKED: 0-0.8s both are stopped dead, palms one inch apart; ball and ribbons vanish at once, leaving plain store light -> 0.8-3.5s hair and beard settle. Noses sniff twice. Both heads turn slowly to the same spot off frame. Cut on the look.
8 (20.5-23.5s) POV of CLERK across the steel counter, HANDHELD: a black tray of steaming golden dumplings in the near foreground. Master Roshi slides in from the left and Bang from the right, shoulders touching, smiling sweetly. Each reaches one hand toward the tray. Cut on the reach.
9 (23.5-26.5s) MEDIUM on CLERK alone behind the counter, facing the lens, short PUSH-IN: half-closed eyes, blank tired face, nobody else in frame. He raises one finger to chest height. CLERK: "One per customer." His face never changes. Cut on the last word.
10 (26.5-30s) CLOSE, POV of CLERK, slow PUSH-IN: 0-1s Master Roshi left and Bang right hold their sweet smiles, one eyebrow twitching -> 1-3.5s both smiles drop at once into the same furious stare straight into the lens. Steam drifts past their faces. Bang's mustache bristles.

TALK. Only the written line, in English, by the Clerk, mouth moving. Nobody else speaks. No subtitles.
```

Clip 1 ends in grey dust and clip 2 starts in it, so the join is hidden. Cut the sheet off the start of both.

### First try, clip A, 36 seconds (this one broke)

```text
SOUND. No music: no score, instruments, drums, singing or drones, first frame to last. Only voices, breathing and sound effects. Chewing, slaps, whooshes, squeaky wheels, faint store murmur. Dead silence in shot 5. No bells.

REFERENCE SHEET. First frame is a silent reference sheet, not part of the film. Left column, top to bottom: Master Roshi, Bang, Warehouse Clerk, steel dumpling sample cart. Right side: warehouse store. Hold an instant, then hard cut full frame; never show the sheet again.

36-second hand-drawn anime slapstick fight: in a lively warehouse store, Master Roshi and Bang grab the last free dumpling and fight across the aisles, neither letting go.

CHARACTERS. MASTER ROSHI (top row): short, compact, bald, red-framed sunglasses, white mustache and beard, orange tunic, purple pants, purple shoes. BANG (second row): tall, lean, spiky white hair, pale blue eyes, white mustache, black turtleneck, off-white pants, black shoes. CLERK (third row): tired mid-20s man, red vest with blank badge, light-blue polo, clear gloves. Blurred everyday shoppers push carts in background aisles. No blood. Damage stays once done.

EDITING. 16 shots, hard cuts only, continuity editing from new angles. No jump cuts, repeats, fades or black frames. Master Roshi faces right, Bang faces left. Bright store daylight throughout.

LOOK. Hand-drawn 2D anime with sheet designs: crisp modern TV cel animation, tapering dark outlines, two-step hard shadows, foreshortening, smeared limbs, ink speed lines. Grey floor, orange racks, golden-orange tunic, black turtleneck, red vest. No text, subtitles, captions, glow, lens flares, flash frames, or logos.

SHOTS.
1 (0-2s) Hard cut from sheet into EXTREME CLOSE-UP, fast PULL-BACK: gloved hands snap a full black tray onto steel, golden dumplings resting flat with toothpicks sticking straight up, trembling; blurred shoppers stroll behind. Cut on tray.
2 (2-4s) TOP-DOWN, LOCKED: four weathered hands blur in from left and right like machine parts. In 0.8s the tray is completely empty, spinning fast on the steel.
3 (4-6.5s) CLOSE two-shot in depth, HANDHELD: Master Roshi near left, Bang behind right, cheeks puffed chewing fast, clean faces; both tilt chins high staring innocently at ceiling lamps, avoiding eye contact.
4 (6.5-9s) LOW ANGLE MEDIUM, WHIP PAN: Clerk slides a second tray as shoppers pass behind. Blurred hands sweep low below his chest (clear of his face), emptying it mid-air. He stares down, blinking tiredly.
5 (9-12s) EXTREME CLOSE-UP, slow PUSH-IN: one last golden dumpling resting flat on the tray with one toothpick sticking straight up. ONLY Roshi's single right hand (thumb and index finger) left and Bang's single left hand (thumb and index finger) right pinch the upright toothpick tip, two hands only. Steam curls. Nobody moves.
6 (12-13.5s) EXTREME CLOSE-UP on Bang, QUARTER ORBIT: one thick spiky white eyebrow twitches. His pale blue eye slides sharply toward Master Roshi.
7 (13.5-16s) OVER-THE-SHOULDER past Bang, fast PUSH-IN: toothpick held high between them, their free hands slap, parry and deflect in tight martial bursts. Master Roshi still chews.
8 (16-18s) FLOOR CAMERA, HANDHELD: under the cart, a purple Kung Fu shoe and a black tai chi shoe trade rapid shin kicks. Pant cuffs whip. The steel cart rattles.
9 (18-20.5s) HIGH ANGLE, CRANE DOWN: they spin from the cart into the aisle like martial dancers, joined at the toothpick, free fists snapping, orange tunic and off-white pants whipping.
10 (20.5-22.5s) DUTCH ANGLE MEDIUM, TRACKING: each snatches a long baguette with his free hand. The loaves clash like swords. Crumbs burst. They lunge again.
11 (22.5-24s) CLOSE on Master Roshi, HANDHELD: baguettes locked by his face, he bites the end off Bang's loaf and chews happily behind his sunglasses. Bang gasps, offended.
12 (24-26.5s) LOW ANGLE WIDE, fast PUSH-IN: Bang swings up a giant toilet paper pack as a shield. Master Roshi drives a compact shoulder slam into it. It bursts into white rolls and streamers.
13 (26.5-28.5s) STEEP HIGH ANGLE, TRACKING: tangled in paper streamers, still pinching the toothpick, they slide down the aisle on their backs, kicking each other.
14 (28.5-30.5s) FOREGROUND FRAME through chair legs, LOCKED: they tumble into two brown massage chairs, arms stretched across the gap, dumpling held safely between them.
15 (30.5-33.5s) CLOSE two-shot in depth, slow PUSH-IN: chairs buzz. Both faces wobble into bliss, Roshi's sunglasses slipping slightly, white mustaches and Bang's thick eyebrows jiggling.
16 (33.5-36s) EXTREME LOW ANGLE, fast CRANE UP: both snap alert, launching out of the chairs together, toothpick thrust high at camera, free fists cocked, paper scraps whirling.

TALK. Nobody speaks.
```

### First try, clip B, 36 seconds (this one broke)

```text
SOUND. No music: no score, instruments, drums, singing or drones, first frame to last. Only voices, breathing and sound effects. Wind and crashing carts build, then sudden total silence at shot 11. No bells.

REFERENCE SHEET. First frame is a silent reference sheet, not part of the film. Left column, top to bottom: Master Roshi, Bang, Warehouse Clerk, steel dumpling sample cart. Right side: warehouse store. Hold an instant, then hard cut full frame; never show the sheet again.

36-second hand-drawn anime slapstick fight: Master Roshi and Bang lose their dumpling, unleash absurd martial-arts attacks in a lively warehouse store, then stop dead for a fresh tray and are refused.

CHARACTERS. MASTER ROSHI (top row): short, compact, bald, red-framed sunglasses, white mustache and beard, orange tunic, purple pants, purple shoes. BANG (second row): tall, lean, spiky white hair, pale blue eyes, white mustache, black turtleneck, off-white pants, black shoes. CLERK (third row): tired mid-20s man, red vest with blank badge, light-blue polo, clear gloves; flat weary voice. Blurred shoppers scatter in background aisles. No blood. Damage stays once done.

EDITING. 15 shots, hard cuts only, continuity editing from new angles. No jump cuts, repeats, fades or black frames. Master Roshi faces right, Bang faces left. Bright store daylight throughout.

LOOK. Hand-drawn 2D anime with sheet designs: crisp modern TV cel animation, tapering dark outlines, two-step hard shadows, foreshortening, smeared limbs, ink speed lines. Grey floor, orange racks, golden-orange tunic, black turtleneck, red vest. No text, subtitles, captions, glow, lens flares, flash frames, or logos.

SHOTS.
1 (0-1.5s) Hard cut from sheet into EXTREME CLOSE-UP, HANDHELD: two weathered hands wrench one upright toothpick stuck in a golden dumpling. It bends, then snaps. The dumpling pops upward out of frame.
2 (1.5-4s) TOP-DOWN, fast CRANE UP: the dumpling tumbles toward camera. Far below, Master Roshi and Bang leap after it, arms stretched, faces desperate.
3 (4-5.5s) CLOSE two-shot in depth, HANDHELD jolt: their foreheads bonk mid-air. Cheeks ripple, Roshi's sunglasses bounce. The dumpling drops between their noses.
4 (5.5-7.5s) FLOOR CAMERA, fast PUSH-IN: the dumpling splats on grey concrete near the lens. Behind it both masters crash flat on their bellies, reaching, one inch short.
5 (7.5-9.5s) LOW ANGLE, TRACKING: a small round robot floor cleaner rolls calmly in, sweeps over the dumpling, and glides away. The floor behind it is spotless.
6 (9.5-12s) CLOSE on both faces in depth, slow PUSH-IN: lips tremble, tears peek beneath Roshi's sunglasses and Bang's blue eyes water. Then teeth clench, veins pop, heads snap toward each other.
7 (12-15s) STEEP LOW ANGLE on Master Roshi, fast PULL-BACK REVEAL: he stamps his purple Kung Fu shoe hard. Behind him every silver shopping cart rears up into one towering curling wave.
8 (15-18s) EXTREME LOW ANGLE on Bang, QUARTER ORBIT: he swirls both hands in flowing martial circles. Thousands of blank paper coupons spiral up around him into a roaring tornado, spiky white hair streaming.
9 (18-20.5s) EXTREME WIDE, CRANE UP: silver cart wave and paper tornado grind toward each other down the aisle. Orange racks lean apart. The ceiling lifts off like a lid, showing blue sky.
10 (20.5-23s) BODY CAMERA beside Master Roshi's shoulder, fast PUSH-IN: both masters charge screaming through flying carts and paper. Fists swell huge toward the lens and stop dead, one inch apart.
11 (23-25s) CLOSE two-shot in depth, LOCKED: frozen fist to fist, only paper drifting. Both heads angle sideways toward the same spot. Noses sniff twice.
12 (25-27s) HIGH ANGLE, WHIP PAN: ceiling drops back on, crooked. Carts clatter down. Through settling dust, Clerk calmly slides a steaming fresh dumpling tray (upright toothpicks) onto the cart.
13 (27-29.5s) OVER-THE-SHOULDER past Clerk's red vest, fast PUSH-IN: Master Roshi and Bang appear at the cart in a blur, side by side, outfits dusty, smiling sweetly, hands darting for the tray.
14 (29.5-32s) MEDIUM on Clerk, low angle, PUSH-IN: he lifts one gloved finger, tired face completely blank. Reaching hands freeze at the tray edge. CLERK: "One per customer."
15 (32-36s) CLOSE two-shot from Clerk's viewpoint, slow PUSH-IN: 0-1.5s Master Roshi and Bang stand shoulder to shoulder, sweet smiles dropping -> 1.5-4s camera closes tight as Roshi's sunglasses glint fiercely and Bang's pale blue eyes narrow to furious slits aimed straight at lens. White mustaches and eyebrows bristle. Paper drifts past.

TALK. Only the written line, in English, by Clerk, mouth moving. Nobody else speaks. No subtitles.
```
