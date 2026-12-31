# Károly Takács — Production Asset Queue

## Status

- [x] Initial concept reference received
- [ ] Reference sheet reviewed and character direction approved
- [ ] Károly Priority 1 pose pack delivered
- [ ] Supporting characters delivered
- [ ] Reusable environments delivered
- [ ] Prop pack delivered
- [ ] Scene-specific compositions delivered
- [ ] Asset provenance and licensing review completed

## Naming convention

```text
karoly_<period>_<pose_or_expression>_<variant>.png
support_<role>_<pose_or_expression>_<variant>.png
env_<location>_<period>_<variant>.png
prop_<object>_<period>_<variant>.png
scene_<nn>_<composition>_<variant>.png
```

Examples:

```text
karoly_1938_front_neutral_v01.png
karoly_postaccident_hospital_sitting_v01.png
karoly_lefttraining_shooting_left_v01.png
karoly_1948_threequarter_determined_v01.png
karoly_1952_standing_celebrating_v01.png
support_valiente_1948_competitor_v01.png
env_london_olympic_shooting_1948_v01.png
prop_pistol_hungarian_1938_v01.png
scene_09_scoreboard_580_v01.png
```

## Priority 1 — Károly character poses

Create independent transparent PNG assets for:

### 1938 young military champion

- front-standing-neutral
- threequarter-standing-determined
- side-profile-neutral
- walking-forward
- sitting-reflective
- determined
- focused
- disappointed
- smiling
- right-handed shooting posture

### Post-accident hospital patient

- front-standing-neutral
- threequarter-standing-disappointed
- side-profile-concerned
- sitting-in-hospital
- right hand bandaged or in sling
- looking-through-window

### Early left-hand training

- front-standing-determined
- threequarter-standing-focused
- walking-forward
- sitting-at-workbench
- left-handed pistol grip
- left-handed aiming

### 1939 championship competitor

- front-standing-focused
- threequarter-standing-determined
- side-profile-neutral
- walking-to-firing-line
- standing-celebrating
- left-handed shooting posture

### 1948 Olympic competitor

- front-standing-neutral
- threequarter-standing-determined
- side-profile-focused
- walking-at-range
- left-handed aiming
- medal-ceremony standing

### 1952 Olympic champion

- front-standing-proud
- threequarter-standing-smiling
- side-profile-neutral
- walking-to-podium
- receiving-medal
- second-gold-celebrating

## Priority 2 — Supporting characters

- Fellow Hungarian soldier
- Senior army officer
- Military training instructor
- Hospital medical professional
- Shooting competitor
- Carlos Enrique Díaz Sáenz Valiente
- Olympic spectator
- Medal ceremony official

## Priority 3 — Reusable environments

- Hungarian military shooting range, 1938
- Military grenade training field, 1938
- Historical hospital ward
- Quiet wooden training room
- Outdoor shooting practice environment
- Hungarian national championship venue, 1939
- WWII European streets and historical atmosphere
- London Olympic shooting venue, 1948
- London medal ceremony, 1948
- Helsinki Olympic venue, 1952
- Helsinki podium, 1952
- Final coaching environment

## Priority 4 — Props

- Period pistol
- Shooting target
- Target stand
- Military uniform accessories
- Bandages and sling
- Hospital equipment
- Wooden training furniture
- Championship trophy
- Olympic gold medals
- Medal ribbons
- Historical calendar
- Newspaper clipping templates
- Olympic scoreboard
- Hungarian and Olympic flags
- Competition equipment

## Priority 5 — Scene-specific assets

| Scene | Required composition |
| --- | --- |
| 01 | Young right-handed Károly, fellow soldiers, 1938 range |
| 02 | Training atmosphere, symbolic grenade accident, smoke aftermath |
| 03 | Károly seated in hospital, injured right hand, window |
| 04 | Károly holding pistol with left hand in quiet training room |
| 05 | Left-hand training, targets showing improvement, progression elements |
| 06 | 1939 firing line, trophy, competitors watching |
| 07 | WWII atmosphere, calendar pages, canceled Olympic newspapers |
| 08 | London 1948 range, Károly and Díaz Sáenz Valiente |
| 09 | Károly aiming left-handed, 580 scoreboard, medal ceremony elements |
| 10 | Second gold on Helsinki podium and later coaching scene |

## Asset intake rules

- Every character asset must have a transparent background.
- Every environment must be 1280×720 or higher and contain no main character.
- Every prop must be isolated, transparent where appropriate, and have no embedded text unless requested.
- Never present a generated recreation as authentic archival photography.
- Mark every received asset as `concept`, `review`, or `approved` before scene use.
- Register approved assets in `AssetFolder/asset_manifest.json` before implementation.
