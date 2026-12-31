# Scene 01 — Cinematic Character Introduction

## Status

**Implementation plan only. No code or asset changes until approved.**

## Creative objective

Open the documentary like a 1938 historical biographical film: meet Károly Takács as a distinguished Hungarian Army soldier before showing him as an Olympic champion.

## 30-second sequence

| Time | Beat | Camera | Composition |
| --- | --- | --- | --- |
| 0–6 s | Aerial establishment | Slow drone-style forward movement and descent | Wide military campus, barracks, parade ground, trees, morning sunlight |
| 6–12 s | Enter the campus | Smooth tracking movement toward the courtyard | Soldiers marching, officers supervising, distant activity |
| 12–20 s | Introduce Károly | Wide-to-medium transition and side tracking | Károly walks confidently from barracks through the campus; soldiers acknowledge him |
| 20–26 s | Character close-up | Slow push-in with gentle side movement | Determined but calm face; natural military posture |
| 26–30 s | Foreshadow the champion | Match cut or crossfade to shooting range | Right-handed Károly at range holding a pistol; voiceover establishes reputation |

## Layer model

### 0–6 seconds

1. Sky and atmospheric haze.
2. Distant campus buildings.
3. Distant trees and landscape.
4. Main campus aerial plate.
5. Foreground foliage optional.
6. Subtle light and dust particles.

### 6–12 seconds

1. Ground-level or oblique campus plate.
2. Distant marching-soldier layer.
3. Central parade-ground layer.
4. Károly not yet introduced, or only a small distant silhouette.
5. Officers and formation activity.

### 12–20 seconds

1. Károly walking sprite.
2. Distant and midground soldier sprites.
3. Barracks and campus environment.
4. Foreground haze, dust, and moving foliage.

### 20–26 seconds

1. Close-up/portrait sprite or a tightly cropped 1938 Károly pose.
2. Soft campus background plate.
3. Light flare and controlled depth blur.
4. Optional lower-third date and location.

### 26–30 seconds

1. Shooting-range plate.
2. Right-handed Károly shooting pose.
3. Target, stand, and prop pistol as independent layers.
4. Documentary record card or title transition.

## Camera implementation

- Use frame-level scale and position transforms over the background assets.
- The opening aerial shot moves forward and descends by combining a slight zoom with a vertical/diagonal pan.
- Tracking shots move the character and foreground parallax at different rates.
- Close-up can be implemented with an asset-specific scale and camera crop rather than artificial resizing of a low-resolution subject.
- Keep camera timing in `config.py` so it can be tuned without changing frame code.

## Character animation

- Use independent poses for walking rather than manually moving a static full-body image if walking frames are available.
- If only one transparent walking pose is supplied, animate it with:
  - small vertical stride bob,
  - arm and shoulder asymmetry only if separate parts exist,
  - subtle dust and shadow contact,
  - no fake skeletal deformation.
- Károly must remain separate from the background.
- Supporting soldiers should have independent loops or small positional offsets.

## Engineering approach

- Keep the existing Pillow/FFmpeg architecture and `Renderer`.
- Load assets through paths relative to `AssetFolder`.
- Add scene-only asset constants in `config.py`.
- Add reusable helper functions only for this scene unless the implementation proves useful across scenes.
- Do not modify `_common/engine` until a shared camera need is demonstrated.
- Use a 30 FPS, 30-second canvas for this scene, while keeping 1280×720 dimensions.
- Validate missing assets before rendering.

## Asset-discovery findings

A recursive inventory found 135 image files, but none form a complete Scene 01 production package. The only 1938 character is a 1024×1536 RGB reference with a baked checkerboard; it is not a transparent walking sprite. The 1948 portrait is not suitable for the 1938 introduction. The received shooting-range background is not an aerial or campus environment.

### Shot readiness

| Shot | Status | Reason |
| --- | --- | --- |
| Aerial campus 0–6 s | Blocked | No aerial campus asset |
| Campus activity 6–12 s | Blocked | No ground campus, soldier, or officer sprites |
| Károly walking 12–20 s | Blocked | Reference-only RGB walking image; no transparent walking cycle |
| Close-up 20–26 s | Blocked | No verified 1938 portrait; 1948 asset is period-mismatched |
| Shooting transition 26–30 s | Blocked | No transparent right-handed pose or isolated pistol/target |

## Revised implementation gate

Do not modify scene code until these minimum asset sets are available:

1. Three or more transparent 1938 Károly walking poses or a verified walking sprite sheet.
2. Transparent 1938 Károly standing and portrait assets.
3. Transparent 1938 right-handed shooting pose and isolated pistol.
4. Aerial campus and ground/courtyard environments in 16:9.
5. One or more transparent soldier/officer sprites.
6. Character-free target range as the final-shot environment.

## Planned implementation after asset approval

- Update `scene_01_asset_manifest.json` to mark only verified assets as ready.
- Replace the temporary 12-second text/card scene with a 30-second scene using `config.py` timing constants.
- Load assets through relative `AssetFolder` paths.
- Render the aerial and campus shots as layered background compositions only if separate layers exist.
- Animate Károly only with a verified walking cycle or approved transparent poses.
- Keep the 1948 portrait outside Scene 1.
- Preserve the master and extracted crop folders as reference-only sources.
