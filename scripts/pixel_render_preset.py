#!/usr/bin/env python3
"""Pixel-art 3D preset: small render resolution, orthographic camera, no AA filter, and a
frame-change handler that snaps the camera to the pixel grid (stops pixel swimming).

In Blender:  ns = {}; exec(open(PATH).read(), ns)
             ns["pixel_render_preset"](width=320, height=180, ortho_scale=10, upscale=4)
Check:       python pixel_render_preset.py --selftest
"""
import sys

try:
    import bpy
except ImportError:
    bpy = None


def pixel_size(ortho_scale, width, height):
    """World units per pixel for an orthographic camera (ortho_scale spans the larger dimension)."""
    return ortho_scale / max(width, height)


def snap(v, unit):
    return round(v / unit) * unit


def _snap_handler(scene, *_):
    cam = scene.camera
    if not cam or cam.data.type != "ORTHO" or "pixel_unit" not in cam:
        return
    u = cam["pixel_unit"]
    base = cam.get("pixel_base")
    if base is None:
        return
    # snap in camera-local X/Y (screen plane)
    from mathutils import Vector
    rot = cam.matrix_world.to_quaternion()
    loc = Vector(base)
    local = rot.inverted() @ loc
    local.x, local.y = snap(local.x, u), snap(local.y, u)
    cam.location = rot @ local


def pixel_render_preset(width=320, height=180, ortho_scale=10.0, upscale=4, camera=None, snap_camera=True):
    if bpy is None:
        raise RuntimeError("run inside Blender")
    sc = bpy.context.scene
    r = sc.render
    r.resolution_x, r.resolution_y, r.resolution_percentage = width, height, 100
    r.filter_size = 0.0
    cam = bpy.data.objects[camera] if camera else sc.camera
    cam.data.type = "ORTHO"
    cam.data.ortho_scale = ortho_scale
    unit = pixel_size(ortho_scale, width, height)
    if snap_camera:
        cam["pixel_unit"] = unit
        cam["pixel_base"] = list(cam.location)
        hs = bpy.app.handlers.frame_change_pre
        for h in [h for h in hs if getattr(h, "__name__", "") == "_snap_handler"]:
            hs.remove(h)
        hs.append(_snap_handler)
    return {"resolution": [width, height], "world_units_per_pixel": round(unit, 5),
            "upscale_tip": f"ffmpeg -i in_%04d.png -vf scale=iw*{upscale}:ih*{upscale}:flags=neighbor out.mp4",
            "note": "Animate the camera via its 'pixel_base' property or parent it; the handler snaps per frame."}


def selftest():
    assert abs(pixel_size(10, 320, 180) - 0.03125) < 1e-9 and snap(0.05, 0.03125) == 0.0625
    if bpy is None:
        print("selftest ok (pure checks; Blender checks skipped)")
        return
    bpy.ops.wm.read_factory_settings(use_empty=False)
    sc = bpy.context.scene
    r = pixel_render_preset(320, 180, 10)
    cam = sc.camera
    assert cam.data.type == "ORTHO" and sc.render.resolution_x == 320 and sc.render.filter_size == 0
    cam["pixel_base"] = [0.01, 0.0, 10.0]
    cam.rotation_euler = (0, 0, 0)
    bpy.context.view_layer.update()
    sc.frame_set(2)
    assert abs(cam.location.x - 0.0) < 1e-6 and abs(cam.location.z - 10.0) < 1e-6, tuple(cam.location)
    print(f"selftest ok: 320x180 ortho, {r['world_units_per_pixel']} m/px, camera snapped to grid — blender ok")


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        selftest()
