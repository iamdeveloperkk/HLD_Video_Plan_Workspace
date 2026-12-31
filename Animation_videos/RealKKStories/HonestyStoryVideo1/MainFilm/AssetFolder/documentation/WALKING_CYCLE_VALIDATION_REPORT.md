# Károly Walking Cycle — Validation Report

## Status

**BLOCKED — no independent four-pose PNG cycle is available.**

No contact-sheet files were cropped. No assets were copied or registered as production poses. No scene code or shared renderer was modified.

## Four downloaded walking-sheet candidates

| File | Dimensions | Mode | Alpha | Assessment |
| --- | --- | --- | --- | --- |
| `Károly Takács Walking Cycle Character Sheet-4.png` | 1774×887 | RGBA | Present; 0–255 | Multi-pose contact sheet; not an independent pose |
| `Four-Frame Soldier Walking Cycle-3.png` | 2172×724 | RGBA | Present; 0–255 | Multi-pose contact sheet; not an independent pose |
| `Four-Pose Military Walking Cycle-2.png` | 1774×887 | RGBA | Present; 0–255 | Multi-pose contact sheet; not an independent pose |
| `Four-Stage Vintage Military Walk Cycle-1.png` | 1774×887 | RGB | None | Multi-pose sheet; unsuitable for transparent pose extraction |

## Identity and gait validation

The visible Károly walking-cycle sheet shows consistent Candidate-A characteristics across four panels:

- Right-facing profile
- Same general face and hairstyle
- Same peaked cap and red-piping area
- Same olive uniform family
- Four clearly distinct gait phases

However, these facts do not establish four independent production PNGs. A contact sheet cannot confirm individual alpha edges, individual foot-ground alignment, or isolated image dimensions until each pose is delivered separately.

## Technical blockers

- No independent `karoly_walk_01.png`–`karoly_walk_04.png` files exist in Downloads or extracted folders.
- No walking-pose ZIP package was found.
- The only existing RGB walking reference remains non-transparent.
- The contact-sheet alpha state is not evidence that the four individual poses have clean isolated edges.
- Foot-ground alignment cannot be measured independently until each pose is separated or supplied.

## Required next assets

1. `karoly_1938_walk_01.png`
2. `karoly_1938_walk_02.png`
3. `karoly_1938_walk_03.png`
4. `karoly_1938_walk_04.png`

Each file must:

- Be independent, not a contact-sheet crop
- Use genuine RGBA transparency
- Maintain the Candidate-A face, hairstyle, cap, red piping, insignia, proportions and right-facing direction
- Include distinct but compatible gait phases
- Have the full character visible
- Share the same canvas scale or include a documented scale reference
- Provide an aligned foot baseline for compositing

## Decision

Do not copy, crop, register or render this cycle. Wait for an independently generated four-pose PNG package that matches Candidate A.
