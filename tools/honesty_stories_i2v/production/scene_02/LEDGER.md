# Scene 02 budget ledger

Shared hard cap: $20.00 for the video project. Balance carried from `../scene_01/LEDGER.md`, which is left unchanged: $2.46 counted.

| # | Date | Purpose | Model | Estimate | Actual | Counted |
|---|---|---|---|---|---|---|
| 1 | 2026-12-26 | Asset 01: range interior v1 | google/nano-banana-3/edit | $0.0690 | charge not exposed; model reports usage.cost $0.0762 | $0.08 |
| 2 | 2026-12-26 | Asset 01 v2: local correction (targets, banner) | none (PIL) | $0.00 | no paid call | $0.00 |
| 3 | 2026-12-26 | Shot 01 entering-range starting image v1 | google/nano-banana-3/edit | $0.0711 | charge not exposed; model reports usage.cost $0.0889 | $0.09 |
| 4 | 2026-12-26 | Shot 01 walking video v1 (5 s, 480p) | kling/v4.5-preview/image-to-video | $0.33 | not exposed | $0.33 |
| 5 | 2026-12-26 | Shot 03 pistol detail image v1 | google/nano-banana-3/edit | $0.0710 | charge not exposed; model reports usage.cost $0.0951 | $0.10 |
| 6 | 2026-12-26 | Pistol detail v2: local background and reframing | none (PIL) | $0.00 | no paid call | $0.00 |
| 7 | 2026-12-26 | Pistol detail v3: masked finger edit (approved) | google/nano-banana-3/edit | $0.0707 | charge not exposed; model reports usage.cost $0.0705 | $0.07 |
| 8 | 2026-12-26 | Shot 03 pistol stability video v1 (4 s, 480p) | kling/v4.5-preview/image-to-video | $0.264 | not exposed | $0.26 |
| 9 | 2026-12-26 | Shot 03 final candidate: local push-in on approved still | none (PIL, FFmpeg) | $0.00 | no paid call | $0.00 |
| 10 | 2026-12-26 | Shot 02 face close-up starting image v1 | google/nano-banana-3/edit | $0.0771 | charge not exposed; model reports usage.cost $0.0718 | $0.07 |
| 11 | 2026-12-26 | Shot 02 close-up v2: local background blur | none (PIL, NumPy) | $0.00 | no paid call | $0.00 |
| 12 | 2026-12-26 | Shot 02 final candidate: local push-in on approved still | none (PIL, FFmpeg) | $0.00 | no paid call | $0.00 |
| 13 | 2026-12-26 | Shot 04A aiming still v1 (approved prompt) | google/nano-banana-3/edit | about $0.07 | charge not exposed; model reports usage.cost $0.0743 | $0.07 |
| 14 | 2026-12-26 | Shot 05 observers still v1 | google/nano-banana-3/edit | $0.0686 | charge not exposed; model reports usage.cost $0.0821 | $0.09 |
| 15 | 2026-12-26 | Shot 06A lowering still v1 | google/nano-banana-3/edit | $0.0787 | charge not exposed; model reports usage.cost $0.0731 | $0.08 |
| 16 | 2026-12-26 | Shot 06B closing portrait v1 | google/nano-banana-3/edit | $0.0767 | charge not exposed; model reports usage.cost $0.0708 | $0.08 |
| 17 | 2026-12-26 | Shot 04A aiming clip, 5 s at 480p | kling/v4.5-preview/image-to-video | $0.330 | charge not exposed | $0.33 |
| 18 | 2026-12-26 | Shot 05 observers clip, 4 s at 480p | kling/v4.5-preview/image-to-video | $0.264 | charge not exposed | $0.27 |
| 19 | 2026-12-26 | Shot 06A closing clip, 3 s at 480p | kling/v4.5-preview/image-to-video | $0.198 | charge not exposed | $0.20 |
| 20 | 2026-12-26 | Scene 02 assembly | local FFmpeg | $0.00 | no paid call | $0.00 |

