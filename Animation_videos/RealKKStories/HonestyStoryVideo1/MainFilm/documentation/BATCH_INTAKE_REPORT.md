# Initial Asset Batch Intake Report

## Batch

- Package: `Takacs_HonestyStory_Assets`
- Received: 2026-12-25
- Preserved source copy: `AssetFolder/ReceivedBatches/2026-12-25_initial/`

## Included assets

| Asset | Dimensions | Mode | Project status |
| --- | --- | --- | --- |
| `karoly_1948_portrait.png` | 1024×1536 | RGBA | Candidate for 1948–1952 visual identity; not a rigged full-body sprite |
| `bg_military_range_1938.png` | 1672×941 | RGB | Candidate environment for Scenes 1, 5, and 6; character-free and no alpha expected |

## Validation

- Both PNG files open successfully.
- SHA-256 values were recorded in `ASSET_MANIFEST.json`.
- The 1948 portrait has alpha-channel data but is a portrait, not a transparent walking or shooting sprite.
- The 1938 range image is RGB and can be used as a background candidate.
- No assets in this batch were copied into scene code or used in a production scene.
- This batch is not the complete 10-scene library.

## Current use decision

- Do not use the 1948 portrait for 1938 or post-accident scenes.
- Use the 1938 range only after final period and composition review.
- Continue generating 1938 character sprites before replacing Scene 1.
