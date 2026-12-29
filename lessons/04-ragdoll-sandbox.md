# Ragdoll sandbox

**What it was:** a first-person sandbox with active ragdolls, tools, machines and upgrades.

## What we learned
- Keep the player simple. An animated Humanoid player and physics-driven dummies were more controllable than physics for everybody.
- A real view model (arms and held tool) matters more in first person than the outside body.
- Check the content policy before building. Realistic extreme gore can stop a game from being published, however good it is.

## Mistakes to avoid
- Do not trust injected mouse input alone. In our setup its vertical position was offset from the screenshot, so also test with a real mouse.
- Do not assume Studio can call a server on localhost through HttpService. It could not in our setup.
- Do not use newer emoji as icons. Many were drawn as a placeholder. Draw your own icons.
