# Scene 01 — Detailed 30-Second Implementation Plan

## Status

**Production blueprint approved. Implementation remains gated.** The existing temporary 12-second Scene 1 remains unchanged until the required assets and historical details are validated and final implementation approval is given.

## Target output

- Resolution: 1280×720
- Frame rate: 30 FPS
- Duration: 30 seconds
- Format: H.264 MP4 through the existing shared FFmpeg renderer
- Architecture: separate PIL frames, independent asset layers, configurable timing, and shared `Renderer`

## Existing valid assets

- `AssetFolder/characters/karoly/1938_military/karoly_1938_walking_reference.png` — visual identity reference only; RGB, baked checkerboard, not transparent
- `AssetFolder/environments/military_range_1938/bg_military_range_1938.png` — candidate only for Shot 5 or future shooting-range scenes; not a campus background
- Extracted 1938 character and environment references — reference/diagnostic use only, not transparent production assets

## Shot composition

### Shot 1 — Aerial campus introduction: 0–6 seconds

**Purpose:** Establish 1938 Hungary and the scale of the military institution.

**Composition:**

- Wide aerial campus view fills the frame.
- The canvas begins with a 1.08× crop and resolves to 1.18× by 6 seconds.
- Pan left-to-right across approximately 35–45 pixels over the first 4 seconds.
- Descent is represented by increasing scale and a subtle vertical pan toward the central campus.
- Sky occupies approximately the top 25%.
- Campus buildings occupy the middle 45%.
- Foreground trees or land occupy the bottom 30% only if an independent layer exists.

**Missing preferred asset:** `bg_military_campus_aerial.png`, character-free 16:9.

**Fallback policy:** No approved fallback. Do not use the military-range background for this aerial shot.

### Shot 2 — Military campus activity: 6–12 seconds

**Purpose:** Establish living military life around Károly without introducing him as a shooter yet.

**Composition:**

- Ground or elevated courtyard view.
- 1938 military formations occupy the midground left and right.
- Officers stand near the central walkway or parade line.
- Foreground remains clear for the later camera track.
- Károly remains absent or appears only as a distant non-recognizable silhouette if an approved campus sprite set is unavailable.

**Movement:**

- Camera moves forward from 1.10× to 1.16×.
- Marching figures move 18–24 pixels across 6 seconds.
- Officer and formation layers remain independent if provided.
- Add subtle dust and sunlight overlays only if separate approved transparent assets exist.

**Missing preferred assets:**

- `bg_military_campus_ground.png`
- `bg_campus_courtyard.png`
- `bg_barracks_entrance.png`
- `bg_parade_ground.png`
- `soldier_1938.png`
- `officer_1938.png`
- `soldiers_marching_group.png`

### Shot 3 — Károly introduction: 12–20 seconds

**Purpose:** Introduce Károly as a confident, distinguished soldier before revealing his shooting reputation.

**Composition:**

- Károly enters from the left or proceeds toward the center along a calculated walkway perspective.
- Initial distance: approximately 220–260 pixels tall from head to foot.
- Final medium scale: approximately 360–420 pixels tall.
- Ground contact line must be fixed by an explicit `character_ground_y` value.
- Károly remains to the right of the marching formation and clear of insignia or text.
- Other soldiers acknowledge him with 2–3 frame motion offsets, not synchronized body motion.

**Character movement:**

- Preferred walking cycle: four distinct transparent poses.
- Alternate poses at 150–180 ms intervals.
- Foot bob: 3–5 pixels maximum.
- Forward movement: 8–12 pixels per second during the close tracking section, preserving natural speed.
- No horizontal flip.
- No fabricated arm deformation or joint interpolation.

**Missing preferred assets:**

- Transparent 1938 standing sprite
- 1938 walking-cycle poses
- Transparent soldier and officer sprites
- 1938 walking route/campus ground plate

**Reference-only fallback:** The received walking image may be displayed only in an approved visual-reference/close-up test, never as a transparent character composited over a campus background.

### Shot 4 — Character close-up: 20–26 seconds

**Purpose:** Humanize Károly and establish determination rather than only rank.

**Composition:**

- An approved 1938 portrait or close-up is framed at 1280×720 center-right.
- The face occupies approximately 38–42% of frame height.
- Campus or barracks backdrop remains softly visible behind the subject.
- Use a subtle vignette and 1–2% warm highlight.

**Camera movement:**

- Begin at 1.00×.
- Increase to 1.08× over 6 seconds.
- Pan no more than 12 pixels horizontally.
- Hold a 0.25-second endpoint before cutting.

**Missing preferred asset:** `karoly_1938_portrait.png`, transparent upper-body or close-up asset.

**Explicit prohibition:** Do not adapt or crop the 1948 portrait to depict 1938. Any new 1938 adaptation requires separate approval.

### Shot 5 — Shooting achievement transition: 26–30 seconds

**Purpose:** Preview the champion story and transition naturally to the next sequence.

**Composition:**

- Crossfade or match-cut to the shooting range.
- Károly appears right-handed with a period pistol.
- The target and stand remain independent layers.
- The pistol occupies less than 8% of frame width.
- Károly is framed medium-to-right; the target sits left-to-center in the same depth plane.

**Camera movement:**

