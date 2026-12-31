# Boundary-Aware Extraction Quality Report

## Summary

- Proposed and extracted assets: **43**
- Extraction coordinates: source pixel coordinates
- Master image dimensions: 1672×941
- Original master modification: **none**
- Replacement artwork generated: **none**

## Boundary method

- Visual panel inspection of the master 1672×941 image
- Strong vertical and horizontal edge candidates identified
- Cream gutters and panel borders used as primary boundaries
- Subject-level crops use natural visual bounds inside panel boundaries
- Subject-level files remain opaque reference crops, with no transparency claim

## Validation results

- Extracted files open correctly: PASS
- Source dimension preserved without resize or upscale: PASS
- Master copy checksum matches source: PASS
- No transparent-background claim: PASS
- Python animation code unchanged: PASS
- Existing scene implementations unchanged: PASS

- Source SHA-256: `b50934151f04340bd8ff995d2674a15665439ea932628f5be6f4cb928cf3f9ca`
- Master copy SHA-256: `b50934151f04340bd8ff995d2674a15665439ea932628f5be6f4cb928cf3f9ca`

## Manual-review items

- `karoly_1938_young_subject`: (356,48)–(506,292); adjacent: n, e, i, g, h, b, o, r, _, c, h, a, r, a, c, t, e, r, _, p, a, n, e, l, s
- `karoly_postaccident_hospital_subject`: (514,48)–(677,292); adjacent: n, e, i, g, h, b, o, r, _, c, h, a, r, a, c, t, e, r, _, p, a, n, e, l, s
- `karoly_left_training_subject`: (685,48)–(855,292); adjacent: n, e, i, g, h, b, o, r, _, c, h, a, r, a, c, t, e, r, _, p, a, n, e, l, s
- `karoly_1948_subject`: (863,48)–(1026,292); adjacent: n, e, i, g, h, b, o, r, _, c, h, a, r, a, c, t, e, r, _, p, a, n, e, l, s
- `karoly_1952_subject`: (1034,48)–(1194,292); adjacent: n, e, i, g, h, b, o, r, _, c, h, a, r, a, c, t, e, r, _, p, a, n, e, l, s
- `support_fellow_soldier_subject`: (1246,72)–(1324,292); adjacent: n, e, i, g, h, b, o, r, _, s, u, p, p, o, r, t, i, n, g, _, c, h, a, r, a, c, t, e, r, s
- `support_army_officer_subject`: (1332,72)–(1404,292); adjacent: n, e, i, g, h, b, o, r, _, s, u, p, p, o, r, t, i, n, g, _, c, h, a, r, a, c, t, e, r, s
- `support_valiente_subject`: (1412,72)–(1474,292); adjacent: n, e, i, g, h, b, o, r, _, s, u, p, p, o, r, t, i, n, g, _, c, h, a, r, a, c, t, e, r, s
- `support_spectator_subject`: (1482,72)–(1668,292); adjacent: n, e, i, g, h, b, o, r, _, s, u, p, p, o, r, t, i, n, g, _, c, h, a, r, a, c, t, e, r, s
- `prop_pistol_subject`: (1270,394)–(1395,510); adjacent: a, d, j, a, c, e, n, t, _, p, r, o, p, s, _, o, r, _, c, a, p, t, i, o, n
- `prop_grenade_subject`: (1395,394)–(1475,510); adjacent: a, d, j, a, c, e, n, t, _, p, r, o, p, s, _, o, r, _, c, a, p, t, i, o, n
- `prop_target_subject`: (1488,388)–(1598,510); adjacent: a, d, j, a, c, e, n, t, _, p, r, o, p, s, _, o, r, _, c, a, p, t, i, o, n
- `prop_trophy_subject`: (1265,510)–(1400,630); adjacent: a, d, j, a, c, e, n, t, _, p, r, o, p, s, _, o, r, _, c, a, p, t, i, o, n
- `prop_medal_subject`: (1400,510)–(1550,630); adjacent: a, d, j, a, c, e, n, t, _, p, r, o, p, s, _, o, r, _, c, a, p, t, i, o, n
- `prop_newspaper_subject`: (1548,510)–(1672,630); adjacent: a, d, j, a, c, e, n, t, _, p, r, o, p, s, _, o, r, _, c, a, p, t, i, o, n

## Neighbour contamination review

- Character panel crops exclude adjacent panel gutters.
- Subject crops are flagged medium confidence where a shared visual boundary may include a neighboring edge.
- Environment panels include full individual illustration panels but may retain their embedded captions.
- Prop crops avoid neighboring prop subjects where natural bounds are clear.
- Scene cards use equal-width boundaries and preserve their original proportions.
- Archival-style crops are not verified archival assets.

## Unsuitable for direct animation

- All extracted files are reference-only.
- Medium-confidence subject crops require manual edge review before sprite use.
- Clean transparent sprites and character-free 1280×720 environments require later regeneration.

