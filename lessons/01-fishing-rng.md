# Fishing and RNG game

**What it was:** a fishing game with rare catches, voxel models, outlines and reveal cinematics.

## What we learned
- Decide the art direction first and write it down. "Voxel, outlined, colourful" gave every later model the same target.
- Mixed cube sizes look better than one uniform size. Fish worked as a low-poly base with voxel detail on top.
- Scale the reveal with rarity. If a common catch gets a big show, a rare one has nothing left to add.

## Mistakes to avoid
- Do not start modelling from a genre name alone. Ask what style, how much detail and how much colour.
- Do not let one client script grow to hold the whole game. Our fishing client passed 60 KB, which makes every later edit slower and riskier.
