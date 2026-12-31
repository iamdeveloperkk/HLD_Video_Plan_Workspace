# Fragment Asset Generation Prompts

These prompts are ready to paste into ChatGPT. They request original, fragment-specific SVG assets and integration with the existing animation code. Selected neutral PNG assets from the reference pack are already integrated into the current fragment preview renders. A pack from CyberSecurityVideo2 Scene 01 is staged at `AssetFolder/references/CyberSecurityVideo2_scene_01_visual_assets/`; it remains visual-style/compositing reference, not approved system-design content. Custom system-design SVG assets have not been generated. Blueprint approval is still pending, and script production has not started.

## Fragment 1: Single-Server Starting Point

```text
Work as a technical animation asset designer and Python engineer. Create a polished, original asset folder for Fragment 1 of this local project:

Project: Animation_videos/System_Design_Alex_Xu/SystemDesignVideo1/
Fragment: CodeFolder/scenes/fragment_01_code/scene.py
Asset destination: CodeFolder/scenes/fragment_01_code/assets/
Working title: System Design Explained: Scale from 1 User to 1 Million

First inspect the fragment scene, CodeFolder/reusable/fragment_visuals.py, CodeFolder/video_config.py, the common animation engine, and AssetFolder/REFERENCES.md. The current scene draws a single user, an application server, a database, request arrows, and a traffic-growth/bottleneck takeaway. Keep its 30-second prototype and renderer interface intact. Use the copied CyberSecurityVideo2 pack only as a visual-quality/compositing reference; do not reuse its attacker, SQL, or attack/impact assets or their security-specific meanings.

Create a small, coherent set of original SVG illustrations for:
- A single user/client initiating a request
- An application server or compact server rack
- A database cylinder with a few data details
- A request packet or traffic-growth indicator, only if useful

Use one consistent technical-explainer visual language: crisp geometry, restrained depth, transparent backgrounds, readable at 64-160 pixels, cool cyan/teal highlights with a limited warm amber accent for the bottleneck. Keep labels and all text in Python, not embedded in the SVG. Use original generic symbols only; do not use vendor logos or copy existing artwork.

Save self-contained SVG source files in the specified assets folder. Use fixed viewBox dimensions, no external images, fonts, scripts, or network references. Keep each file reasonably small. Integrate the assets into Fragment 1 so the rendered composition uses them instead of relying only on plain rectangles. Follow existing project APIs; do not copy or unnecessarily modify Animation_videos/_common/. Preserve a graceful fallback to the existing vector drawing if an asset cannot load, and cache rasterized SVGs so they are not converted on every frame.

Render a preview to a new filename ending in `_assets_preview.mp4`; do not overwrite the existing prototype MP4. Run Python compilation and the fragment render, then report every created/changed path and the exact validation results. Do not edit BLUEPRINT.md or SCRIPT.md, mark the blueprint approved, or start narration production. If you cannot write directly to my workspace, provide the complete SVG contents and exact code changes grouped by destination path.
```

## Fragment 2: Horizontal Application Scaling

```text
Work as a technical animation asset designer and Python engineer. Create a polished, original asset folder for Fragment 2 of this local project:

Project: Animation_videos/System_Design_Alex_Xu/SystemDesignVideo1/
Fragment: CodeFolder/scenes/fragment_02_code/scene.py
Asset destination: CodeFolder/scenes/fragment_02_code/assets/
Working title: System Design Explained: Scale from 1 User to 1 Million

First inspect the fragment scene, CodeFolder/reusable/fragment_visuals.py, CodeFolder/video_config.py, the common animation engine, and AssetFolder/REFERENCES.md. The current scene shows a load balancer distributing requests to three stateless app-server instances, all using a shared database. Preserve that idea, its 30-second prototype, and the existing renderer interface. Use the copied CyberSecurityVideo2 pack only as a visual-quality/compositing reference; do not reuse its attacker, SQL, or attack/impact assets or their security-specific meanings.

Create a small, coherent set of original SVG illustrations for:
- A load balancer/router distributing requests
- One reusable application-server instance that can be shown three times with clear instance variation
- A shared database with connection points
- A moving request/traffic packet, only if useful

Use the same family style across all assets: crisp technical-explainer geometry, transparent backgrounds, readable at 64-160 pixels, cool cyan/teal request-flow highlights, and a limited amber accent for the shared-database bottleneck. Keep labels and text in Python. Use generic original symbols; do not use vendor logos or copied artwork.

Save self-contained SVG source files in the specified assets folder. Use fixed viewBox dimensions, no external images, fonts, scripts, or network references. Keep files reasonably small. Integrate them into Fragment 2, keeping the three app instances visually consistent and the request routes legible. Follow existing project APIs; do not copy or unnecessarily modify Animation_videos/_common/. Preserve the existing vector fallback and cache SVG rasterization so assets are not converted on every frame.

Render a preview to a new filename ending in `_assets_preview.mp4`; do not overwrite the existing prototype MP4. Run Python compilation and the fragment render, then report every created/changed path and the exact validation results. Do not edit BLUEPRINT.md or SCRIPT.md, mark the blueprint approved, or start narration production. If you cannot write directly to my workspace, provide the complete SVG contents and exact code changes grouped by destination path.
```

## Fragment 3: Cache and Read Replicas

```text
Work as a technical animation asset designer and Python engineer. Create a polished, original asset folder for Fragment 3 of this local project:

Project: Animation_videos/System_Design_Alex_Xu/SystemDesignVideo1/
Fragment: CodeFolder/scenes/fragment_03_code/scene.py
Asset destination: CodeFolder/scenes/fragment_03_code/assets/
Working title: System Design Explained: Scale from 1 User to 1 Million

First inspect the fragment scene, CodeFolder/reusable/fragment_visuals.py, CodeFolder/video_config.py, the common animation engine, and AssetFolder/REFERENCES.md. The current scene shows an app tier, a cache for repeated reads, a primary database for writes, a read replica, and consistency trade-offs. Preserve that teaching point, the 30-second prototype, and the renderer interface. Use the copied CyberSecurityVideo2 pack only as a visual-quality/compositing reference; do not reuse its attacker, SQL, or attack/impact assets or their security-specific meanings.

Create a small, coherent set of original SVG illustrations for:
- A cache (distinct from persistent database storage)
- A primary database that accepts writes
- A read replica that serves copied data
- A replication-flow or replica-lag indicator, only if useful

Use the same family style across all assets: crisp technical-explainer geometry, transparent backgrounds, readable at 64-160 pixels, cool cyan/teal for reads, and a restrained amber accent for writes or consistency warnings. Keep labels and text in Python. Use generic original symbols only; do not use vendor logos or copy existing artwork.

Save self-contained SVG source files in the specified assets folder. Use fixed viewBox dimensions, no external images, fonts, scripts, or network references. Keep files reasonably small. Integrate the assets into Fragment 3 so cache reads, primary writes, and replication remain visually distinct. Follow existing project APIs; do not copy or unnecessarily modify Animation_videos/_common/. Preserve the existing vector fallback and cache SVG rasterization so assets are not converted on every frame.

Render a preview to a new filename ending in `_assets_preview.mp4`; do not overwrite the existing prototype MP4. Run Python compilation and the fragment render, then report every created/changed path and the exact validation results. Do not edit BLUEPRINT.md or SCRIPT.md, mark the blueprint approved, or start narration production. If you cannot write directly to my workspace, provide the complete SVG contents and exact code changes grouped by destination path.
```