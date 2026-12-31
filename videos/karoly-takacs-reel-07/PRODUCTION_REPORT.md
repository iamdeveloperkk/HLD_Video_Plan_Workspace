# Reel 07 production report — review cut

## Review cut assembled

[reel07_vertical_review_v1.mp4](reel07_vertical_review_v1.mp4) is a
57.5-second, 720 × 1280, 24 fps review cut assembled without additional
generation or expenditure. It uses saved Reel 7 footage, including the
user-selected firing clip, plus saved Reel 4 competition and victory
footage, the Reel 5 Helsinki exterior, take 1, candidate sound assets,
English key phrases, moving watermark and the established eight-second
outro. [subtitles_en.srt](subtitles_en.srt) records the on-screen phrases.
The export is not yet approved as final.

The target-hit and opponent shots remain unavailable. Result accents are
therefore editorial text on other footage, not images of target impacts
or opponents. Period-correct podium and medal footage also remains absent.
The victory footage used is a generic range reaction, not a reconstruction
of the 1952 medal ceremony. The user explicitly requested use of existing
footage rather than further fal credit purchases.

Automated checks confirmed full decode, duration, vertical resolution,
audio presence and peak levels; sampled frames show the watermark, captions
and logo outro. They do not replace listening or full-motion review.
See [VERIFICATION_REPORT.md](VERIFICATION_REPORT.md) for precise results.

## Saved work

- [Original Hindi script](SCRIPT.md) and
  [research](RESEARCH.md), with the fictional shooting sequence identified.
- Two generated Irshad/`eleven_v4` narration takes:
  [take 1](audio/narration_irshad_take1.mp3) (47.360 seconds) and
  [take 2](audio/narration_irshad_take2.mp3) (48.000 seconds). Both
  decoded completely. Delivery, pronunciation and completeness have not
  been independently listened to, so no take is approved.
- [Draft English key phrases](subtitles_en_draft.srt), based on take 1's
  service word alignment; listening and readability review are required.
- [Generated sports score](audio/music_sports_trailer.mp3) (50 seconds),
  [pistol](audio/sfx_pistol.mp3), [target impact](audio/sfx_target.mp3)
  and [crowd](audio/sfx_crowd.mp3). These have not been independently
  listened to. The music was prompted as instrumental, but the service
  reported `instrumental: false` and `lyrics_type: auto`; absence of
  vocals is unverified.
- Six new native-vertical 720 × 1280, 24 fps, five-second
  [footage candidates](footage/), plus the
  [established character reference](reference/established_character.png).
  Generated clips are reconstructions, not archive footage.

## Visual review and gaps

- Sampled frames of the intro, aim and firing candidates show the
  established character and a left-hand shooting pose with the injured
  right side covered. They have not had full-motion continuity or period
  equipment review. The focus candidate needs further anatomy review.
- The two generated podium/medal candidates show medals on neck ribbons.
  An IOC reference states neck-worn medals were first designed for Rome
  1960, so these candidates should not be used as accurate 1952 ceremony
  footage. [IOC medals reference](https://stillmed.olympic.org/media/Document%20Library/OlympicOrg/Factsheets-Reference-Documents/Games/Records-and-Medals/Reference-document-OG-Medals-from-Athens-1896-to-Rio-2016.pdf),
  checked 2026-12-31.
- The requested separate competitor and target shots failed server
  validation because the reference-to-video endpoint required a reference
  image or audio. Do not retry these jobs without observing the service's
  stated approval requirement.
- Two distinct attempts at period-correct podium/medal footage were
  rejected before submission with `403 balance_exhausted`. No corrected
  podium or medal asset exists. The fal account must be restored before
  generation can resume. Do not switch accounts or automatically retry.
- The imagined 9, 8 and three 10s have visible reconstruction labels in
  the review cut, but still need compatible imagery and listening-based
  timing review.

## Generation accounting

Eight five-second Muse Video 2 requests were submitted: six completed and
two failed validation. Two corrected-victory requests were rejected without
starting due to the exhausted balance. Job IDs are in [README.md](README.md).
The catalog listed $0.20 per five-second job; actual fal billing is
unconfirmed.

ElevenLabs reported 356 credits per narration take at submission; completed
generation metadata reports 356.5 credits each. Submission responses
reported 450 credits for music and four variants for each of three effects
at 8 credits each. Final account billing has not been independently
reconciled. The music and selected effect IDs are recorded in
[README.md](README.md).

## Remaining work

Review complete playback, Hindi narration, sound effects, music, caption
timing and full-motion historical and visual consistency. Decide whether
the current range footage is sufficient or whether period-correct
competition, target and podium/medal footage must be obtained. The music's
vocal status remains unknown. No final video has been approved or
published.
