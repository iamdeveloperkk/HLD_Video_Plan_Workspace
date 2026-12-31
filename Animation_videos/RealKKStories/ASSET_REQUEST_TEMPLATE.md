# Honesty Stories — Asset and Animation Prompt Format

Use this format when asking ChatGPT to prepare assets and animation instructions for a story.

## Prompt language

Tell ChatGPT:

> Create the complete visual asset package and animation instructions for this honesty story. Preserve the meaning, truthfulness, and tone of the story. Do not invent facts, real identities, names, locations, or copyrighted characters. Use consistent, original, simple 2D animated characters and clearly label any composite or recreated details.

## Recommended input format

```text
SERIES: Honesty Stories
PROJECT: [video folder name]
STORY TITLE: [working title]
STORY SOURCE: [first-person / published source / composite]
PERMISSION: [approved / need consent / anonymized]
TARGET LENGTH: [minutes]
TARGET AUDENCE: [audience]
VISUAL STYLE: [warm editorial 2D animation / simple flat animation]
ASPECT RATIO: 16:9
CANVAS: 1280 x 720
THEME:
- Background:
- Primary:
- Secondary:
- Accent:

FACTUAL STORY:
[Verified events only]

ASSUMPTIONS OR DRAMATIZATION:
[What is inferred or recreated]

STORY SUMMARY:
[Short description]

EMOTIONAL ARC:
[Beginning → tension → choice → consequence → lesson]

SCENES:
1. [Scene summary]
2. [Scene summary]

VOICEOVER:
[Optional script or tone notes]

DELIVERABLE REQUIREMENTS:
- Asset manifest
- Scene-by-scene animation instructions
- Exact image prompts
- Character consistency sheet
- Background prompts
- Text-safe areas
- Motion list
- Transitions
- Sound/SFX suggestions
- File names
- Any privacy warnings
```

## Required ChatGPT output format

```text
ASSET_PACKAGE

1. CHARACTER_SHEET
- Character ID:
- Role:
- Appearance:
- Clothing:
- Distinguishing features:
- Allowed expressions:
- Character reference prompt:

2. SCENE_ASSETS
Scene 01:
- scene_id:
- purpose:
- background_prompt:
- prop_prompts:
- character_prompts:
- text_on_screen:
- safe_to_generate:
- avoid:
- source_status: [factual / recreation / assumption]

3. ANIMATION_INSTRUCTIONS
Scene 01:
- Duration:
- Camera movement:
- Character actions:
- Props:
- Timing:
- Entrance animation:
- Exit animation:
- Transition:
- Emphasis effects:
- Sound effects:

4. FILE_MANIFEST
- expected_file_name:
- logical_asset_name:
- asset_type:
- dimensions:
- format:
- scene_usage:
- license_status:

5. STORYBOARD_SEQUENCE
Scene 01:
- narration:
- on-screen visual:
- visual action:
- duration:
- end state:

6. CONSISTENCY_RULES
- Character appearance:
- Colors:
- Lighting:
- Perspective:
- Level of detail:
- Line style:
- Text style:

7. PRIVACY_AND_SOURCE_CHECK
- Identifying details retained:
- Identifying details removed:
- Recreations clearly marked:
- Names replaced:
- Potential risks:
```

## ChatGPT prompt sentence

Paste this before the story details:

> You are creating an asset package for an animated real-life honesty story. Return every prompt in the exact `ASSET_PACKAGE` format above. Keep the story factual, avoid identity exposure, and use only original asset descriptions suitable for 2D animation. Separate verified facts, recreations, and assumptions. Do not add dialogue or events unless explicitly supplied.
