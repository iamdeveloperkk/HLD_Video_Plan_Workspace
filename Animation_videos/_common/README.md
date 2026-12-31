# Common Animation Package

Shared animation infrastructure for all videos. Video and scene code imports `_common.engine`; it is not copied into individual videos.

## SVG Icons

`IconNode` renders SVG assets at runtime with CairoSVG, preserving transparency and aspect ratio. Install Python dependencies with:

```bash
python3 -m pip install -r ../requirements.txt
```

On macOS with Homebrew, install the native Cairo runtime as well:

```bash
brew install cairo
```

The logical icon lookup order is:

```text
scene-specific assets -> video AssetFolder -> _common/assets
```

Run the standalone test from `Animation_videos/`:

```bash
python3 -m _common.tools.test_icon_system
```

## Global catalogue and preflight

`asset_catalog.json` indexes verified shared and reusable video assets by semantic concept, exact visual style, and composition role. The catalogue keeps AWS service icons distinct from cinematic tiles, active rings, arrows, particles, popup shells, backgrounds, and fonts. Assets whose upstream license or provenance is not recorded are marked `review_required`; the catalogue does not claim those assets are cleared for publication.

Scan approved asset roots without moving or modifying files:

```bash
python3 -m _common.tools.scan_assets scan
python3 -m _common.tools.scan_assets validate-catalog
python3 -m _common.tools.scan_assets preflight \
	--requirements path/to/CodeFolder/asset_requirements.json \
	--scene-root path/to/CodeFolder/scenes/scene_01_code/assets \
	--video-root path/to/AssetFolder
```

See `tools/examples/system_design_preflight.json` for a sample that deliberately reports a missing provider-neutral relational-database icon while resolving an AWS RDS icon and, separately, its neon component tile.

Resolution requires an exact concept, visual style, and composition role. Scene-local manifests take precedence over video-level manifests, then catalogue assets are considered with scene, video, shared, and reusable catalog scope ordering. Missing required assets fail preflight; optional omissions are reported explicitly. A `review_required` provenance/license status is surfaced in preflight and must be reviewed before publication. No network access or style substitution is used. Use `IconNode(..., required=True)` for required SVG icons; its default remains optional to preserve existing scenes.
