# Scene 02: asset manifest

Status: **assembled draft awaiting complete-scene review**. The user approved the three new stills together. Checked 2026-12-26.

## Reusable as references
Paths are under `tools/honesty_stories_i2v/`.

| Asset | Use | Limit |
|---|---|---|
| `production/scene_01/gate_a_character_sheet/karoly_character_sheet_v2.png` | Primary identity and uniform | Approved |
| `production/scene_01/gate_b_starting_images/shot_04_closeup_v1.png` | Face reference; free crop for Shot 02 | Outdoor stone background |
| `production/scene_01/gate_b_starting_images/shot_05_range_v3.png` | Stance and hand reference | Outdoor; pistol resembles a Luger |
| `assets/karoly_walk_start.png` | Academy colour and doorway view | Exterior |
| `audit/scene_02/closeup_reuse_test.png` | Test crop of the close-up | Shows the outdoor facade |

## Not reusable
- `AssetFolder/environments/military_range_1938/bg_military_range_1938.png`: outdoor, cartoon style.
- Indoor crops (`env_training_room`, `secret_training_space`): about 250 px wide, flat illustration, a small wooden room.
- Range and championship crops: tiny, outdoor, some with printed titles.
- `~/Downloads/New Folder With Items/Takacs_*`: range and background files are small illustrated crops or a duplicate of the outdoor range. Other files there were not opened.

## Missing: proposed generation, in order
Output folder: `production/scene_02/starting_images/`. All are 16:9 at 2K with `google/nano-banana-3/edit`, about $0.07 each. None has a ready-to-use asset, except a possible free crop for #4 (`audit/scene_02/closeup_reuse_test.png`): the face is strong, but the sunlit facade behind him does not match an indoor hall. Generating #4 is recommended.

| # | Filename | Shot | References | Character requirement | Environment and light | Approval |
|---|---|---|---|---|---|---|
| 1 | `sc02_a1_range_interior.png` | Set for all | Academy image for period and finish | No people | 1930s Hungarian military hall, brass and wood, tall windows, booths, six silhouettes at distance, soft daylight | `_v2` approved; targets distant only, Károly on open floor |
| 2 | `sc02_s01_entering.png` | 01 | Sheet, #1 | Full body, black boots, no cap | Open floor, window light (no doorway) | `_v1` image approved; video `videos/sc02_s01_entering_v1.mp4` approved |
| 3 | `sc02_s03_pistol_detail.png` | 03 | Sheet, #1 | Right hand, natural fingers; sets the pistol design | Side window light, soft background | **Locked:** `videos/sc02_s03_pistol_pushin_v1.mp4` (from still `_v3`) |
| 4 | `sc02_s02_closeup.png` | 02 | Sheet, #1 | Same face and hair, calm | Interior, soft key light | **Locked:** `videos/sc02_s02_closeup_pushin_v1.mp4` (from still `_v2`) |
| 5 | `sc02_s04_rapid_fire.png` | 04 | Sheet, #1, #3 | Side profile facing screen-right, right arm clear | Targets off frame; shown in a local 04B cutaway | `sc02_s04a_aiming_v1.png` accepted as is |
| 6 | `sc02_s05_observers_v1.png` | 05 | #1 | Károly absent; no identifiable people; quiet respectful faces; caps allowed | Wooden rail, same window light | Image approved; clip in draft |
| 7 | `sc02_s06a_lowering_v1.png` | 06A | Sheet, #1, #3 | Pistol lowering towards down range, composed | Same hall | Image approved; pistol already lowered in still; clip in draft |
| 8 | `sc02_s06b_face_v1.png` | 06B | Sheet, #1, #4 | Composed, eyes lifted slightly to the distance; distinct from #4 | Soft light, darker surround | Image approved; local push-in in draft |

## Budget
Current shared budget is tracked in `production/scene_02/LEDGER.md`; estimates are not a live balance.

| Item | Estimate |
|---|---|
| 8 starting images | $0.57 |
| 26 s of 480p video at $0.066 per second (Shots 01 to 06A) | $1.72 |
| Shot 06B: local push-in on the still | $0.00 |
| **Expected, without revisions** | **$2.29** |

Recheck prices and account status before spending. No automatic retries.
