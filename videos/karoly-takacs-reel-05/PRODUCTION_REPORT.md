# Reel 05 production and quality-control report

Status: the user approved [story review v1](review/reel05_story_review_v1.mp4)
and separately authorized final assembly with text, music, watermark and
outro. The [final export](reel05_final_vertical_v1.mp4) is ready for visual
and audio review; publication is not authorized.

## Picture and text

The [storyboard](STORYBOARD.md) records the source shots and provisional
cuts. The existing footage is illustrative cinematic reconstruction, not
archival footage. The approved story file and all original source clips
remain intact. No images were mirrored, stretched or upscaled.

| Approximate time | Caption |
| --- | --- |
| 0.7–4.9 s | 1939 \| NATIONAL CHAMPION |
| 18.5–22.9 s | 1938 \| JAPAN WITHDRAWS |
| 23.0–26.5 s | CHINA - JAPAN WAR |
| 31.7–38.4 s | 1940 \| HELSINKI |
| 46.6–53.0 s | 1944 \| LONDON |
| 53.1–56.8 s | TWO GAMES CANCELLED |

These are brief overlays, not slides. Caption timing relative to the spoken
words needs listening review. The moving `@beyondthesyllabusyt` watermark
uses the corners and centre; it is disabled during the black ending and is
also present on the outro. Sampled frames were checked, but do not establish
full-motion readability or absence of overlap with faces.

## Audio and outro

- The locked narration is carried over from the approved story edit. The
  story file attenuated its source to 80% without changing its pace.
- The [Reel 3 instrumental](../../Animation_videos/RealKKStories/HonestyStoryVideo1/MainFilm/OutputFolder/HonestyStories_original_instrumental_v2.wav)
  is mixed under narration at 30% of its source amplitude, faded in and
  faded out by 70.800 s. The mix needs a full listening review.
- The story's black ending begins at 70.833 s. The existing
  [channel outro](../beyond-the-syllabus-logo/beyond_the_syllabus_outro_vertical_final.mp4),
  including its own audio, begins at 71.583 s and runs for eight seconds.
  Its picture was downscaled from 1080 × 1920 and converted from 30 to
  24 fps without stretching.

## Technical checks and remaining review

- H.264, 720 × 1280, 24 fps, 1,910 frames, 79.583 s; stereo AAC at
  48 kHz. Full audio/video decode passed; measured true peak was -6.1 dBFS.
- Black detection found 70.833–71.667 s, including the dark start of the
  outro. Against their source files, sampled audio correlation was 0.992237
  for the mixed story and 0.999978 for the outro, both with zero measured
  lag at 8 kHz. These numerical checks do not replace listening.
- Full final playback is still required to review the music balance, audio
  join, caption timing, watermark placement, character continuity and
  injured right hand. The user approved the underlying story edit, not this
  finished export.
- The local [assembly script](assemble_final.py) records finishing settings.
  No new generation was performed.
