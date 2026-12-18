#!/usr/bin/env python3
"""Inverted-hull outlines: Solidify modifier (flipped normals, offset outward, material offset)
plus a backface-culled black emission material. Thickness is a fraction of each object's size.

In Blender:  ns = {}; exec(open(PATH).read(), ns); ns["outline_setup"](["Suzanne"], frac=0.01, colour=(0,0,0))
Check:       python outline_setup.py --selftest
"""
import sys

try:
    import bpy
except ImportError:
    bpy = None


def thickness_for(dims, frac=0.01, lo=0.002, hi=0.2):
    return max(lo, min(hi, max(dims) * frac))


def _outline_mat(colour):
    name = "NPR_Outline_%02x%02x%02x" % tuple(int(c * 255) for c in colour)
    m = bpy.data.materials.get(name)
    if m:
        return m
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    m.use_backface_culling = True
    nt = m.node_tree
    nt.nodes.clear()
    e = nt.nodes.new("ShaderNodeEmission")
    e.inputs["Color"].default_value = (*colour, 1)
    o = nt.nodes.new("ShaderNodeOutputMaterial")
    nt.links.new(e.outputs[0], o.inputs["Surface"])
    try:
        m.use_backface_culling_shadow = True
    except AttributeError:
        pass
    return m


def outline_setup(objects, frac=0.01, colour=(0.0, 0.0, 0.0)):
    if bpy is None:
        raise RuntimeError("run inside Blender")
    bpy.context.view_layer.update()
    mat = _outline_mat(colour)
    done = []
    for n in objects:
        ob = bpy.data.objects[n]
        if ob.type != "MESH":
            continue
        if any(m.name == "NPR_Outline" for m in ob.modifiers):
            continue
        if any(s < 0 for s in ob.scale):
            raise ValueError(f"{n}: negative scale flips the hull — apply scale first")
        if not ob.data.materials:
            ob.data.materials.append(bpy.data.materials.new(f"{n}_base"))
        ob.data.materials.append(mat)
        mod = ob.modifiers.new("NPR_Outline", "SOLIDIFY")
        mod.thickness = thickness_for(ob.dimensions, frac)
        mod.offset = 1.0
        mod.use_flip_normals = True
        mod.use_rim = False
        mod.material_offset = len(ob.data.materials) - 1
        done.append({"object": n, "thickness": round(mod.thickness, 4)})
    return {"outlined": done, "material": mat.name}


def selftest():
    assert thickness_for((2, 2, 2)) == 0.02 and thickness_for((0.01, 0.01, 0.01)) == 0.002
    if bpy is None:
        print("selftest ok (pure checks; Blender checks skipped)")
        return
    bpy.ops.wm.read_factory_settings(use_empty=False)
    r = outline_setup(["Cube"], frac=0.02)
    cube = bpy.data.objects["Cube"]
    mod = cube.modifiers["NPR_Outline"]
    assert mod.use_flip_normals and mod.material_offset == 1 and abs(mod.thickness - 0.04) < 1e-6
    assert cube.data.materials[1].use_backface_culling
    dg = bpy.context.evaluated_depsgraph_get()
    assert len(cube.evaluated_get(dg).data.polygons) == 12
    outline_setup(["Cube"])  # idempotent
    assert len(cube.modifiers) == 1
    print("selftest ok: hull added (12 faces evaluated), culled outline material, idempotent — blender ok")


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        selftest()
