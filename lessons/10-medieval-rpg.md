# Medieval RPG

**What it was:** a third-person open-world RPG with sword, bow, magic, inventory and a large cave.

## What we learned
- Make armour as closed shells, one per R6 part, and hide the limb underneath.
- Weight comes from the carry pose as much as from the swing. A heavy sword points down while its owner walks.
- Legs must hang from the hips. A calm rhythm with a little foot sliding looked better than perfect foot locking with hurried steps.
- Keep collision and appearance separate. Terrain behind a rock mesh can do the collision.
- Metal looks like plastic when it has nothing good to reflect. Check the sky and the lighting before the texture.

## Mistakes we made
| Mistake | Result | Fix |
|---|---|---|
| Read `SurfaceAppearance.ColorMap` in a game script | Loading screen stuck at 90% | Works only in Edit or plugins; do not preload that way |
| Believed Edit-mode tests covered it | Missing permissions went unseen | Run once in Play |
| Judged terrain right after a camera jump | It was still coarse | Wait about six seconds |
| Left test copies connected to `RunService` | Console spam | Disconnect and delete previews |
| Placed chests inside rocks | Unreachable | Raycast around every placed object |
| Built many systems without playing them | A long list of unknowns | Hand over small pieces with a test list |
