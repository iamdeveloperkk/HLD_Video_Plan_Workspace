# Scene 01 budget ledger and generation log

Hard cap: $20.00 (images and video together). fal tools expose no balance or charge history.

| # | Date | Purpose | Model | Estimate | Actual | Counted |
|---|---|---|---|---|---|---|
| 1 | 2026-12-26 | Courtyard clip (alternate, made before this budget was set) | kling/v4.5-preview/image-to-video | $0.33 | not exposed | $0.33 |
| 2 | 2026-12-26 | Gate A character sheet v1 | google/nano-banana-3/edit | $0.0704 | free use (5 left before, 4 after); model reports usage.cost $0.0696 | $0.00 |
| 3 | 2026-12-26 | Gate A character sheet v2 (style revision) | google/nano-banana-3/edit | $0.0704 | submitted with `free: true`; model reports usage.cost $0.0706; 3 free uses expected | $0.00 |
| 4 | 2026-12-26 | Gate B Shot 01 aerial starting image v1 | google/nano-banana-3/edit | $0.0704 | submitted with `free: true`; model reports usage.cost $0.0669; 2 free uses expected | $0.00 |
| 5 | 2026-12-26 | Gate C Shot 01 aerial video v1 (6 s, 480p) | kling/v4.5-preview/image-to-video | $0.396 | not exposed | $0.40 |
| 6 | 2026-12-26 | Gate C Shot 02 campus video v1 (6 s, 480p) | kling/v4.5-preview/image-to-video | $0.396 | not exposed | $0.40 |
| 7 | 2026-12-26 | Gate B Shot 03 walking starting image v1 | google/nano-banana-3/edit | $0.0704 | submitted with `free: true`; model reports usage.cost $0.0853; 1 free use expected | $0.00 |
| 8 | 2026-12-26 | Gate C Shot 03 walking video v1 (8 s, 480p) | kling/v4.5-preview/image-to-video | $0.528 | not exposed | $0.53 |
| 9 | 2026-12-26 | Gate B Shot 04 close-up starting image v1 | google/nano-banana-3/edit | $0.0704 | submitted with `free: true`; model reports usage.cost $0.0691; 0 free uses expected | $0.00 |
| 10 | 2026-12-26 | Gate C Shot 04 close-up video v1 (6 s, 480p) | kling/v4.5-preview/image-to-video | $0.396 | not exposed | $0.40 |
| 11 | 2026-12-26 | Gate B Shot 05 range starting image v1 (paid) | google/nano-banana-3/edit | $0.0711 | model reports usage.cost $0.0709; no free-use field | $0.07 |
| 12 | 2026-12-26 | Gate B Shot 05 masked pistol edit (paid) | google/nano-banana-3/edit | $0.0708 | model reports usage.cost $0.0747 | $0.07 |
| 13 | 2026-12-26 | Gate C Shot 05 range video v1 (4 s, 480p) | kling/v4.5-preview/image-to-video | $0.264 | not exposed | $0.26 |

**Counted: $2.46. Remaining: $17.54** ($17.18 if entries 2, 3, 4, 7 and 9 were in fact charged).

## Production notes
- Master character reference: `gate_a_character_sheet/karoly_character_sheet_v2.png`, approved by the user on 2026-12-26.
- The red collar patches distinguish Károly from other soldiers; their historical accuracy is unverified.
- Black boots and no cap are creative continuity choices, not historical facts.

## Forecast
- Five videos, 30 s at 480p, $0.066 per second: $1.98
- Five starting images: up to 4 free, then about $0.07 each
- Expected total without regenerations: about $2.38

## Entry 2 details
- request_id: `01a2b16f-a9bd-71b0-867d-9759b4580ee9`
- Settings: num_images 1, aspect_ratio 16:9, resolution 2K, output_format png
- References in order: `references/k2_face_reference_no_banner.png`, `references/k4_uniform_reference.png`
- Output: `gate_a_character_sheet/karoly_character_sheet_v1.png` (2720x1530, SHA-256 `4cc85ba86afa3a197ef182bab4d116d8b3d9eea8cc2fa9039b4b7c99f9da0572`)
- Status: superseded by v2

Prompt:

> Create a single character model sheet of one man for an animated historical film. Image 1 is the identity reference: keep exactly his face shape, strong jaw, straight nose, heavy brows, clean-shaven skin and dark brown wavy hair swept back from a high forehead with shorter sides. Image 2 is the body and uniform reference only: lean athletic build, upright confident posture, olive-brown military tunic with stand collar and plain red collar patches without any emblem, plain shoulder straps, two chest flap pockets, two lower flap pockets, plain brass buttons, brown leather belt, matching olive breeches, tall knee-high boots. CHANGE THE BOOTS TO BLACK polished leather. He wears NO cap and no headwear in every view. Layout, left to right on one plain light warm-grey studio background: (1) full body, front view; (2) full body, three-quarter view; (3) full body, side profile facing right; (4) on the far right, a large head-and-shoulders face close-up in slight three-quarter view. All views show the same man, same age about 28, same proportions, same uniform, standing relaxed and upright with arms at his sides, feet fully visible on one shared ground line, nothing cropped. Calm, determined, disciplined expression. A few natural loose strands of hair, no exaggerated styling. Style: semi-realistic cinematic painted animation with soft realistic shading, natural skin and fabric texture, warm soft daylight, muted period colour palette; not a photograph, not a flat poster, no heavy black outlines. Do not include any text, letters, numbers, labels, captions, logos, watermarks, medals, rank insignia, weapons, flags or other people.

