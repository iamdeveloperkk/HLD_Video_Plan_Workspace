# Honesty Stories fal.ai Clip Generator

This is an isolated, inactive tool for image-to-video clip generation. It does not modify Scene 01 or shared animation code.

## Setup

```bash
python3 -m pip install fal-client requests
export FAL_KEY="your_fal_api_key_here"
```

## Current shot_01 prompt

The manifest uses a refined 1938 courtyard keyframe prompt with right-edge walking direction, grounded feet, stable lateral framing, distant soldiers, and no rank/unit/insignia claims.

## Dry run

```bash
python tools/honesty_stories_i2v/generate_clip.py --shot shot_01 --dry-run
```

Dry run does not require `FAL_KEY` and does not call fal.ai.

## Scene assembly

After a normalized cached clip exists and the scene manifest is approved:

```bash
python tools/honesty_stories_i2v/assemble_scene.py --manifest tools/honesty_stories_i2v/scene_manifest.json --out tools/honesty_stories_i2v/cache_clips/scene_01.mp4 --dry-run
```

The assembler is video-only and does not call fal.ai or mux audio.

## Cache

Generated normalized clips are stored in `cache_clips/` using a hash of the keyframe, endpoint, prompt, duration and resolution.
