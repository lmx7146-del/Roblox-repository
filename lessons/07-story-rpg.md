# Story RPG

**What it was:** a comic-style story RPG with dialogue, cutscenes and expressive combat.

## What we learned
- Few-frame, stepped animation can look deliberate and good. It needs strong poses, not more frames.
- "Retro" meant better and more detailed while keeping the classic look. It did not mean flat or plain. Ask what a style word means.
- One interface language everywhere (comic boxes, bursts, ink) beats several good but unrelated styles.
- Even out sound volume by measuring peaks. Do not guess.
- Always check run and attack poses from the player's camera.

## Mistakes we made
| Mistake | Result | Fix |
|---|---|---|
| Built explosions from spheres | "Too circular" | Jagged flat shapes mixed with angular 3D blocks |
| Tried pixel-art effects | Rejected | Went back to the comic drawings |
| Added smears and clouds to running | Rejected | One simple dust effect |
| Removed shadows for a retro look | Rejected | Shadows, warm sun, soft bloom |
| Hand-made a detailed classic character | Rejected | A plain recoloured R6 rig |
| Used `Path2D` for rotating outlines | It ignored `Rotation` and `UIScale` | Use other shapes for outlines |
