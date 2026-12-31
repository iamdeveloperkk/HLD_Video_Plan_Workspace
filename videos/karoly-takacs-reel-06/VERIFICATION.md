# Reel 06 verification and unresolved issues

## Checks completed

- `ffprobe`: H.264, 720 × 1280, 24 fps, 1,490 frames; 48 kHz stereo AAC.
  Video and audio each report 62.083333 seconds and start at zero.
- FFmpeg decoded the complete export with `-xerror` without error. Black
  detection found no intervals of at least 0.25 seconds at the chosen
  threshold. Measured audio true peak: -6.2 dBFS.
- The decoded final mix correlates with the narration at zero measured lag
  (0.992 overall; 0.961–0.999 in sampled two-second sections from 0 to
  52 seconds). This supports that the source take is present throughout;
  it does not prove correct words, pronunciation or intelligibility.
- Outro audio correlates with the source outro at zero measured lag
  (0.99998). The source outro is eight seconds and starts in the edit at
  54.083 seconds.
- Sampled frames show English key phrases, the moving watermark, the
  injury reconstruction, left-hand shooting, a Hungarian flag in the
  victory shot, the 571 and 580/600 captions, and the established channel
  logo. The score captions agree with the cited results in
  [RESEARCH.md](RESEARCH.md).

## Not yet verified or not present

- Full playback and listening were not performed. Verify narration from
  beginning to end, name pronunciation, caption timing and readability,
  music balance, transitions and outro join before release. Correlation and
  peak measurements do not establish perceptual quality.
- Sampled frames do not establish full-motion hand continuity, identity,
  watermark overlap, period-correct uniforms and equipment, or freedom from
  generated-artifact errors. The depicted scenes are reconstructions.
- There is no identifiable Valiente, verified Olympic venue, three
  centre-target impacts, actual gold medal, scoreboard, or competition
  crowd in the selected footage. The score is conveyed by captions and
  narration rather than a scoreboard. Do not treat reconstructed visuals
  as documented shots or archival records.
- Distinct pistol, target-impact, breath, range and crowd effects and a
  separately sourced orchestral victory cue were not available in the
  selected assets. The edit uses the existing instrumental and heartbeat
  instead. Rights documentation for the reused instrumental was not
  independently verified during this edit.
- The narration-generation start response reported 312 credits; a later
  response reported 311.5. Final billing is unconfirmed.

No publication has been authorized or performed.
