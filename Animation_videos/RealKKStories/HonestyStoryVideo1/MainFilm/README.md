# Honesty Story Video 1

## Video profile

- **Video title:** TBD — Károly Takács: From One Hand to Two Olympic Golds
- **Topic:** Károly Takács, honesty, resilience, and a fair triumph through left-handed retraining
- **Video type:** Hybrid animated documentary with authentic archival footage
- **Target audience:** Viewers interested in true-life stories, Olympic history, resilience, and integrity
- **Objective:** Show how a devastating injury led to an adaptive reinvention and two Olympic gold medals
- **Current status:** SCENE 1 IMPLEMENTED — awaiting production ZIP assets

## Direction documents

- [Character pack](CHARACTER_PACK.md)
- [Implementation plan](IMPLEMENTATION_PLAN.md)

## Production progress

Latest assembled main-film version for review: [Final Compilation v2](OutputFolder/HonestyStories_Karoly_Takacs_Final_Compilation_v2.mp4). All existing compilations, scores and reports are in [OutputFolder](OutputFolder/).

| Stage | Status | Notes |
| --- | --- | --- |
| Idea | IN PROGRESS | Károly Takács story selected; fact verification and licensing remain |
| Research | TODO | Separate verified events, archival sources, and assumptions |
| Blueprint | TODO | Define the 10-scene hybrid documentary structure |
| Script | TODO | |
| Storyboard | TODO | |
| Character pack | NEXT | Build the recurring animated character before scene implementation |
| Archival assets | TODO | Source only verified photographs and licensed footage |
| Voice/audio | TODO | |
| Editing | TODO | |
| Thumbnail | TODO | |
| Publishing | TODO | |
| Repurposing | TODO | |
| Analytics | TODO | |
| Learnings | TODO | |

## Project documents

- [Checklist](CHECKLIST.md)
- [Character pack](CHARACTER_PACK.md)
- [Asset queue](ASSET_QUEUE.md)
- [Asset decomposition request](ASSET_DECOMPOSITION_REQUEST.md)
- [Implementation plan](IMPLEMENTATION_PLAN.md)
- [Scene 1 implementation plan](SCENE_01_IMPLEMENTATION_PLAN.md)
- [Scene 1 asset manifest](AssetFolder/scenes/scene_01/scene_01_asset_manifest.json)
- [Research](RESEARCH.md)
- [Blueprint](BLUEPRINT.md)
- [Script](SCRIPT.md)
- [Storyboard](STORYBOARD.md)
- [Visuals](VISUALS.md)
- [Publishing](PUBLISHING.md)
- [Analytics](ANALYTICS.md)

## Important decisions

| Decision | Rationale | Date |
| --- | --- | --- |
| Use a recurring custom illustrated Károly character | Creates continuity and lets animation carry the emotional story | 2026-12-25 |
| Use only verified archival photographs and licensed footage | Preserves credibility and avoids fabricated historical evidence | 2026-12-25 |
| Build the character pack before scene code | Establishes visual identity and reusability across the 10 scenes | 2026-12-25 |
| Keep archival media in the provenance manifest | Separates sources, permissions, and on-screen usage | 2026-12-25 |

## External asset references

| Asset | Location or URL | License/usage notes |
| --- | --- | --- |
|  |  |  |

## Animation workspace structure

```text
MainFilm/
├── CHARACTER_PACK.md
├── IMPLEMENTATION_PLAN.md
├── CodeFolder/
│   ├── video_config.py
│   ├── asset_requirements.json
│   └── scenes/
│       └── scene_01_code/
│           ├── scene.py
│           └── assets/
├── AssetFolder/
│   ├── characters/
│   │   └── karoly/
│   ├── archival/
│   ├── icons/
│   ├── diagrams/
│   ├── backgrounds/
│   └── audio/
└── OutputFolder/
    └── scene_01_output/
```

Import the reusable engine from `Animation_videos/_common`; do not copy it into a video.

## Next setup choices

1. Approve the character-first implementation plan.
2. Approve the visual direction, period details, and 1938/1948/1952 age states.
3. Verify and license archival sources.
4. Generate or supply the first character reference sheet.
5. Build only one approved character test scene before the full 10-scene production.

## Production status update

- Scene 1 implemented at 1280×720, 30 FPS, 12 seconds.
- Scene 1 uses temporary reference crops:
  - `AssetFolder/characters/karoly/extracted_references/karoly_1938_young_subject.png`
  - `AssetFolder/scenes/scene_01/scene_01_1938_champion_reference.png`
- Reference assets are illustrative only and will be replaced by approved transparent production assets.
- Preview: `OutputFolder/scene_01_output/scene_01_preview.png`
- Video: `OutputFolder/scene_01_output/HonestyStoryVideo1_scene_01.mp4`
- Priority 1 remains: separated transparent Károly pose PNGs.
- Priority 2–6 asset folders are prepared and awaiting approved assets.

## Initial generated batch received

- Batch: `Takacs_HonestyStory_Assets`
- Received assets: 1948 Károly portrait and 1938 military shooting range.
- The 1948 portrait is not an age-appropriate Scene 1 character sprite.
- Scene 1 should not be rebuilt with that portrait; first deliver a 1938 full-body walking/standing/aiming character pack.
- The 1938 range is a usable background candidate once Scene 1 character sprites and period checks are complete.
- Detailed next request: `AssetFolder/documentation/NEXT_SCENE_ASSET_REQUEST.md`
- Intake report: `AssetFolder/documentation/BATCH_INTAKE_REPORT.md`

