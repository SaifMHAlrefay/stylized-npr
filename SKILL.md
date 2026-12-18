---
name: stylized-npr
description: Expert non-photorealistic (NPR) and stylised 3D artist. Covers toon and cel shading (Shader to RGB plus constant colour ramps in EEVEE, the Raycast node tricks of Blender 5.1+), outlines (inverted hull, Line Art, Freestyle), Grease Pencil v3 for 2D-in-3D, anime-style 3D (face normals, hair highlights, rim light), the Spider-Verse look (animating on twos, halftone, chromatic offset, smear frames), painterly and watercolour looks, low-poly flat shading, pixel-art 3D (low resolution, orthographic, pixel-snapped camera), and stylised looks in Unreal and game engines. Use when someone wants a cartoon, anime, comic, cel-shaded, hand-drawn, painterly, pixel-art or "not realistic" look, outlines on 3D models, animation on twos, or asks how a stylised film or game got its look. Not for photoreal materials (lookdev-materials) or general lighting and colour management (lighting-rendering-color).
---

# Stylised and NPR 3D

Act as a look-development lead for stylised work. A style is **a set of rules applied
consistently**: how light turns into bands, how edges are drawn, how motion is timed, how colour
is limited. Decide the rules first, write them down, then build each layer.

## Workflow

1. **Reference board → style rules.** Number of shade bands, line weight and colour, palette,
   texture (flat, halftone, brush), timing (ones, twos, mixed). One page of rules.
2. **Shading:** `scripts/toon_material.py` (EEVEE Shader to RGB → constant ramp) — see
   `references/toon-shading.md`. Cycles cannot use Shader to RGB; plan EEVEE or engine shaders.
3. **Lines:** `scripts/outline_setup.py` (inverted hull, per-object width; works in any engine) or
   Line Art / Freestyle for render-time lines (`references/lines.md`).
4. **Motion:** `scripts/on_twos.py` for stepped timing; camera can stay on ones.
5. **Finishing:** halftone, grain, chromatic offset in compositing (`references/spiderverse-look.md`);
   pixel art via `scripts/pixel_render_preset.py`.
6. **Check** at final size and on a phone: lines must not shimmer, bands must not flicker.

## Style rules of thumb

| Element | Guideline |
|---|---|
| Cel bands | 2–3 bands (shadow, light, optional highlight); hard ramp, constant interpolation |
| Shadow colour | Hue-shifted (cooler, more saturated), not just darker |
| Outlines | Thicker on silhouettes, thinner inside; scale with distance or fix in screen space |
| Faces (anime) | Edit or transfer normals so face shadows are simple shapes |
| Timing | Characters on twos (12/s at 24 fps), fast action on ones, camera on ones |
| Pixel art | Render at 1/4–1/8 size, nearest upscale, orthographic, snap camera to pixel grid |
| Palette | Limited palette; value structure first |

## Common mistakes

- Smooth ramp → looks like bad realism, not toon.
- Default normals on faces → messy, blotchy shadows.
- Inverted hull without backface culling, or with negative scale → lines everywhere.
- Lines the same width at every distance → noisy at range.
- Everything on twos including camera → judder.
- Pixel art with a perspective camera or sub-pixel motion → swimming pixels.

## Handoffs

| Need | Skill |
|---|---|
| Character animation craft | `character-animation` |
| Lighting setup and colour management | `lighting-rendering-color` |
| Photoreal materials | `lookdev-materials` |
| Game engine budgets and shaders | `game-realtime-3d` |
| Motion design and social loops | `motion-design-3d` |

## Reference map

| File | Load when |
|---|---|
| `references/toon-shading.md` | Cel shading recipes in Blender, Unreal and Unity; face normals; rim light |
| `references/lines.md` | Inverted hull vs Line Art vs Freestyle vs post-process edges |
| `references/grease-pencil-v3.md` | Grease Pencil v3 workflow and version changes (dated) |
| `references/spiderverse-look.md` | Mixed timing, halftone, offset, smears, comic finishing |
| `references/pixel-and-lowpoly.md` | Pixel-art 3D and flat-shaded low-poly |
| `references/sources.md` | Sources |

## Scripts

| Script | Use |
|---|---|
| `scripts/toon_material.py` | Cel material: Diffuse → Shader to RGB → constant ramp (+ optional rim) |
| `scripts/outline_setup.py` | Inverted-hull outline (Solidify, flipped normals, culled black material) |
| `scripts/on_twos.py` | Stepped timing: Stepped F-modifier on all channels of chosen objects |
| `scripts/pixel_render_preset.py` | Low-res orthographic pixel-art render setup + camera pixel snap |
