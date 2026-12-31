# Károly Takács Master Decomposition Report

## Status

**Inspection complete. Extraction is not started and awaits approval.**

## Master source

- Exact source: `/Users/erkk/Downloads/Károly Takács_ Resilience in Frames.png`
- Workspace copy: `AssetFolder/characters/karoly/reference/karoly_resilience_in_frames_reference.png`
- Dimensions: 1672 × 941 pixels
- Format: PNG
- Mode: RGB
- File size: 2,802,789 bytes
- SHA-256: `b50934151f04340bd8ff995d2674a15665439ea932628f5be6f4cb928cf3f9ca`
- Verification: source and workspace copy are byte-identical
- Original status: untouched

## Overall visual regions

Pixel boundaries below are approximate panel boundaries based on visual inspection. Crops should be refined by edge review before writing files.

| Region | Approximate boundary | Contents |
| --- | --- | --- |
| Left poster | x=0–352, y=0–941 | Large Károly portrait and “Károly Takács / The Olympic Champion Who Never Gave Up” poster |
| Main character strip | x=352–1195, y=0–350 | Young Károly, hospital Károly, left-hand training, 1948 Olympics, 1952 champion |
| Supporting-character strip | x=1195–1672, y=0–350 | Fellow soldier, army officer, Díaz Sáenz Valiente, spectator/teammate |
| Environment strip | x=352–1265, y=350–630 | Shooting range, grenade field, hospital ward, training room, championship, war, Olympics |
| Props strip | x=1265–1672, y=350–630 | Pistol, grenade, target, trophy, medal, newspaper |
| Scene-flow strip | x=352–1265, y=630–941 | Ten numbered scene reference compositions |
| Archival strip | x=1265–1672, y=630–941 | Archival B&W Károly and Olympic reference panels |

## Extractable main-character candidates

| Asset candidate | Source region | Category | Extraction status |
| --- | --- | --- | --- |
| Károly 1938 young military portrait | Left poster, lower portion and main character strip | Reference crop | Requires clean regeneration for transparent foreground |
| Károly 1938 hospital patient | Main character strip, second panel | Reference crop | Requires clean regeneration and independent expression/pose |
| Károly left-hand training | Main character strip, third panel | Reference crop | Requires clean regeneration; pistol handedness is critical |
| Károly 1948 Olympic competitor | Main character strip, fourth panel | Reference crop | Reference only; verify Olympic uniform separately |
| Károly 1952 champion | Main character strip, fifth panel | Reference crop | Reference only; medal and identity require separate asset generation |

## Supporting-character candidates

- Fellow Hungarian soldier
- Senior army officer
- Carlos Enrique Díaz Sáenz Valiente
- Spectator or teammate

These appear in the supporting-character strip and should initially be extracted as reference crops. Their full identity and likeness require regeneration with a simple visual design unless separately licensed for recognizable public-figure use.

## Environment candidates

- Hungarian military shooting range, 1938
- Grenade training field, 1938
- Historical hospital ward
- Quiet wooden training room
- Hungarian national championship venue
- WWII historical atmosphere
- London Olympics 1948
- Helsinki Olympics 1952

The lower-resolution composite panels contain headings and adjacent elements. They are suitable for reference crops only until clean character-free backgrounds are regenerated.

## Prop candidates

- Period pistol
- Grenade
- Shooting target
- Championship trophy
- Olympic gold medal
- Medal ribbon
- Historical newspaper
- Olympic flags and decorative elements

These are visually separable only after close inspection. Each crop containing text or surrounding objects must remain a reference asset and must not be falsely labelled transparent.

## Ten scene-reference candidates

The bottom-middle strip contains scene 1–10 references, each associated with the following narrative beats:

1. 1938 right-handed champion
2. Training grenade tragedy
3. Hospital and recovery
4. Left-handed decision/training
5. Left-handed practice and improvement
6. National championship
7. War and canceled Olympics
8. London 1948 arrival
9. 1948 gold and score 580
10. 1952 legacy and coaching

These will be separate scene-reference PNGs with no claim that they are final backgrounds or authentic archival evidence.

## Assets requiring regeneration

Priority clean production assets include:

- Full-body 1938 Károly with right-hand pose
- Full-body post-accident hospital Károly
- Full-body left-hand shooting Károly
- 1939 championship Károly
- 1948 Olympic Károly
- 1952 champion Károly
- Independent facial expressions
- Transparent pistol and grenade
- Transparent target and medal
- Character-free environments for all reusable locations
- Individual supporting-character sprites

## Decomposition constraints

- Do not delete or overwrite the master source.
- Do not crop text or borders into foreground assets unless text is intentional.
- Do not fabricate missing views or expressions.
- Do not remove backgrounds that cannot be isolated without visible artifacts.
- Do not claim extracted crops are production-ready transparent sprites.
- Do not present generated recreations as authentic archival photographs.

## Proposed output structure

```text
AssetFolder/
├── MasterReferences/
│   └── Takács_ Resilience in Frames.png
├── characters/
│   ├── karoly/
│   │   ├── extracted_references/
│   │   ├── production_sprites/
│   │   ├── expressions/
│   │   └── poses/
│   └── supporting/
│       ├── extracted_references/
│       └── production_sprites/
├── environments/
│   ├── extracted_references/
│   └── production_backgrounds/
├── props/
│   ├── extracted/
│   └── production_ready/
├── scenes/
│   ├── scene_01/
│   └── …
└── documentation/
    ├── ASSET_INVENTORY.md
    ├── REGENERATION_REQUIRED.md
    └── ASSET_MANIFEST.json
```

## Approval requested

Approve extraction only after confirming:

1. Approximate panel boundaries are acceptable.
2. The master image may be copied into `AssetFolder/MasterReferences/` without modification.
3. Extracted crops may be created as reference assets, not transparent production sprites.
4. Existing scene code remains unchanged.
