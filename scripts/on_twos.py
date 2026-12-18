#!/usr/bin/env python3
"""Stepped timing: add a Stepped Interpolation F-modifier (step N frames) to every F-curve of the
given objects (Blender 4.4+/5.x slotted actions), or remove it. Leave the camera on ones.

In Blender:  ns = {}; exec(open(PATH).read(), ns); ns["on_twos"](["Armature"], step=2)
             ns["on_twos"](["Armature"], remove=True)
Check:       python on_twos.py --selftest
"""
import sys

try:
    import bpy
except ImportError:
    bpy = None


def stepped_frame(f, step, offset=0):
    """Frame whose pose is shown at frame f when stepping by `step` (pure, for checks)."""
    return offset + ((f - offset) // step) * step


def _fcurves(ob):
    ad = ob.animation_data
    if not ad or not ad.action:
        return []
    act = ad.action
    if hasattr(act, "layers") and act.layers:
        out = []
        for layer in act.layers:
            for strip in layer.strips:
                cb = strip.channelbag(ad.action_slot)
                if cb:
                    out.extend(cb.fcurves)
        return out
    return list(getattr(act, "fcurves", []))


def on_twos(objects, step=2, offset=0, remove=False):
    if bpy is None:
        raise RuntimeError("run inside Blender")
    n = 0
    for name in objects:
        ob = bpy.data.objects[name]
        if ob.type == "CAMERA":
            continue
        for fc in _fcurves(ob):
            for m in [m for m in fc.modifiers if m.type == "STEPPED"]:
                fc.modifiers.remove(m)
            if not remove:
                m = fc.modifiers.new("STEPPED")
                m.frame_step, m.frame_offset = step, offset
            n += 1
    return {"fcurves": n, "step": None if remove else step}


def selftest():
    assert [stepped_frame(f, 2) for f in range(5)] == [0, 0, 2, 2, 4]
    if bpy is None:
        print("selftest ok (pure checks; Blender checks skipped)")
        return
    bpy.ops.wm.read_factory_settings(use_empty=False)
    sc = bpy.context.scene
    cube = bpy.data.objects["Cube"]
    cube.location.x = 0; cube.keyframe_insert("location", index=0, frame=1)
    cube.location.x = 10; cube.keyframe_insert("location", index=0, frame=11)
    sc.frame_set(2); smooth = cube.location.x
    r = on_twos(["Cube", "Camera"], step=2, offset=1)
    sc.frame_set(2); stepped = cube.location.x
    sc.frame_set(3); s3 = cube.location.x
    assert r["fcurves"] == 1 and smooth > 0 and stepped == 0 and s3 > 0
    on_twos(["Cube"], remove=True); sc.frame_set(2)
    assert abs(cube.location.x - smooth) < 1e-6
    print("selftest ok: frame 2 holds frame 1's pose on twos; removal restores — blender ok")


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        selftest()
