# Grease Pencil v3 (checked December 2026)

- Blender 4.3 rebuilt Grease Pencil (v3) on the new curve/attribute system; the Python API changed
  (layers → frames → drawings; strokes are curves with attributes). Old scripts need updating.
- Blender 5.0 added GP motion blur and a Pen tool; 5.1–5.3 reworked fill.
- **Blender 5.3 disabled the "Frame Duration" feature:** end frames convert to empty drawings,
  which changes how scripts read keyframe lengths.
- Line Art is a GP modifier; bake it to strokes before heavy edits.
Use GP for hand-drawn effects, smears, speed lines, 2D-in-3D characters and storyboards.
