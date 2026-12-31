# Video Project: [Working Title]

## Video profile

- **Video title:**
- **Topic:**
- **Video type:**
- **Target audience:**
- **Objective:**
- **Current status:** IDEA

## Production progress

| Stage | Status | Notes |
| --- | --- | --- |
| Idea | TODO | |
| Research | TODO | |
| Blueprint | TODO | |
| Script | TODO | |
| Storyboard | TODO | |
| Visual assets | TODO | |
| Voice/audio | TODO | |
| Editing | TODO | |
| Thumbnail | TODO | |
| Publishing | TODO | |
| Repurposing | TODO | |
| Analytics | TODO | |
| Learnings | TODO | |

## Project documents

- [Checklist](CHECKLIST.md)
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
|  |  |  |

## External asset references

| Asset | Location or URL | License/usage notes |
| --- | --- | --- |
|  |  |  |

## Animation workspace structure

```text
VideoName/
├── CodeFolder/
│   ├── video_config.py
│   └── scenes/
	│       └── scene_01_code/
│           └── scene.py
├── AssetFolder/
│   ├── icons/
│   ├── diagrams/
│   ├── backgrounds/
│   └── audio/
└── OutputFolder/
	└── scene_01_output/
```

Import the reusable engine from `Animation_videos/_common`; do not copy it into a video.

## Asset discovery and preflight

Declare the intended `visual_style` and storyboard-required semantic assets in `CodeFolder/asset_requirements.json`. Keep only genuinely unique video assets in `AssetFolder/` and scene-only assets under the scene's `assets/` directory; register local semantic assets in the nearest `asset_manifest.json` using paths relative to that manifest's directory.

Before implementing a scene, run the catalogue validator and asset preflight from `Animation_videos/`:

```bash
python3 -m _common.tools.scan_assets validate-catalog
python3 -m _common.tools.scan_assets preflight \
	--requirements _template/CodeFolder/asset_requirements.json \
	--scene-root _template/CodeFolder/scenes/scene_01/assets \
	--video-root _template/AssetFolder
```

The preflight matches semantic concept, composition role, and exact visual style. It does not substitute icons for tiles, or fall back to another style. Review any `review_required` source/license status before publication. Use `IconNode(..., required=True)` when a scene directly draws a required semantic SVG icon. Add required storyboard assets before scene implementation; mark an asset optional only when the storyboard explicitly permits omission.

