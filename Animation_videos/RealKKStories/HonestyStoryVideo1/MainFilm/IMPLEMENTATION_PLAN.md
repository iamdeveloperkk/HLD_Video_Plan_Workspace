# Károly Takács Hybrid Documentary — Implementation Plan

## Status

**Proposed; no scene code or shared engine code is modified by this plan.**

## Project architecture decisions

- Reuse `Animation_videos/_common/engine/` for canvas, timeline, typography, and rendering.
- Keep Károly character assets in `MainFilm/AssetFolder/characters/karoly/`.
- Keep common documentary overlays in `MainFilm/AssetFolder/diagrams/` or `AssetFolder/backgrounds/`.
- Keep scene-only collage or pose assets in `CodeFolder/scenes/scene_nn_code/assets/`.
- Keep real archival assets outside generated animation assets and identify provenance in the manifest.
- Use `tools.render_scene` after scene folders follow `_code` naming.
- Do not copy shared engine code into this video.

## First milestone: character system

### Phase 1 — Character reference sheet

Deliver:

- Five age/state panels
- Front, profile, and three-quarter reference views
- Neutral, happy, determined, disappointed, concerned, and celebrating expressions
- Period-accurate military and Olympic clothing references
- A single palette and line-style sheet

### Phase 2 — Production pose pack

Deliver transparent PNG pose files for:

- Standing and walking
- Sitting and recovering
- Right-handed aiming
- Left-handed aiming
- Celebrating and medal poses
- Hospital and bandaged-hand poses

### Phase 3 — Character loader

Add a small character helper module after approval. It should:

- Resolve a pose through the existing asset resolver
- Apply position and scale consistently
- Composite the character over a frame
- Support reveal, fade, and pose crossfade
- Validate missing or incorrectly sized assets

A skeletal rig is out of scope for the first implementation.

## Scene composition model

Each scene is a hybrid sequence:

1. Animated character establishes emotion or action.
2. Archival media verifies the historical context.
3. Documentary overlays supply date, place, headline, or result.
4. The character transitions back to narration or a next historic moment.

Recommended compositions:

- Full-screen character animation
- Character inset over archival black-and-white photograph
- Split-screen character and archive
- Archival reveal followed by animated reenactment
- Newspaper or record-card transition

## Ten-scene mapping

| Scene | Character focus | Archive or documentary support |
| --- | --- | --- |
| 1 | 1938 champion, right-handed | 1930s Hungarian military shooting photographs |
| 2 | Symbolic grenade accident and injury | 1938–1939 military context only where verified |
| 3 | Hospital and bandaged right hand | Period hospital imagery or restrained reconstruction |
| 4 | Decision to retrain | None required; emotional animated sequence |
| 5 | Left-handed training | Shooting-range photographs or period-accurate reconstruction |
| 6 | National championship victory | Competition photographs and verified records |
| 7 | War and cancelled 1940/1944 Olympics | Newspapers, wartime records, and verified dates |
| 8 | London 1948 arrival | 1948 Olympic footage or photographs |
| 9 | 1948 gold medal victory | Actual Olympic photographs or licensed footage |
| 10 | 1952 gold medal and legacy | 1952 Olympic archive and verified records |

## Archival media policy

- Never fabricate a historical photograph or footage clip.
- Never use a generated illustration as if it were archival evidence.
- Use a clear archive label or lower-third when footage is shown.
- Record source URL, creator, collection, year, license, usage scope, and date checked.
- Preserve original color or black-and-white characteristics.
- Apply film grain or camera movement only to a clearly labeled reconstruction or period treatment.
- Prefer Wikimedia Commons, Olympic archives, national archives, or licensed stock where rights are clear.

## Asset manifest additions

Use separate manifest entries for:

- Character assets
- Reenactment assets
- Verified photographs
- Licensed video clips
- Newspapers and records
- Maps and document overlays
- Reusable transitions

Every archival entry must include:

```text
asset_id:
file:
type:
status: [verified_archival | licensed_footage | public_domain | licensed | review_required]
source_url:
creator_or_collection:
date_published:
date_checked:
license:
allowed_use:
attribution:
scene_usage:
```

## Shared-code boundaries

Likely reusable additions after character approval:

- `character.py`: character pose resolution and frame compositing
- `documentary.py`: archive panel, captions, and provenance overlays
- `transitions.py`: period-document or fade transitions
- `ken_burns.py`: slow zoom/pan for verified photographs

Do not add these modules until the character pack and scene contract are approved.

## Approval required before implementation

Approve:

1. Character visual direction and age states.
2. Whether hospital scenes use period imagery or silent reenactment.
3. The 10-scene outline and duration.
4. Archival sources and their licensing budget.
5. The first scene to implement.

After approval, implementation should proceed in this order:

1. Character reference sheet
2. Transparent pose pack
3. Asset manifest and licensing review
4. One short character test scene
5. Scene 1
6. Remaining scenes
