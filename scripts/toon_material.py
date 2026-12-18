#!/usr/bin/env python3
"""Cel/toon material for EEVEE: Diffuse BSDF -> Shader to RGB -> constant ColorRamp -> Emission,
plus an optional fresnel rim band. Bands are (position, RGB) pairs, dark to light.

In Blender:  ns = {}; exec(open(PATH).read(), ns)
             ns["toon_material"]("Toon_Red", base=(0.8, 0.1, 0.1), bands=3, rim=0.15, objects=["Suzanne"])
Check:       python toon_material.py --selftest
"""
import colorsys
import sys

try:
    import bpy
except ImportError:
    bpy = None


def band_colours(base, bands=3, shadow_hue_shift=-0.04, shadow_sat=1.15):
    """Return [(pos, (r,g,b))]: shadow hue-shifted and more saturated, light = base, highlight lighter."""
    h, s, v = colorsys.rgb_to_hsv(*base)
    shadow = colorsys.hsv_to_rgb((h + shadow_hue_shift) % 1, min(1, s * shadow_sat), v * 0.45)
    out = [(0.0, shadow), (0.45, tuple(base))]
    if bands >= 3:
        out.append((0.85, colorsys.hsv_to_rgb(h, s * 0.7, min(1, v * 1.25))))
    return out


def toon_material(name, base=(0.8, 0.8, 0.8), bands=3, rim=0.0, objects=()):
    if bpy is None:
        raise RuntimeError("run inside Blender")
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    N, L = nt.nodes, nt.links
    out = N.new("ShaderNodeOutputMaterial")
    diff = N.new("ShaderNodeBsdfDiffuse")
    s2r = N.new("ShaderNodeShaderToRGB")
    ramp = N.new("ShaderNodeValToRGB")
    ramp.color_ramp.interpolation = "CONSTANT"
    els = ramp.color_ramp.elements
    cols = band_colours(base, bands)
    while len(els) < len(cols):
        els.new(0.5)
    for el, (pos, c) in zip(els, cols):
        el.position, el.color = pos, (*c, 1)
    emit = N.new("ShaderNodeEmission")
    L.new(diff.outputs[0], s2r.inputs[0])
    L.new(s2r.outputs["Color"], ramp.inputs["Fac"])
    col_out = ramp.outputs["Color"]
    if rim > 0:
        lw = N.new("ShaderNodeLayerWeight")
        lw.inputs["Blend"].default_value = 0.3
        rr = N.new("ShaderNodeValToRGB")
        rr.color_ramp.interpolation = "CONSTANT"
        rr.color_ramp.elements[0].color = (0, 0, 0, 1)
        rr.color_ramp.elements[1].position = 1 - rim
        mix = N.new("ShaderNodeMix")
        mix.data_type, mix.blend_type = "RGBA", "ADD"
        mix.inputs["Factor"].default_value = 1.0
        L.new(lw.outputs["Facing"], rr.inputs["Fac"])
        L.new(col_out, mix.inputs["A"])
        L.new(rr.outputs["Color"], mix.inputs["B"])
        col_out = mix.outputs["Result"]
    L.new(col_out, emit.inputs["Color"])
    L.new(emit.outputs[0], out.inputs["Surface"])
    for n in objects:
        ob = bpy.data.objects[n]
        if ob.data.materials:
            ob.data.materials[0] = m
        else:
            ob.data.materials.append(m)
    return {"material": m.name, "bands": [round(p, 2) for p, _ in cols], "engine_note": "Shader to RGB works in EEVEE only"}


def selftest():
    b = band_colours((0.8, 0.1, 0.1))
    assert len(b) == 3 and sum(b[0][1]) < sum(b[1][1]) < sum(b[2][1])
    if bpy is None:
        print("selftest ok (pure checks; Blender checks skipped)")
        return
    bpy.ops.wm.read_factory_settings(use_empty=False)
    r = toon_material("T", (0.2, 0.4, 0.9), 3, rim=0.2, objects=["Cube"])
    nt = bpy.data.materials["T"].node_tree
    assert any(n.bl_idname == "ShaderNodeShaderToRGB" for n in nt.nodes)
    assert all(n.color_ramp.interpolation == "CONSTANT" for n in nt.nodes if n.bl_idname == "ShaderNodeValToRGB")
    assert bpy.data.objects["Cube"].active_material.name == "T"
    print(f"selftest ok: 3-band toon + rim, constant ramps, assigned — blender ok")


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        selftest()
