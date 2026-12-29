# R6 fighting game

**What it was:** a one-against-one fighting game with combos, grabs, parries and a career.

## What we learned
- Raw motion capture is made for flexible bodies. On rigid R6 limbs it gives splayed arms and weak hits.
- Use capture for the subtle things (guard sway, footwork) and pose the important things (strikes, falls, dodges) by hand.
- Exaggerate: a bigger wind-up, full extension, a clear hold on contact.
- Calculate hits from the real position of the fist or leg, not from a box in front of the player.
- Keep damage, reach, stamina and combos in one config module.

## Mistakes we made
| Mistake | Result | Fix |
|---|---|---|
| Used store animations, then plain mocap | Rejected twice | Hand-posed strikes made for R6 |
| Reviewed only still sheets | Problems appeared in motion | Always watch it in play |
| Kept old source files beside newer code in the place | Confusion about which is right | Write down which copy is the original |
