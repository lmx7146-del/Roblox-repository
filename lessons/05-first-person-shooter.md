# First-person shooter

**What it was:** view models, knife, pistol, fists and takedowns, later with a full skinned soldier body.

## What we learned
- Study timing in reference footage (draw, reload, recoil, recovery), then make original models and poses.
- Write separate tracks for a hit and a miss. A punch that stops on a body moves differently from one that passes through.
- Attach the magazine, slide or blade to the hand while it moves them. Viewers notice when a part only roughly follows.
- Put the player's own body slightly behind the camera, or the camera looks into the open neck.

## Mistakes we made
| Mistake | Result | Fix |
|---|---|---|
| Used IKControl for the held-weapon pose while walking | Jitter | A fixed pose on welded arms |
| Left `Humanoid.AutoRotate` on during a driven camera | Body spun for other players | Turn it off for that time |
| Ground rays hit non-colliding parts | Feet planted in the air | `RespectCanCollide = true` |
| Expected the GLB import to create bones | Skinned meshes had none | Create `Bone` instances from the mesh's bone data |
| Exported vertex colours in linear space | Wrong colours | Export them without linear conversion |
