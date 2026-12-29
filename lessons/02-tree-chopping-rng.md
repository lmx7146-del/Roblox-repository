# Tree chopping and RNG game

**What it was:** chop voxel trees, collect fruit with mutations, sell it, buy better axes.

## What we learned
- Build something from parts at run time when players must carve into it. A mesh trunk has no inside to show.
- Animate a falling tree on the clients, around a hinge.
- Describe content as text. Trees and fruits lived in plain text files that both Blender and the game could read, so one edit updated both.
- A seasonal event should start and end by date and remove itself.

## Mistakes we made
| Mistake | Result | Fix |
|---|---|---|
| Let server physics drop the tree | The crown cartwheeled | Client animation around a hinge |
| Generated tree variants with a generator | They felt the same | Hand-written shape for each tree |
| Packed the map tightly | It felt claustrophobic | Spread farms and stands 1.5 times wider |
| Over-decorated the event area | Cluttered | Small area, few props |
| Began a new map when the request was "better ambience" | Rejected work | Change lighting and sound, keep the layout |
