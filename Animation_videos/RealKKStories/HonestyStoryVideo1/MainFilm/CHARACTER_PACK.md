# Károly Takács Character Pack

## Purpose

Create one reusable, original illustrated character system for the entire Honesty Stories Károly Takács production. The pack is the first implementation milestone; scene animation begins only after this character is approved.

## Initial reference received

The 1672×941 concept reference sheet is archived at:

- `AssetFolder/characters/karoly/reference/karoly_resilience_in_frames_reference.png`

This image establishes creative direction for the recurring character and the 10-scene flow. It is not transparent, not a rig, and must not be presented as archival material or used as individual production poses until separated into approved assets.

## Approval status

- [ ] Overall character direction approved
- [ ] 1938, post-accident, 1948, and 1952 identities approved
- [ ] Warm editorial 2D visual style approved
- [ ] Transparent character pose pack approved
- [ ] Period clothing and objects passed historical review

## Canonical visual identity

- Hungarian military officer and Olympic pistol shooter
- Consistent face, nose, jaw, eyebrows, hairstyle, height, and build
- Warm editorial 2D illustration with period-accurate clothing
- Neutral line weight and muted period palette
- Transparent background for every production pose
- No copyrighted character, public-figure likeness claim, or generated archival-photo substitution

## Required ages and states

| State | Period | Character notes |
| --- | --- | --- |
| Young champion | 1938 | Right-handed shooting champion; compact military training appearance |
| Post-accident | 1938–1939 | Hospital state; bandaged right hand; restrained, empathetic expressions |
| Left-handed trainee | 1939–1948 | Determined, focused, gradually more confident |
| London competitor | 1948 | Mature competitor; formal Olympic or Hungarian national team period-accurate appearance |
| Helsinki champion | 1952 | Mature champion; same identity, slightly older visual treatment |

## Required pose set

### Core views

- Front neutral
- Front slightly left
- Front slightly right
- Three-quarter left
- Three-quarter right
- Left profile
- Right profile

### Expressions

- Neutral
- Happy
- Determined
- Disappointed
- Concerned
- Resigned
- Celebrating
- Proud
- Receiving medal

### Reusable poses

- Standing
- Walking
- Sitting
- Looking left
- Looking right
- Looking forward
- Holding pistol right-handed
- Holding pistol left-handed
- Taking aim right-handed
- Taking aim left-handed
- Right hand in bandage or sling
- Reaching for a training pistol
- Releasing shot
- Celebrating victory
- Receiving medal
- Raising medal

## Export conventions

Use transparent PNG for compositing and SVG only when the pose can remain clean and editable.

```text
karoly_1938_front_neutral.png
karoly_1938_threequarter_determined.png
karoly_1938_postaccident_hospital.png
karoly_1938_lefthand_standing.png
karoly_1948_aiming_left.png
karoly_1948_celebrating.png
karoly_1948_medal.png
karoly_1952_standing_proud.png
```

Do not use “final” or “v1” names for source assets. Preserve the approved pose and increment versions in a manifest if revisions are needed.

## Character rig implementation approach

For the first working implementation:

1. Use approved transparent PNG poses as the initial phase.
2. Place them in the video `AssetFolder/characters/karoly/` directory.
3. Register each asset in `AssetFolder/asset_manifest.json` with source, state, pose, dimensions, and license status.
4. Add scene-local pose composites only where needed.
5. Do not create skeletal bone rigging until the final pose pack is approved.

## Consistency checklist

- Same facial proportions across every age state
- Same hairstyle family across every state
- No modern clothing or accessories in 1938–1952 scenes
- Same pistol silhouette and handedness logic
- Left-handed and right-handed poses do not reverse the same artwork
- Injury state is visible but respectful
- Archival-looking color treatment is not applied to the animated character unless requested

## Approval gates

The character pack is approved when:

- The reference sheet includes all five states
- Every required expression is visually consistent
- Aiming and celebration poses read clearly at 1280×720
- Transparent backgrounds pass compositing checks
- Period clothing and objects pass historical review
- The project manifest records all asset sources
