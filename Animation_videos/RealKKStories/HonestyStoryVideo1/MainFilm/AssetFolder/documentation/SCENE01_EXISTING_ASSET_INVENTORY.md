# Scene 01 — Existing Asset Discovery Inventory

## Discovery scope

- Recursive scan of `AssetFolder/`
- 135 image files found across PNG/JPG/JPEG/WebP
- The scan includes master crops, reference sheets, generated candidates, received-batch copies, and documentation previews
- This inventory classifies usage suitability; it does not promote reference assets to production status

## Károly character assets

| Asset | Dimensions | Format/Mode | Alpha | Suitability |
| --- | --- | --- | --- | --- |
| `characters/karoly/1938_military/karoly_1938_walking_reference.png` | 1024×1536 | PNG/RGB | None | Identity reference only; baked checkerboard, not transparent |
| `characters/karoly/olympics_1948/karoly_1948_portrait.png` | 1024×1536 | PNG/RGBA | Alpha channel present | 1948 portrait candidate; wrong age and period for Scene 1, not a standing/walking sprite |
| `characters/karoly/extracted_references/karoly_1938_young_subject.png` | 150×244 | PNG/RGB | None | Low-resolution master-sheet reference, unsuitable for independent animation |
| `characters/karoly/extracted_references/karoly_1938_young_panel.png` | 158×310 | PNG/RGB | None | Reference panel, unsuitable for independent animation |
| `characters/karoly/extracted_references/karoly_1938_poster_character_reference.png` | 334×682 | PNG/RGB | None | Poster/portrait reference, not a transparent sprite |

No genuine transparent 1938 walking, standing, close-up, or right-handed shooting character sprites are present.

## Supporting character assets

| Asset | Dimensions | Format/Mode | Alpha | Suitability |
| --- | --- | --- | --- | --- |
| `characters/supporting/extracted_references/support_fellow_hungarian_soldier_subject.png` | 78×220 | PNG/RGB | None | Low-resolution reference crop, unsuitable |
| `characters/supporting/extracted_references/support_army_officer_subject.png` | 72×220 | PNG/RGB | None | Low-resolution reference crop, unsuitable |

No independent production soldier or officer sprite exists.

## Campus and environment assets

| Asset | Dimensions | Format/Mode | Alpha | Suitability |
| --- | --- | --- | --- | --- |
| `environments/military_range_1938/bg_military_range_1938.png` | 1672×941 | PNG/RGB | None | Shooting-range candidate, but it is not an aerial/campus environment |
| `environments/extracted_references/env_hungarian_shooting_range_1938_reference.png` | 160×160 | PNG/RGB | None | Low-resolution reference crop, unsuitable |
| `environments/extracted_references/env_grenade_training_field_1938_reference.png` | 165×160 | PNG/RGB | None | Wrong scene, reference crop only |

No aerial campus, ground campus, courtyard, barracks entrance, walkway, or parade-ground production background exists.

## Props and atmosphere

| Asset | Dimensions | Format/Mode | Alpha | Suitability |
| --- | --- | --- | --- | --- |
| `props/extracted/prop_pistol_subject.png` | 125×116 | PNG/RGB | None | Reference crop, unsuitable for a transparent prop |
| `props/extracted/prop_historical_pistol_1938_reference.png` | 130×160 | PNG/RGB | None | Master-sheet reference crop, unsuitable |
| `props/extracted/prop_shooting_target_reference.png` | 85×160 | PNG/RGB | None | Master-sheet reference crop, unsuitable |
| `props/extracted/prop_target_subject.png` | 110×122 | PNG/RGB | None | Reference crop, unsuitable |

No Hungarian flag, barracks sign, foreground-tree layer, dust overlay, sunlight overlay, or vignette asset is present in the production asset folders.

## Documentation and previews

- 45 documentation/contact-sheet/annotated-preview images exist.
- These files are diagnostic and must not be composited into the scene.

## Transparency conclusion

- RGBA alone is not evidence of a clean sprite.
- The 1948 Károly portrait is RGBA but is not verified as a 1938 transparent full-body/close-up asset.
- The walking reference is RGB and not transparent.
- Supporting and environment assets from master-sheet extraction are RGB/Opaque and reference-only.