## Entry 3 details
- request_id: `01a2b174-d9c2-7e01-8097-504c05f4a5fb`
- Settings: same as entry 2, with `free_only=true`
- References in order: sheet v1 (identity and layout), `bg_campus_courtyard.png` (lighting and texture only)
- Output: `gate_a_character_sheet/karoly_character_sheet_v2.png` (2720x1530, SHA-256 `1b718a21c07f1ee4d3eba9ec4e106442ac3b56af5c0ec222eb37bee1b427ed45`)
- Status: approved as master character reference
- Prompt summary: keep the same man, uniform, black boots, no cap and four-view layout; match the campus image's daylight, shadows and texture; remove outlines and flat shading; no text or insignia.

## Entry 4 details
- request_id: `01a2b177-d589-7413-ad66-efb34dae864e`
- Settings: same as entry 2, with `free_only=true`
- Reference: `tools/honesty_stories_i2v/assets/karoly_walk_start.png` (architecture, light and colour)
- Output: `gate_b_starting_images/shot_01_aerial_v1.png` (2720x1530, SHA-256 `68226c87c3b30e112ab6280abd4c4486e6200fcad2b439d597b1730627624def`)
- Status: image approved by user on 2026-12-26
- Prompt summary: true elevated aerial view of the same academy, about 50 m up and 30 degrees down; same building, banners, flag, warm light; 1930s surroundings; no people, vehicles, modern items or text.

## Entry 5 details
- request_id: `01a2b17c-ce67-7522-9115-5b05d2382476`
- Settings: duration 6, resolution 480p, safety checker on
- Start image: `gate_b_starting_images/shot_01_aerial_v1.png`
- Output: `gate_c_videos/shot_01_aerial_v1.mp4` (848x480, 24 fps, 145 frames, 6.04 s, AAC audio to be stripped; SHA-256 `259b5bd6f4c8a4567034d5cdf186a7f5eb767fbefac5a8b9cb26774cd5480c04`)
- Status: video approved by user on 2026-12-26
- Prompt summary: slow aerial descent and forward push with slight left-to-right drift; rigid architecture; flag, banners and leaves move gently; no people or new objects.

## Shot 02 starting image
- Candidate: `gate_b_starting_images/shot_02_campus_candidate_existing.png`, an unchanged copy of `AssetFolder/environments/military_campus_1938/bg_campus_courtyard.png` (1672x941, SHA-256 `67b221163818fce87caf4de2c82ede722344cbbffd6b2e09bb351c7babd42421`)
- Cost: $0.00, no generation
- Status: image approved by user on 2026-12-26

## Entry 6 details
- request_id: `01a2b180-c061-70e2-bef3-074a1a772e06`
- Settings: duration 6, resolution 480p, safety checker on
- Output: `gate_c_videos/shot_02_campus_v1.mp4` (848x480, 24 fps, 145 frames, 6.04 s, AAC audio to be stripped; SHA-256 `abcf6a50af83cafea48d01dc9ae156c35ba53a39311cd86454ab9f9d20a394c8`)
- Status: video approved by user on 2026-12-26
- Observed: formation and officer hold; small distant figures move despite the prompt, and one appears then shrinks away.
- Prompt summary: slow forward push; soldiers completely still; only flag, banners and leaves move.

## Entry 7 details
- request_id: `01a2b187-78ee-7091-bfdc-44ca1e9248b5`
- Settings: same as entry 2, with `free_only=true`
- References in order: sheet v2 (identity), `assets/karoly_walk_start.png` (location and light)
- Output: `gate_b_starting_images/shot_03_walking_v1.png` (2720x1530, SHA-256 `261d8eff6325b64f842ab0e4869c66ded78481113a056d3093668f046d770dc6`)
- Status: image approved by user on 2026-12-26
- Prompt summary: same man once, full body, right of centre, walking toward camera at three-quarter angle, black boots, no cap; four still soldiers at left; no text or insignia.

## Entry 8 details
- request_id: `01a2b189-ed19-7690-8e8a-1ddc3e00c889`
- Settings: duration 8, resolution 480p, safety checker on
- Output: `gate_c_videos/shot_03_walking_v1.mp4` (848x480, 24 fps, 193 frames, 8.04 s, AAC audio to be stripped; SHA-256 `f916102d40aceb28200696e557f0827532a6c2287aae3947f68dd61ecea0dfe3`)
- Status: video approved by user on 2026-12-26
- Observed: face, uniform and boots hold in sampled frames; he grows slightly (about 65% to 70% of frame height); a foreground hedge comes into view as the camera retreats.
- Prompt summary: slow natural walk, very subtle camera retreat, minimal arm swing, background soldiers still.

