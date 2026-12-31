# 1938 grenade drill accident replacement candidate

Status: one candidate generated; not approved for editing.
Part 3 remains on hold.

- Model: `fal-ai/kling-video/o1/reference-to-video`.
- Request ID: `01a2bbb5-2b49-75f2-b190-8cd550a92fb4`.
- Submission key: `reel03-1938-throwing-drill-replacement-20261228-v1`.
- Requested: five seconds, vertical 9:16, one candidate, safety checker enabled.
- Output: [grenade_drill_accident_1938_v2.mp4](./grenade_drill_accident_1938_v2.mp4).
- Measured output: 5.041667 seconds, 1080 x 1920, 24 fps, H.264;
  no audio stream. Full decoding completed without reported errors.
- Quote: $0.56 for a successful run; actual billing not independently confirmed.
- References: existing Scene 04 `shot_02_interruption.png` for identity and
  `shot_01_training.png` for style and setting.
- Historical basis: the [Olympics athlete profile](https://www.olympics.com/en/athletes/karoly-takacs)
  says a defective grenade exploded in his right hand in 1938; checked
  2026-12-28. The throwing movement and precise setting are illustrative
  reconstruction, not established historical details.
- Scope: candidate only; no timeline assembly or further generation.

## Preliminary sampled-frame review

- The character appears broadly similar to the reference and starts a
  right-handed throwing movement. Background figures remain visible despite
  the request for one person.
- No clear explosion flash was visible in the reviewed samples; a brief flash
  between samples cannot be ruled out. The grenade is small and partly hidden
  by the hand.
- The face and moving body appear blurred or distorted in samples near the end
  of the throwing motion, roughly 3.7-4.1 seconds.
- The transition near 4.2 seconds contains a horizontal strip of the scene
  surrounded by black, rather than a clean immediate cut to full black.
  FFmpeg's threshold-based black detection reports 4.25-5.0 seconds as black,
  but that does not mean every pixel in that interval is black.
- No graphic injury was apparent in the sampled frames. Continuous playback
  and frame-by-frame inspection have not been performed; motion, burst timing,
  hand visibility after any flash, and full-clip suitability remain unverified.
