# Scripts

| File | Use |
|---|---|
| `luau/Spring.luau` | Smooth sway, recoil and interface motion |
| `luau/WeightedRoll.luau` | Random choice by weight, and the odds to show players |
| `luau/RateLimiter.luau` | Limits how often a player may use a remote |
| `luau/tests.luau` | Checks for the three modules |
| `blender/lowpoly.py` | Low-poly shapes, mesh checks and review renders |
| `blender/export_check.py` | Exports GLB files, reimports them and compares |
| `tools/check_private.py` | Finds ids, paths, emails and keys before you publish |

To run the Luau tests, put the four files as ModuleScripts in one folder and `require` the one called `tests`.

```
blender -b --factory-startup --python scripts/blender/export_check.py -- Model.blend
python scripts/tools/check_private.py .
```