## Entry 9 details
- request_id: `01a2b2df-8077-7a30-b94b-11599235392a`
- Settings: same as entry 2, with `free_only=true`
- References in order: sheet v2 (identity), `shot_03_walking_v1.png` (location and light)
- Output: `gate_b_starting_images/shot_04_closeup_v1.png` (2720x1530, SHA-256 `7d812f4a68aa2cd8e266643c81b492b211a0f89f34d8a702173b5c552cb48d77`)
- Status: image approved by user on 2026-12-26
- Observed: face matches the master; he faces slightly screen-left although screen-right was requested; the arcaded background differs from earlier shots and is only slightly soft.
- Prompt summary: head-and-chest close-up, right of centre, determined, hair in a light breeze, no cap, no people, text or insignia.

## Entry 10 details
- request_id: `01a2b2e0-da43-77b3-a3d8-70e27ec360a5`
- Settings: duration 6, resolution 480p, safety checker on
- Output: `gate_c_videos/shot_04_closeup_v1.mp4` (848x480, 24 fps, 145 frames, 6.04 s, AAC audio to be stripped; SHA-256 `92c59f8be653ac94d94d05cf96e93a5e7c29a26bec8a3074a61459a4dd048a94`)
- Status: video approved by user on 2026-12-26
- Observed: identity, uniform and background hold in sampled frames; natural blinking; the requested push-in is barely visible (the planned 1.00x to 1.08x can be added at assembly at no cost).
- Prompt summary: very slow push-in, calm determined expression, one blink, slight hair movement, still background.

## Entry 11 details
- request_id: `01a2b2e5-db1f-77b0-9b73-e7e4d70e51a6`
- Settings: same as entry 2, without `free_only`
- References in order: sheet v2 (identity), `assets/karoly_walk_start.png` (light and style)
- Output: `gate_b_starting_images/shot_05_range_v1.png` (2720x1530, SHA-256 `4a59bc262343a326e870fe630344a040c053e3e3342311e4da02dec76f772ca2`)
- Local edit, $0.00: `shot_05_range_v2.png` removes the printed target numbers, made by `remove_target_numbers.py` (SHA-256 `7fd378d9d2b18522bdd2300f6ccd1cc02b0a7370746a8c5b518a27bfb1a4d1af`)
- Status: superseded by v3
- Observed: right-handed stance, face matches; pistol looks Luger-style (not verified for Takacs); level barrel points above the bullseye.
- Prompt summary: one-handed right-arm stance on the right third, chest to camera, black boots, no cap; single target at left; no other people.

## Entry 12 details
- request_id: `01a2b2e9-73bb-71e0-9c59-fd38605f57f9`
- Local edit, $0.00: target raised 184 px to the sight line (`prepare_shot_05_revision.py` writes `shot_05_edit_guide.png` and `shot_05_edit_mask.png`)
- Paid edit: pistol and hand only, via `mask_url`; only that area is composited back (`finish_shot_05_revision.py`)
- Output: `gate_b_starting_images/shot_05_range_v3.png` (2720x1530, SHA-256 `7d4b5612235559a6cfb259a7b6d54418066dc69f88ab44fda2e8aebe7f5ab3c7`)
- Status: image approved by user on 2026-12-26
- Prompt summary: plain generic 1930s sporting target pistol, no toggle joint or markings, barrel level at the same height, same hand and arm.

## Entry 13 details
- request_id: `01a2b2eb-4af5-7230-9fcc-e67251991450`
- Settings: duration 4, resolution 480p, safety checker on
- Start image: `gate_b_starting_images/shot_05_range_v3.png`
- Output: `gate_c_videos/shot_05_range_v1.mp4` (848x480, 24 fps, 97 frames, 4.04 s, AAC audio to be stripped; SHA-256 `4cd87d11ccc3303ef6999ba17b5012290bb07ee919178e344d8c19618d1a3266`)
- Status: video approved by user on 2026-12-26
- Observed: pistol and hand steady, no muzzle flash; push-in very slight; enlarged, the pistol's angled grip and slim barrel still resemble a Luger (not verified for Takacs).
- Prompt summary: aim held motionless, subtle breathing and hair, restrained push-in, nothing fired.

## Scene assembly (local, $0.00)
- Script: `assemble_scene_01.py` (uses the shared `Renderer`; checks the five approved clip hashes)
- Output for review: `output/scene_01_draft_v2.mp4` (1280x720, 30 fps, 900 frames, 30.000 s, H.264, no audio; SHA-256 `08c28d6e8f66dac116567aaace14bc7eaa3474c2fc73ca42fca016afbf97749b`)
- `scene_01_draft_v1.mp4` is superseded: same edit, without the colour tag
- Timing: 6 + 6 + 8 + 6 + 4 s; 1 s opening fade; 10-frame crossfade inside Shot 05 from 26.0 s
- Zooms: Shot 04 1.00x to 1.08x, Shot 05 1.00x to 1.04x
- Caption: "Károly Takacs" (accented) 13.5 to 15.0 s
- 24 to 30 fps by repeating frames, no interpolation; 848x480 upscaled, no added detail
- Status: awaiting full-scene review; not locked
