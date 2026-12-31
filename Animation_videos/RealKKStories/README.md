# Honesty Stories: Real-Life Lessons

This series explores honest, respectful, real-life stories and the benefits of telling the truth. The goal is to create emotional, memorable animated stories that teach without shaming or exaggerating real experiences.

## Series principles

- Preserve the storyteller's meaning and tone.
- Clearly label real events, composites, recreations, and assumptions.
- Avoid names or identifying details unless consent is explicit.
- Teach the lesson through consequence, reflection, and practical action.
- Keep the production, research, and ethical decisions visible in each video folder.

## Videos

| Video | Status | Workspace |
| --- | --- | --- |
| Károly Takács | Main film in production; trailer assembled | [HonestyStoryVideo1](HonestyStoryVideo1/README.md) |

## Shared workflow

Use `Animation_videos/_template/` for each new video. Keep reusable rendering code in `Animation_videos/_common/`; place topic-specific research and production documents in the individual video folder.

Before scripting, complete research and the blueprint. Before building scenes, define the visual strategy and required assets. Render scenes through `tools.render_scene` from `Animation_videos/`.

```bash
python3 -m tools.render_scene \
  --series HonestyStories \
  --video HonestyStoryVideo1 \
  --scene scene_01
```
