# Demolition cars

**What it was:** multiplayer cars with crumpling bodies, detailed interiors, traffic and several worlds.

## What we learned
- A node-and-beam body shown with `EditableMesh` can give believable dents.
- Model what is behind a panel if the panel can come off.
- Describe every car in one data sheet. Physics, effects and moving parts all read it.
- A simulator that takes a plain table as its root can be benchmarked in Edit mode, without Play.
- Do not help a rolled car to stand up if realism is the goal. Losing mobility is part of the crash.
- Keep a named backup before each large change. It made reverting cheap.

## Mistakes we made
| Mistake | Result | Fix |
|---|---|---|
| Opened an editable mesh for every part | Memory budget ran out | Open one only when a part first bends; close it on repair |
| Called `ApplyMesh` with an unloaded mesh | About 190 ms freeze per part | Load the mesh first |
| Exported very thin meshes | Upload failed with "Unknown Error" | Merge pieces thinner than 0.03 stud |
| Assumed "Unknown Error" was always our file | Wasted time | Retry once; it can be temporary |
| Read camera movement from an `InputAction` on `MouseDelta` | Camera far too fast | It reports pixels per second; use `GetMouseDelta()` |
| Let every lamp cast shadows | The largest rendering cost we measured | Only the three nearest cast shadows |
| Let another machine simulate a body touching the car | The car stopped as if at a wall | Give that body to the driver's client |
| Added crime, weather and police to a car game | All of it was later removed | Protect the core idea |
