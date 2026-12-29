# Team strategy shooter

**What it was:** a small-team shooter with a film-like introduction and one signature weapon.

## What we learned
- When the user names a reference, match it closely first. Add ideas later.
- Write a cutscene as a pure function of time. You can then scrub to any second in Edit mode.
- Cut to the music. Choose the track first and put the strongest shot on the strongest beat.
- Always offer a skip.
- The server must validate shots and ammunition.

## Mistakes we made
| Mistake | Result | Fix |
|---|---|---|
| Invented roles and a night scene that nobody asked for | Rejected | Follow the reference |
| Hid a `CanvasGroup` with transparency only | It was still drawn | Set `Visible = false` |
| Tuned sun rays in Edit | Far stronger in Play | Tune them in Play |
| Tested with one player and dummies | Two real clients remain untested | Say so, then schedule that test |
