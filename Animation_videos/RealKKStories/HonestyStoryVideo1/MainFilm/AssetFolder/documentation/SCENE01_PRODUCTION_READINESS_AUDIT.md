# Scene 01 — Production Readiness Audit

## Audit result

**BLOCKED — production implementation must not proceed.**

The approved 30-second Scene 01 blueprint is unchanged, and final implementation authorization is present. However, the required production asset set and historical verification gate are not complete.

## Gate assessment

| Gate | Status | Evidence |
| --- | --- | --- |
| 1. Required assets supplied | FAIL | The scene manifest identifies 18 missing or reference-only assets. |
| 2. Assets pass dimension, alpha, visual and period validation | FAIL | The only walking character candidate is RGB 1024×1536 with a baked checkerboard and no genuine alpha. No campus asset set or walking pose cycle is present. |
| 3. Historical institution/rank claims verified or excluded | CONDITIONAL PASS | The final narration must exclude the exact institution name, rank, official responsibilities and designation unless separately verified. The project has no verified 1938 campus location or exact rank source in the current research file. |
| 4. Final 30-second shot list matches approved blueprint | PASS | The approved five-shot structure and 0–6, 6–12, 12–20, 20–26, 26–30 timing remain consistent. |
| 5. Final implementation authorization | PASS | The current prompt authorizes implementation subject to Gates 1–4. |

## Asset validation

### Available candidate assets

- `characters/karoly/1938_military/karoly_1938_walking_reference.png`
  - 1024×1536 PNG
  - RGB
  - No alpha channel
  - Checkerboard is baked into pixels
  - Reference-only
  - Not suitable for independent compositing or walking animation

- `environments/military_range_1938/bg_military_range_1938.png`
  - 1672×941 PNG
  - RGB
  - No alpha required
  - Character-free shooting-range candidate
  - Not suitable for Shot 1 or Shot 2 military-campus composition

- Extracted 1938 character and support crops
  - Mostly 72–334 pixel-wide or low-resolution RGB reference crops
  - No genuine transparency
  - Not suitable for production sprites
  - Master-sheet/reference assets must not be cropped or claimed as production assets

### Missing required assets

#### Environments

- `bg_military_campus_aerial.png`
- `bg_military_campus_ground.png`
- `bg_barracks_entrance.png`
- `bg_parade_ground.png`
- Clean character-free shooting-range plate for Shot 5

#### Characters

- `karoly_1938_standing.png`
- At least four independent genuine transparent 1938 walking poses
- `karoly_1938_portrait.png`
- `karoly_1938_right_hand_shooting.png`
- `soldier_1938.png`
- `soldiers_campus_group.png`
- `officer_1938.png` or any officially verified supporting role

#### Props and atmosphere

- `hungarian_flag.png`
- `barracks_sign.png`
- `historical_pistol_1938.png`
- `shooting_target.png`
- `foreground_trees.png`
- `walking_dust_particles.png`
- `sunlight_haze.png`

## Historical and narration gate

The research file confirms that Takács was born in 1910, served in the Hungarian Army, was a sergeant in 1936, and later became a lieutenant colonel. It does not provide an authoritative 1938 rank, 1938 institution name, 1938 official location or exact duty designation.

Therefore:

- No exact 1938 institution name should be shown.
- No exact 1938 rank or officer designation should be announced.
- No claim about an academy preparing officers should be used.
- The scene should describe only broadly verified facts if narration is used.
- The exact scene location must remain generic unless officially verified.

## Implementation dependencies

- No shared engine rewrite is needed.
- Scene 01 currently remains 12 seconds and uses temporary low-resolution/reference assets.
- The existing temporary Scene 1 implementation and output must remain untouched until unblocking assets pass validation.
- A 30-second update requires a new 900-frame scene configuration and asset-based frame composition.

## Exact actions needed to unblock

1. Supply independent transparent 1938 Károly walking poses, standing pose, portrait and right-handed shooting pose.
2. Supply character-free 16:9 aerial, campus ground, courtyard, barracks entrance and parade-ground environments.
3. Supply transparent soldier, officer or historically named supporting-role assets and marching group.
4. Supply independent transparent pistol and target assets.
5. Supply or verify a clean character-free 1938 shooting-range background.
6. Verify or exclude the exact 1938 rank, institution, location and designation.
7. Re-run visual QA for every new asset: dimensions, mode, alpha extrema, subject bounds, period clothing and contamination.

## Stop decision

**STOP: do not implement or replace Scene 1.**

Scene 01 remains at `blueprint_approved_assets_pending`. No scene code, temporary output, asset files or shared animation behavior has been changed by this audit.
