# Animation Prototype

These are draft visual prototypes only. The blueprint remains unapproved, and no narration script has been started. Each fragment renders independently as a 30-second, 1280x720 MP4 at 30 FPS. The current scenes composite selected neutral tiles, arrows, particles, panels, and a subdued background from `AssetFolder/references/CyberSecurityVideo2_scene_01_visual_assets/`, with generic system-design glyphs drawn in Python. Security-specific source art is not used. Custom system-design SVGs have not been generated.

## Fragments

| Fragment | Draft visual | Renderer scene id |
| --- | --- | --- |
| 1 | Single user, application server, database, and the first bottleneck | `fragment_01` |
| 2 | Load balancer and horizontal application scaling; shared database remains | `fragment_02` |
| 3 | Cache and read replica scaling, with consistency trade-offs | `fragment_03` |
| 4 | Exploratory prototype: partition data across shards by key; approved-outline mapping pending | `fragment_04` |

Run from `Animation_videos/`:

```bash
python3 -m tools.render_scene --series System_Design_Alex_Xu --video SystemDesignVideo1 --scene fragment_01
python3 -m tools.render_scene --series System_Design_Alex_Xu --video SystemDesignVideo1 --scene fragment_02
python3 -m tools.render_scene --series System_Design_Alex_Xu --video SystemDesignVideo1 --scene fragment_03
python3 -m tools.render_scene --series System_Design_Alex_Xu --video SystemDesignVideo1 --scene fragment_04
```

Outputs are written to `System_Design_Alex_Xu/SystemDesignVideo1/OutputFolder/fragment_nn_output/`.

Asset-generation prompts for custom system-design SVGs are in [ASSET_PROMPTS.md](../ASSET_PROMPTS.md). New fragment-specific assets should stay in the corresponding fragment's `assets/` directory.

The standard scene MP4s use the current asset-integrated renders. `_assets_preview.mp4` files are retained as comparison copies. Fragment 4 is an exploratory draft and is not yet mapped to the approved 18-fragment outline.