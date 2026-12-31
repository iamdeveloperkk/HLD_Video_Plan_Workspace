# Scene 01 — Asset Mapping and Substitute Review

## Shot 1 — Aerial campus introduction, 0–6 seconds

**Required:** 1920×1080 or 1672×941 aerial military campus, character-free.

**Closest existing asset:** `environments/military_range_1938/bg_military_range_1938.png`

**Decision:** Not acceptable as the aerial shot. It depicts a shooting range and cannot establish the military campus from above. No aerial campus asset exists.

**Implementation status:** Blocked.

## Shot 2 — Military campus activity, 6–12 seconds

**Required:** Courtyard, barracks entrance, parade ground, soldiers, officer, group marching.

**Closest existing asset:** Military shooting-range background.

**Decision:** Not acceptable for the campus activity sequence. The range is historically adjacent but not a military academy campus, and no supporting soldiers or officer sprites exist.

**Implementation status:** Blocked.

## Shot 3 — Károly introduction, 12–20 seconds

**Required:** Genuine transparent 1938 walking sprite; walking cycle preferred; independent layer; correct campus perspective.

**Existing candidate:** `characters/karoly/1938_military/karoly_1938_walking_reference.png`

**Decision:** Unusable as an independent production sprite. It is RGB, 1024×1536, and has a baked checkerboard background. It may be used only as a visual identity reference for later asset generation.

**Implementation status:** Blocked. No static portrait or extracted master-sheet crop may fill this requirement.

## Shot 4 — Character close-up, 20–26 seconds

**Required:** 1938 Károly portrait or close-up with matching face and uniform.

**Closest existing asset:** `characters/karoly/olympics_1948/karoly_1948_portrait.png`

**Decision:** Not acceptable for the 1938 Scene 1 close-up. It represents a later Olympic period and is not a verified 1938 character identity asset.

**Implementation status:** Blocked.

## Shot 5 — Shooting achievement transition, 26–30 seconds

**Required:** Shooting-range background; genuine 1938 right-handed Károly aiming sprite; period pistol; target.

**Closest existing assets:**

- `environments/military_range_1938/bg_military_range_1938.png`
- `props/extracted/prop_historical_pistol_1938_reference.png`
- `props/extracted/prop_shooting_target_reference.png`
- `characters/karoly/extracted_references/karoly_1938_young_subject.png`

**Decision:** The range is usable only as a candidate background. The pistol and target are master-sheet reference crops, not isolated transparent production props. The Károly crop is low-resolution and not transparent. No genuine right-handed shooting sprite exists.

**Implementation status:** Partially mapped but blocked from final implementation.

## Mapping summary

| Shot | Existing usable asset | Substitute accepted? | Blocker |
| --- | --- | --- | --- |
| 1 | Military shooting range | No | Wrong environment and no aerial campus |
| 2 | Military shooting range | No | Wrong environment; no soldiers/officer |
| 3 | Walking RGB reference | No | No transparency and baked checkerboard |
| 4 | 1948 portrait | No | Wrong period and age |
| 5 | Range, target, pistol reference | No | Missing isolated production assets |
