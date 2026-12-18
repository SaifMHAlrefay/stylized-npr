# Pixel-art 3D and low-poly

## Pixel art
Render at a small resolution (e.g. 320×180 or 480×270), upscale with nearest-neighbour (integer
factor). Orthographic camera; snap camera position to the pixel grid each frame
(`scripts/pixel_render_preset.py`). Disable anti-aliasing (filter size 0), limit palette (posterise
in compositing), toon shading with 2–3 bands, 1-pixel outlines.

## Low-poly flat shading
Flat shading, a small palette or gradient texture atlas (one material), vertex colours, strong
silhouettes, simple lighting with coloured ambient.