**Counted: $4.58 total. Remaining: $15.42** ($15.06 if Scene 01's free-use stills were in fact charged). New entries round up for budgeting; amounts and balance are estimates, not confirmed charges or live account balance.

## Entry 1
- request_id: `01a2b2ff-f5eb-7811-82dd-78c26331133f`
- Settings: num_images 1, aspect_ratio 16:9, resolution 2K, output_format png
- Reference: `tools/honesty_stories_i2v/assets/karoly_walk_start.png` (architecture family, palette, finish)
- Output: `starting_images/sc02_a1_range_interior_v1.png` (2720x1530, SHA-256 `d072a176cf3ce87e568e558e111d191d9d6b0aa43dc29f0621f2d8f6b21b5d83`)
- Status: kept unchanged; superseded for review by v2
- Prompt summary: empty mid-1930s Hungarian military academy indoor range; tall arched windows; wooden booths with brass rails; six plain silhouettes with no rings or numbers; spectator rail; plain red, white and green banner; open floor; no people, modern items or text.

## Entry 2
- Script: `starting_images/correct_range_interior.py`
- Output: `starting_images/sc02_a1_range_interior_v2.png` (2720x1530, SHA-256 starts `c6fceb1e0f97b45f`)
- Changes: six identical, evenly spaced full-height silhouettes; banner stripes horizontal (red, white, green); pixels outside the target and banner areas are identical to v1
- Status: approved by user on 2026-12-26 as the environment base. Conditions: targets stay distant and small, no target close-ups; Károly stays on the open floor, not at the booths.

## Entry 3
- request_id: `01a2b306-74a9-70a1-bd9e-1a23dca9bbdb`
- Settings: same as entry 1
- References in order: `sc02_a1_range_interior_v2.png` (location), Scene 01 character sheet v2 (identity)
- Output: `starting_images/sc02_s01_entering_v1.png` (2720x1530, SHA-256 `1a65687bb3b0d8443c4a400d5d417db98de30ffc65f816cf4e33f65149177f59`)
- Status: image approved by user on 2026-12-26; video not approved (separate gate)
- Direction for any video: he enters like someone who belongs there, with quiet confidence; no hero walk or exaggerated expression. Review the screen-right fingers.
- Observed: face matches; black boots, no cap; targets and banner unchanged; he is about 65% of frame height (55% requested); no doorway, unlike the shot breakdown; screen-right hand has slightly odd curled fingers.
- Prompt summary: keep the hall exactly; add Károly once, walking across the open floor in three-quarter view toward screen-right, empty hands, no weapon.

## Entry 4
- request_id: `01a2b309-74f6-7fe0-abc1-ac8d559f38d5`
- Settings: duration 5, resolution 480p, safety checker on
- Output: `videos/sc02_s01_entering_v1.mp4` (848x480, 24 fps, 121 frames, 5.04 s, AAC audio to be stripped; SHA-256 `baa87db9386cc6055bf48e93f217e970aa2b135d8b36c651d921dd151a9151fe`)
- Status: video approved by user on 2026-12-26
- Observed: face, uniform, boots, hands, targets and banner hold in sampled frames; he grows slightly (about 63% to 71% of frame height); camera pans right, and the rail then he partly cover targets.
- Prompt summary: a few relaxed steps toward screen-right, quiet confidence, gentle tracking, unchanged hall and targets, no new people or objects.

## Entry 5
- request_id: `01a2b30f-4c61-7a12-8eb7-969307d61d30`
- Settings: same as entry 1
- References in order: `sc02_s01_entering_v1.png` (hall and light), Scene 01 character sheet v2 (skin, sleeve)
- Output: `starting_images/sc02_s03_pistol_detail_v1.png` (2720x1530, SHA-256 `ca2e823e47dcbff1ecdccc86cfa917c18ca2fdf234a416f3fed8bf1f5acee3c3`)
- Status: superseded; kept unchanged

## Entry 6
- Script: `starting_images/revise_pistol_detail.py`
- Output: `starting_images/sc02_s03_pistol_detail_v2.png` (2570x1446, SHA-256 starts `488f75afb2a2aa3e`), mask `sc02_s03_finger_mask.png`
- Changes: background from blurred approved range v2; reframed to remove the chin
- Status: superseded by v3; finger edit approved by user
- Observed: faint pale rim around the trigger guard.

## Entry 7
- request_id: `01a2b315-4fa3-7873-8efe-d4747472fa03`
- Inputs: v2 with `sc02_s03_finger_mask.png` as `mask_url`; only the masked area composited back onto v2
- Output: `starting_images/sc02_s03_pistol_detail_v3.png` (2570x1446, SHA-256 starts `a32e1ecb86ec2f0f`)

## Entry 8
- request_id: `01a2b318-e26a-7582-83c3-41fa1cf9c459`
- Settings: duration 4, resolution 480p, safety checker on
- Output: `videos/sc02_s03_pistol_v1.mp4` (848x480, 24 fps, 97 frames, 4.04 s, AAC audio to be stripped; SHA-256 `389558ed296ba83af2856e85221d0e417731cea0e274fab638559489d8542a0e`)
- Status: stability test only; user chose the still push-in instead. Kept unchanged.
- Observed: finger, trigger, guard and grip hold in all 97 aligned frames; no flash; camera pushes in about 25%, more than the subtle drift requested.
- Prompt summary: hand and pistol motionless, finger outside the guard, very subtle drift, nothing fired.

## Entry 9
- Script: `render_shot_03.py` (shared `Renderer`, then a lossless colour tag)
- Source: `starting_images/sc02_s03_pistol_detail_v3.png`, unchanged
- Output: `videos/sc02_s03_pistol_pushin_v1.mp4` (1280x720, 30 fps, 120 frames, 4.000 s, no audio; SHA-256 starts `f107de9fa4fcd2fb`)
- Motion: 1.00x to 1.05x, eased, toward the front sight
- Status: approved and locked by user on 2026-12-26 as the Shot 03 output
- Observed: faint pale rim beside the frame looks the same at start and end.

## Entry 10
- request_id: `01a2b320-785b-7e61-8723-0dd285765c4b`
- Settings: same as entry 1
- References in order: character sheet v2, Scene 01 close-up (identity), `sc02_s01_entering_v1.png` (hall)
- Output: `starting_images/sc02_s02_closeup_v1.png` (2720x1530, SHA-256 `716f63de7ef3622c0d3ece1c18d1374a24ec778e0f5ae22c6182941efef4d80a`)
- Status: superseded by v2 for review; kept unchanged
- Observed: face, hair, eyes and collar match; background is sharp instead of soft, shows no silhouette targets and adds a radiator.

## Entry 11
- Script: `starting_images/blur_closeup_background.py`
- Output: `starting_images/sc02_s02_closeup_v2.png` (2720x1530, SHA-256 starts `733f1c46e2af449b`); comparison `sc02_s02_closeup_v1_v2_compare.png`
- Changes: background blur only; the figure's interior is pixel-identical to v1, a narrow edge band is blended
- Status: image approved by user on 2026-12-26; video not approved
- Observed at high zoom: far-eye lash tips beyond the face line are softened away; a tiny bright fleck on the far jaw edge.

## Entry 12
- Script: `render_shot_02.py` (shared `Renderer`, then a lossless colour tag)
- Source: `starting_images/sc02_s02_closeup_v2.png`, unchanged
- Output: `videos/sc02_s02_closeup_pushin_v1.mp4` (1280x720, 30 fps, 120 frames, 4.000 s, no audio; SHA-256 starts `e37322f375798936`)
- Motion: 1.00x to 1.04x, eased, toward the eyes; no facial animation
- Status: approved and locked by user on 2026-12-26 as the Shot 02 output

## Entry 13
- request_id: `01a2b32d-5314-7212-9863-af228579e00f` (the submitting helper crashed afterwards; confirmed in request history, not resubmitted)
- References in order: character sheet v2, pistol detail v3, Shot 02 close-up v2, range v2
- Prompt: the user-approved prompt (aiming pose, finger along the frame, side view toward screen-right, window wall, no targets)
- Output: `starting_images/sc02_s04a_aiming_v1.png` (2720x1530, SHA-256 starts `0839545de2c8c305`)
- Status: accepted as is by user on 2026-12-26; correction dropped
- Observed: face and pistol match; finger as in the approved still; eye sits well above the sights and the barrel tilts slightly up; background sharp and shows an empty backstop.
- Status: approved by user on 2026-12-26 as the pistol design reference; video not approved. Use for design only, not as the firing finger position.
- Observed: index finger is straight, but it lies across the top of the trigger guard opening, not fully along the frame; fingertip ends at the front of the guard.
- Prompt summary: right hand and pistol in side profile facing screen-right, generic 1930s small-calibre target pistol, soft hall background.

## Entries 14–16: Scene 02 image batch
- Model: `google/nano-banana-3/edit`; one PNG per request, 16:9, 2K; no retries.
- Reference URLs and full request parameters are retained in fal request history under the IDs below. Charges are unconfirmed.
- **14:** `01a2b338-cbbc-7273-a67c-bdc480240a6f`; `starting_images/sc02_s05_observers_v1.png`; approved in the consolidated image review.
	- Prompt: Cinematic semi-realistic 1930s Hungarian military shooting hall, same architecture, windows, wooden spectator rail, light and muted colours as reference. Four anonymous adult fellow shooters and officers stand quietly behind the wooden rail, observing toward screen right. Olive period-style uniforms, modest caps, restrained expressions of respect and attentive recognition; no surprise, celebration, or gestures. Medium group composition, natural faces and hands. Károly is absent. Distant targets remain small. No modern equipment, legible text, logos, invented insignia, or watermarks.
- **15:** `01a2b338-cba6-7c10-b6ef-b2450901495f`; `starting_images/sc02_s06a_lowering_v1.png`; approved in the consolidated image review.
	- Prompt: One cinematic semi-realistic frame of Károly at the approved 1930s indoor shooting hall, medium shot, calm after target practice. Preserve the same face and dark swept-back hair from the character sheet and aiming still; olive uniform with plain red collar patches, brown belt, black boots if visible, no cap. Show him once, with his right hand holding the same generic dark-steel sporting pistol with wooden grip from the pistol reference, right arm lowered naturally and muzzle angled down toward the range, left arm relaxed. Natural anatomy, composed expression, matching warm window light and architecture. No firing, smoke, dramatic gesture, other people, text, invented insignia, logos or watermarks.
- **16:** `01a2b338-cc12-7ad1-afd5-02177c83f615`; `starting_images/sc02_s06b_face_v1.png`; approved in the consolidated image review.
	- Prompt: Cinematic semi-realistic closing portrait in the same 1930s indoor shooting hall. Preserve Károly's exact face, age, clean-shaven jaw, dark brown swept-back wavy hair and olive uniform with plain red collar patches from the approved references, no cap. Head and shoulders in a distinct three-quarter angle, calm and composed after practice, eyes lifted subtly toward the distance, mouth closed, no smile. Soft warm window light and softly blurred wooden hall, restrained mood, no other people, no pistol, no text, invented insignia, logos or watermarks.

## Entries 17–20: animation and assembly
- User approved the three new stills as a set; each video was submitted once, with no retries. Full inputs are retained in fal request history.
- **17:** `01a2b33c-b892-7312-a4de-85467c18b4be`; `videos/sc02_s04a_aiming_v1.mp4`; source `sc02_s04a_aiming_v1.png`; requested restrained recoil and a subtle push. The scene uses the first 4.5 seconds of the 5-second clip.
- **18:** `01a2b33c-b93c-74a2-b781-a679f3b31d96`; `videos/sc02_s05_observers_v1.mp4`; source `sc02_s05_observers_v1.png`; requested restrained observation and gentle camera drift.
- **19:** `01a2b33c-b92c-7a61-b8f7-0d6f27659c4c`; `videos/sc02_s06a_lowering_v1.mp4`; source `sc02_s06a_lowering_v1.png`; requested subtle settling of the already lowered arm.
- Assembly: `assemble_scene_02.sh`; output `output/scene_02_draft_v1.mp4` (H.264, 1280x720, 30 fps, 840 frames, 28.000 seconds, no audio). SHA-256 `6e449d5763daec2cb73f3f21f3168c0020369ca2d3af3d144a0041d3fa6f491e`.
- Draft awaiting complete-scene playback review; Scene 01 unchanged. Source 480p clips are upscaled; the 04B and 06B cutaways are local still push-ins. The 10-frame dissolve is included inside the fixed 28-second timeline.
