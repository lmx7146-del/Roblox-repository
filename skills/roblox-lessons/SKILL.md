---
name: roblox-lessons
description: Keeps a log of decisions, rejected ideas and mistakes for Roblox projects. Use before building or changing a gameplay system, model, animation, effect or interface, and after the user approves, rejects or corrects something.
---

# Roblox lessons

Notes live in `lessons/` in the project: one file per subject, plus `lessons/README.md` with one line per file. Create them with the first note.

## Before you build
1. Read `lessons/README.md`, if it exists. Open only the files that fit the task.
2. If the request repeats something rejected or broken before, say so in one sentence, with the reason. The user decides.
3. If one word could mean two things (map, retro, realistic, better), ask one question.

## After you build
Report three lists: **Tested** (and how: Edit, Play, two clients, phone), **Not tested**, **Try this**.
Never write "tested" for something checked only by reading the code.

## When the user approves, rejects or corrects something
Write a note with:
- **Decision** and date
- **Why**, in the user's words if possible
- **How to apply** it next time
- **Rejected**: what was tried and why it failed
- **State**: built, tested, approved (three separate facts)

Update the old note instead of adding one that contradicts it.

## Never write in a note
Passwords, keys, cookies or personal data. If the notes will be public, also leave out asset ids, unreleased titles and stories.
