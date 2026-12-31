# Animation Engine

Reusable Pillow, NumPy, and FFmpeg primitives for technical architecture explainers. Components own their bounds and draw themselves; scenes describe composition, timing, and connections.

## Default frame rate

`canvas.DEFAULT_FPS` is the central default for generated videos and is currently 60 FPS. New video configs and standalone scene configs should reference this constant rather than hard-code a frame rate. A specific video may still override it intentionally. Existing MP4 files are not changed by updating this setting; rerender them to produce 60 FPS output.