- Hold 1.00× for the first 1.5 seconds after the cut.
- Push to 1.04× over the final 2.5 seconds.
- Use a 8–12 frame crossfade or 16-frame match cut.

**Existing asset use:**

- `bg_military_range_1938.png` is permitted only as a candidate shooting-range background after period review.
- Master-sheet pistol and target crops are reference-only and must not fill transparent prop requirements.

**Missing preferred assets:**

- Genuine right-handed 1938 shooting pose
- `historical_pistol_1938.png`
- `shooting_target.png`
- Candidate shooting-range plate cleaned of text or unrelated elements

## Camera architecture

### Shared utilities

Use the existing PIL frame builder and `Renderer` pipeline. Keep scene timing in `config.py` and expose helper functions inside the Scene 01 module.

### Recommended transforms

- `camera_scale(base, elapsed, start, end, start_scale, end_scale)`
- `camera_pan(elapsed, start, end, start_x, end_y, end_x, end_y)`
- `character_position(elapsed, start, end, start_x, end_x, ground_y)`
- `walking_pose(elapsed, poses, interval)`
- `crossfade(frame_a, frame_b, local_elapsed, duration)`

No shared engine changes are recommended for this scene. Any reusable utility should be proven useful after implementation.

## Animation timing

| Interval | Duration | Major action |
| --- | --- | --- |
| 0.0–1.0 s | 1 s | Opening fade and aerial reveal |
| 1.0–6.0 s | 5 s | Drone movement and descent |
| 6.0–12.0 s | 6 s | Courtyard tracking and campus activity |
| 12.0–20.0 s | 8 s | Károly introduction and walking track |
| 20.0–26.0 s | 6 s | Close-up and push-in |
| 26.0–30.0 s | 4 s | Shooting-range match cut and hold |

## Voiceover synchronization

### Proposed VO beats

- 0.0–6.0 s: Draft only — verify the institutional name and location before narration: “In 1938, Károly Takács was serving in the Hungarian Army.”
- 6.0–12.0 s: Draft only — “He was also becoming one of the country’s most promising pistol shooters.”
- 12.0–20.0 s: “His name was Károly Takács.”
- 20.0–26.0 s: Draft only — verify his exact 1938 rank and role: “Before the world knew him as an Olympic champion, he was already building a reputation through discipline and training.”
- 26.0–30.0 s: Draft only — verify the performance claim: “His reputation at the firing line began long before his Olympic victories.”

### Synchronization rules

- Károly's name should appear at 13.5–14.5 s.
- Cut to the close-up by 20.0 s.
- The shooting-range transition starts at 26.0 s.
- Text should remain for at least 1.5 seconds and avoid Károly's face or boots.
- VO is not to be invented or locked until the final script is approved.

## Missing asset requirements

| Category | Minimum requirement |
| --- | --- |
| Environment | Character-free aerial campus 16:9 |
| Environment | Character-free ground/courtyard campus 16:9 |
| Environment | Character-free barracks entrance 16:9 |
| Environment | Character-free parade ground 16:9 |
| Character | Genuine transparent 1938 standing sprite |
| Character | Four or more independently generated genuine transparent 1938 walking poses |
| Character | Genuine transparent 1938 portrait or close-up |
| Character | Genuine transparent 1938 right-handed shooting pose |
| Supporting | Transparent soldier, officer, and marching group |
| Prop | Transparent Hungarian flag and barracks sign |
| Prop | Transparent 1938 pistol and shooting target |
| Atmosphere | Separate sunlight, dust, and film grain if available |

## Asset gap handling

- Never use the 1948 portrait for 1938 without an approved visual adaptation.
- Never use the shooting-range background as a campus aerial or courtyard.
- Never remove a baked checkerboard by manual-keying and call it genuine transparency.
- Never fabricate a new filename or substitute low-resolution master-sheet crop for a required sprite.
- Do not upsample reference assets to production resolution.
- Extracted master-sheet assets remain diagnostic or reference-only.

## Quality assurance checkpoints

- 1280×720 dimensions
- Exactly 900 frames at 30 FPS
- Camera movement remains smooth without frame interpolation artifacts
- Walking poses alternate without pose snapping
- Foot-ground alignment remains stable
- Character scale remains correct across the track
- No transparent-edge halo or leaked checkerboard
- No incorrect insignia or later-period uniform details
- Shooting-range transition appears only after 26 seconds
- Voiceover cue timing remains stable

## Historical verification checklist

Before script lock or on-screen labels:

- [ ] Confirm the exact 1938 Hungarian Army rank or role with a primary or official institutional source.
- [ ] Confirm whether the 1938 setting should be described as a military campus, barracks, shooting range, or another named installation.
- [ ] Confirm the exact location if a named campus or barracks is shown.
- [ ] Confirm the 1938 uniform, rank insignia, service branch, and pistol terminology.
- [ ] Confirm whether “officer” can apply to any figure in the scene or only to named supporting characters.

The verified facts currently documented in project research are that Takács was a sergeant in 1936 and later became a lieutenant colonel. These facts must not be assumed to describe his exact 1938 rank or uniform.

## Temporary scene replacement gate

Do not replace or edit the existing temporary Scene 1 until:

1. The asset gaps are filled.
2. Assets pass dimension, alpha, subject-boundary, and period review.
3. The 30-second shot list is approved.
4. Final implementation approval is given.
