# 1. How Claude learns your way of working

"Training Claude" here does **not** mean changing the model. Claude starts each session without remembering the last one. You teach it by giving it the right text at the right time.

| Layer | What goes in it | When it is read |
|---|---|---|
| `CLAUDE.md` | Rules that are always true for the project | Every session |
| Memory notes | Decisions, reasons, mistakes, current state | An index every session, details when needed |
| Skills | Step-by-step methods, such as "make an R6 animation" | When the task fits |
| Prompt | What you want now | Once |
| Tools | Studio and Blender connections, so it can look and test | During the task |

## The learning loop
1. Ask for one small, visible result.
2. Look at it in the game, from the player's camera.
3. Say what is wrong in concrete words.
4. Fix it.
5. Write the lesson down **with the reason**.
6. Start the next task with that note available.

Step 5 is the one people skip. Without it, the same mistake comes back in the next session.
