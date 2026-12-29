# Co-op survival on a train

**What it was:** co-op survival across several biomes, with crafting, bosses, a lobby and a separate match place.

## What we learned
- Shared modelling kits pay off. One helper file per family (creatures, plants, shops) kept over a hundred models consistent.
- Export with an automatic check: write the GLB, import it again, and compare names, sizes, positions and colours.
- Put wheels, doors and limbs in separate objects with their origin on the joint.
- Lobby and match should be two places of one experience. Send each party to a reserved server.
- Give teleports a retry limit and a way back to the lobby.
- Do not announce a surprise in the interface.
- When the random items are earned in play, still show the odds.

## Mistakes we made
| Mistake | Result | Fix |
|---|---|---|
| Too many drops | The game was too easy | Lower drop chance, at least one item guaranteed |
| Repeated bone names in a rig | Broken tails | Unique bone names |
| Some faces were inside out | Holes in the mesh | Recalculate normals; check before upload |
| Dead bodies faded | It removed a reason to use another system | Keep them, with a limit on count and distance |
| Kept two copies of shared code in two places | Easy to forget one | Record which modules are shared and copy both |
