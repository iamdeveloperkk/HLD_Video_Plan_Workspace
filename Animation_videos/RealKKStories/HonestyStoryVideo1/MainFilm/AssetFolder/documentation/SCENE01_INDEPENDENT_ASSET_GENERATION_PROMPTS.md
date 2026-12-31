# Scene 01 — Independent Asset Generation Specifications

## Package rules

Generate one subject or one environment per image. Do not create contact sheets or collages. Do not crop or reuse the master storyboard. Return transparent PNG for every character and prop. Return 16:9 PNG for every environment. Use consistent warm cinematic editorial 2D styling and preserve the same 1938 Hungarian military uniform.

## Character identity

Use the received `karoly_1938_walking_reference.png` only as visual identity reference. It has no usable alpha channel.

Required identity:

- Distinguished 1938 Hungarian Army officer or sergeant aesthetic
- Confident calm face
- Consistent hairline, nose, jaw, eyebrows, and build
- Period-accurate brown/khaki Hungarian military uniform
- Leather boots and belt
- No modern accessories
- No pistol in walking or portrait assets unless separately requested
- Entire character visible inside the canvas with margin

## Priority 1 — Károly character assets

### 1. Walking cycle A

`karoly_1938_walk_01.png` — 1024×1536 transparent PNG. Three-quarter front walking pose, left foot forward, right arm natural, calm determined expression.

### 2. Walking cycle B

`karoly_1938_walk_02.png` — 1024×1536 transparent PNG. Mid-stride walking pose, alternate leg and arm positions, same identity.

### 3. Walking cycle C

`karoly_1938_walk_03.png` — 1024×1536 transparent PNG. Three-quarter walking pose, right foot forward, alternate arm position, same identity.

### 4. Walking cycle D

`karoly_1938_walk_04.png` — 1024×1536 transparent PNG. Walking pose at the push-off stage, same identity.

### 5. Standing

`karoly_1938_standing.png` — 1024×1536 transparent PNG. Upright military standing pose, hands relaxed or at side, confident expression.

### 6. Portrait

`karoly_1938_portrait.png` — 1024×1536 transparent PNG. Upper-body close-up, neutral-to-determined expression, 1938 military uniform visible.

### 7. Right-handed shooting

`karoly_1938_right_hand_shooting.png` — 1024×1536 transparent PNG. Stable three-quarter stance holding a period pistol in the right hand. No graphic injury or impact.

## Priority 2 — Supporting characters

### 8. Individual soldier

`soldier_1938.png` — 1024×1536 transparent PNG. Walking or standing Hungarian soldier, distinct face and uniform.

### 9. Senior officer

`officer_1938.png` — 1024×1536 transparent PNG. Supervising pose, distinct face, period rank details.

### 10. Marching group

`soldiers_marching_group.png` — 1920×1080 transparent PNG. Separate formation of soldiers for the parade-ground scene. Keep the group fully isolated and without text or logos.

## Priority 3 — Environments

Every environment must be character-free, prop-free unless named, and at least 1920×1080 16:9 PNG.

### 11. Aerial campus

`bg_military_campus_aerial.png`

- Wide aerial view of a historically inspired 1930s Hungarian military campus
- Barracks, central parade ground, trees, administrative buildings
- Morning sunlight
- No characters, text, logos, or modern vehicles

### 12. Campus ground

`bg_military_campus_ground.png`

- Ground or elevated cinematic view of the campus
- Leading lines toward the parade ground
- Warm morning atmosphere
- No characters or embedded text

### 13. Barracks entrance

`bg_barracks_entrance.png`

- 1930s Hungarian barracks entrance
- Character-free
- Matching architecture and palette to the aerial and ground views

### 14. Courtyard

`bg_campus_courtyard.png`

- Central courtyard with walking route
- Character-free
- Natural depth and foreground/background separation

### 15. Tree-lined walkway

`bg_campus_walkway.png`

- Tree-lined campus walkway
- Clear walking route through the midground
- Character-free

### 16. Parade ground

`bg_parade_ground.png`

- 1930s parade ground
- Formation lines and distant barracks
- Character-free

## Priority 4 — Props

Transparent PNG files with no hands unless the prop is inherently bundled.

- `hungarian_flag.png` — 1930s Hungarian military or national flag, isolated
- `barracks_sign.png` — period barracks sign with no invented historical wording
- `lamp_post.png` — 1930s campus lamp post
- `historical_pistol_1938.png` — period-appropriate pistol only
- `shooting_target.png` — isolated paper target and stand
- `military_emblem.png` — generic Hungarian 1938-style military emblem without a false national claim

## Priority 5 — Atmosphere overlays

Transparent PNG or PNG with true alpha where appropriate:

- `sunlight_rays.png`
- `walking_dust_particles.png`
- `campus_haze.png`
- `film_grain.png`
- `vignette.png`

Every overlay must contain no characters or unrelated geometry.

## Validation requirements

For every asset record:

- Filename
- Category
- Width and height
- Alpha status
- Entire subject visible
- Character/scene identity status
- Source and generation provenance
- Production or reference status

Do not deliver assets as a contact sheet or collage.
