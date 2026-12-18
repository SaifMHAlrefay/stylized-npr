# Toon shading

## Blender (EEVEE)
Diffuse BSDF (or Principled) → **Shader to RGB** → ColorRamp (Constant) → Emission or straight to
output. Shader to RGB only works in EEVEE; Cycles needs a different approach (light-path tricks or
a baked look). Add a second ramp from Layer Weight (Facing) for rim light; mix with Add.
Blender 5.1+ **Raycast** node: screen-space tricks such as contact lines, X-ray and decals.

## Faces and anime
- Transfer normals from a sphere/ellipsoid onto the face (Data Transfer modifier) for clean shadows.
- Hair: specular "angel ring" as a texture or a thin ramp band; shadows painted, not lit.
- Use one key light direction per shot; fake the rest.

## Unreal / Unity
Post-process material or custom lighting model that quantises N·L; Unity URP Shader Graph custom
lighting. Keep shadow colour a hue-shifted tint.

## Checks
Bands stable when animating (no flicker at band edges — widen ramp positions or smooth normals).
