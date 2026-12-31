# Final video finishing

Run this local post-assembly step from the repository root. It requires Python,
Pillow from the root `requirements.txt`, FFmpeg with libx264 and ffprobe. No
generation service or credits are used.

```sh
python3 -m video_pipeline.finishing --input assembled.mp4 --output finished.mp4
```

Alternatively, supply compatible, already assembled scenes in order:

```sh
python3 -m video_pipeline.finishing \
  --scene scene-1.mp4 --scene scene-2.mp4 \
  --audio narration.wav --audio music.wav --output finished.mp4
```

Scenes must have compatible streams; normalize incompatible scenes before
joining. Additional audio must be aligned to time zero, including any silence
needed before a track starts. Multiple tracks are mixed at equal gain with a
limiter, so review their balance. The output is H.264 MP4 with 48 kHz stereo
AAC when audio is present. Inputs and existing outputs are never overwritten.
Each export creates a companion `.report.json` with properties, placements,
audio peak, checks and warnings.

## Adding the approved Reel outro

After the user approves the story edit, append the existing
[vertical logo outro](../../videos/beyond-the-syllabus-logo/beyond_the_syllabus_outro_vertical_final.mp4)
with its audio. It is an eight-second asset; account for it in the final
runtime. Keep the approved edit and the outro source untouched, and save the
result under a new filename.

1. Inspect both files with `ffprobe`. Normalize the outro to compatible video
   dimensions, frame rate, time base and audio format before joining. Do not
   stretch or upscale; convert to a lower frame rate only when needed.
2. Join the approved Reel and normalized outro in that order. The finisher's
   `--scene` workflow accepts compatible inputs. If the story is already
   watermarked, avoid applying a second watermark to it; ensure the outro
   also follows the channel watermark rule.
3. Check final duration, decode, audio levels, synchronization and the
   transition, including any AAC timestamp or encoder-delay shift. When
   preserving the locked edit is required, compare its frames and audio with
   the corresponding part of the final export.
4. Review the entire final video and listen to its audio, including the outro
   and watermark placement. Record the source, final path and review status
   in the video's production notes. Do not upload or publish without approval.

The watermark defaults to `@beyondthesyllabusyt` at 12% opacity and moves
through ten positions, including the corners and centre. Visibility depends on
the footage; use a JSON configuration to adjust it. For example:

```json
{
  "watermark_opacity": 0.5,
  "watermark_font_size": 42
}
```

Pass the file with `--config settings.json`. The example font size is in pixels;
choose it for the output dimensions. Other settings include `safe_margin`,
`bottom_safe_margin`, `position_sequence`, `position_intervals`,
`transition_duration`, `excluded_regions`, `output_resolution`, `output_fps`,
and `watermark_font`; see [config.py](config.py). Excluded regions are
normalized `[left, top, right, bottom]` rectangles. The finisher rejects
placements or transitions that may intersect these regions.

By default, the source frame rate is retained, and the video fits within
1920×1080 landscape or 1080×1920 portrait without upscaling. Output dimensions
are rounded down to even pixels. Explicit FPS may be 30 or 60 and cannot exceed
the source FPS. Inputs with rotation metadata, non-square pixels or non-zero
start times need normalization first.

When explicitly requested, a separate local export can package a constant
30 FPS MP4 at 120 FPS by repeating frames, without resizing or re-encoding
audio. This does not create smoother motion:

```sh
python3 -m video_pipeline.finishing.export_120fps input.mp4 output-120fps.mp4
```

The finisher preserves supported soft subtitles, checks timestamps and audio
true peak, and compares black intervals. It cannot detect faces, burned-in
captions, semantic audio sync or subjective watermark readability. **Review the
entire output visually and listen to it before use**, especially transitions
through the centre. ASS/SSA subtitle styling may change when converted to MP4
text.

Run the focused local tests with:

```sh
python3 -m unittest -v video_pipeline.finishing.test_finishing
```
