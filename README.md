# Stylised and NPR 3D

**Toon and cel shading, outlines, Grease Pencil v3, anime and comic finishing, animation on twos and pixel-art 3D, with tested Blender set-up scripts.**

A [Claude Agent Skill](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview)
(Stylised 3D). Built from current primary sources — standards bodies, official documentation,
peer-reviewed research and recognised practitioners — and checked in December 2026.
Time-sensitive facts are dated inside the files; re-verify anything you rely on.

Scripts tested against Blender 5.2 LTS (EEVEE render checked). Grease Pencil notes dated December 2026.

## What's inside

```
stylized-npr/
├── SKILL.md        # when to use it, method, rules (loaded first)
├── scripts/        # small standard-library Python calculators (run with --help)
└── references/     # detailed reference files, loaded only when needed
```

| File | Contents |
|---|---|
| `references/grease-pencil-v3.md` | Grease Pencil v3 (checked December 2026) |
| `references/lines.md` | Outlines |
| `references/pixel-and-lowpoly.md` | Pixel-art 3D and low-poly |
| `references/sources.md` | Sources |
| `references/spiderverse-look.md` | Comic and Spider-Verse-style finishing |
| `references/toon-shading.md` | Toon shading |

| Script | What it does |
|---|---|
| `scripts/on_twos.py` | Stepped timing: add a Stepped Interpolation F-modifier (step N frames) to every F-curve of the |
| `scripts/outline_setup.py` | Inverted-hull outlines: Solidify modifier (flipped normals, offset outward, material offset) |
| `scripts/pixel_render_preset.py` | Pixel-art 3D preset: small render resolution, orthographic camera, no AA filter, and a |
| `scripts/toon_material.py` | Cel/toon material for EEVEE: Diffuse BSDF -> Shader to RGB -> constant ColorRamp -> Emission, |

Every script uses only the Python standard library, makes no network calls and has a `--selftest` flag.

## Install

**Claude Code (all projects)**
```bash
git clone https://github.com/SaifMHAlrefay/stylized-npr ~/.claude/skills/stylized-npr
```

**Claude Code (one project)**
```bash
git clone https://github.com/SaifMHAlrefay/stylized-npr .claude/skills/stylized-npr
```

**Claude.ai / Claude desktop app**: download [`dist/stylized-npr.skill`](dist/stylized-npr.skill) (a ready-made
skill package) and upload it under Settings → Capabilities → Skills (the exact menu may change).

## Example prompts

> Give this character a three-band cel look with outlines.

> Put the character on twos but keep the camera on ones.

> Set up a pixel-art render that doesn't swim.

> How do I get a Spider-Verse style finish?

## Sources

Every claim traces to `references/sources.md`. Corrections and updates are welcome via issues
or pull requests.

## License

MIT © 2026 Saif Alrefay
