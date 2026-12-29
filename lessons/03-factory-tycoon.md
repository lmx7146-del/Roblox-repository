# Factory tycoon

**What it was:** an abandoned factory that grows zone by zone, with workers, upgrades, rebirth, passes and saves.

## What we learned
- Visible growth is the reward. Start ruined and let each purchase change the building.
- Unlock purchases step by step. Showing every button at once removes the sense of progress.
- Keep all prices and effects in one config module.
- Separate player upgrades from building upgrades in the interface.
- Save progress before selling anything, so paid money is never lost.
- Read prices from the platform. A hard-coded Robux price goes out of date.
- Never remove a sold product from the product table. A late receipt may still need it.

## Mistakes we made
| Mistake | Result | Fix |
|---|---|---|
| Items popped from one machine to the next | The user had to ask three times | Move the item visibly through every step |
| Used voxel people as workers | Rejected | Real Roblox rigs with clothing |
| Scenery used a different stud style | It looked foreign | Same stud look at a larger tile size for distance |
