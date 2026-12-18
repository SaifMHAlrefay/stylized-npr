# Outlines

| Method | Pros | Cons |
|---|---|---|
| Inverted hull (Solidify, flip normals, culled backface material) | Real-time, engine-friendly, per-object width | Only silhouettes and big creases; geometry cost ×2 |
| Line Art (Grease Pencil) | Render-time lines, creases, intersections, editable stroke style | Slower; heavy scenes; lines are GP objects |
| Freestyle (Cycles/EEVEE render) | Flexible line sets, styles | Render-only, slow, no viewport |
| Post-process edges (depth/normal) | Whole frame at once, games | Less control; thickness artefacts |

Width: silhouettes 1.5–3× interior lines. For distance consistency use screen-space width or
vertex-group-controlled thickness. Inverted hull thickness about 0.5–2% of object size.
