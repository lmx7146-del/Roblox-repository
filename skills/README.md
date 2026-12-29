# Skills

Our own skills for Claude Code.

| Skill | Use | State |
|---|---|---|
| [roblox-lessons](roblox-lessons/SKILL.md) | Remembers decisions, rejected ideas and mistakes, and separates tested from untested work | Tested in two cases, see below |

To install one, copy its folder into `.claude/skills/` in your project, or into `~/.claude/skills/` for all your projects. Then start a new session.

## Tests of roblox-lessons (2026-12-29)

Two separate Claude agents were told to read the skill and follow it, each in a small test project.

| Case | Result |
|---|---|
| The user asks for an effect that the notes say was rejected | Warned with the date and the reason, then built it because the user had asked for it by name |
| The user rejects an effect | Wrote a note with the date, the reason, and separate built, tested and approved states |

Not tested: whether Claude loads the skill by itself, long projects with many notes, and other models.
