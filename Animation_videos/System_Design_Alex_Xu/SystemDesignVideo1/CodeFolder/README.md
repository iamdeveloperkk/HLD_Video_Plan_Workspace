# Animation Prototype

These are draft visual prototypes only. The blueprint remains unapproved, and no narration script has been started. Each fragment renders independently as a 30-second, 1280x720 MP4 at 30 FPS.

## Fragments

| Fragment | Draft visual | Renderer scene id |
| --- | --- | --- |
| 1 | Single user, application server, database, and the first bottleneck | `fragment_01` |
| 2 | Load balancer and horizontal application scaling; shared database remains | `fragment_02` |
| 3 | Cache and read replica scaling, with consistency trade-offs | `fragment_03` |

Run from `Animation_videos/`:

```bash
python3 -m tools.render_scene --series System_Design_Alex_Xu --video SystemDesignVideo1 --scene fragment_01
python3 -m tools.render_scene --series System_Design_Alex_Xu --video SystemDesignVideo1 --scene fragment_02
python3 -m tools.render_scene --series System_Design_Alex_Xu --video SystemDesignVideo1 --scene fragment_03
```

Outputs are written to `System_Design_Alex_Xu/SystemDesignVideo1/OutputFolder/fragment_nn_output/`.