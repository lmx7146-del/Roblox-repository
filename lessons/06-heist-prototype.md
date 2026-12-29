# Heist prototype

**What it was:** rob places, load a van, escape and sell the loot. The project was dropped in favour of another idea.

## What we learned
- A loop needs a clear next place. A small "where to go now" marker did more than instructions.
- Store the state of the day in replicated attributes, so every screen reads the same truth.
- Physical loot that is carried and thrown is more fun than a counter.
- Vehicle springs can be tuned in Edit mode with a mock rigid body and real raycasts.

## Mistakes we made
| Mistake | Result | Fix |
|---|---|---|
| Server and client both simulated the van during an ownership change | It flew away | One simulator at a time; anchor an empty van |
| Relied on the order of prompt events | Actions were cancelled | `PromptButtonHoldEnded` arrives just before `Triggered` |
| Rotated an anchored root part every frame | Drawn the wrong way round | Slide the root, rotate the hips |
| Kept adding systems before the loop was proven | Much of the work was dropped | Prove one round first, then add |
