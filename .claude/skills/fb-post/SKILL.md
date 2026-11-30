---
name: fb-post
description: Write the Facebook post for an OSSPH open-source highlight from the project's notes.md. Use when the user says "/fb-post", "write the post", "redo the post", or asks to change the post's tone/length.
---

# Write the Facebook post

Input: the newest `highlights/*/` folder, or the one the user names. Read its `notes.md`.
No `notes.md`? Run step 2 of the `highlight` skill first.

## Rules

- Use only facts that are in `notes.md`. If a claim isn't there, leave it out.
- English, casual and friendly, like a dev telling friends about a cool find. No hype words ("revolutionary", "game-changer").
- 120–200 words, not counting URLs and hashtags.
- No emoji at all.
- Plain text only: Facebook does not render Markdown (no `**bold**`, no `#` headings, no `[link](url)`).
  Use "- " for feature lines.
- Put full URLs on their own lines.
- Credit the maintainer by name and GitHub handle. Don't tag Facebook profiles.
- Hashtags: `#OSSPH #OpenSource`, plus `#PinoyMade` only if `filipino_made: yes`, plus 1–2 for the project's tech (e.g. `#VueJS`).

## Structure

```
<hook: one line on the problem it solves or why it's cool>

<project name> by <maintainer name> (@<github handle>) is <what it does, 1-2 sentences>.

- <notable feature>
- <notable feature>
- <notable feature / who it's for>

<how to try it: one install command or "check out the demo">

<stars> stars · <language> · <license>

GitHub: <repo url>
Website: <homepage, if any>

<call to action: star it, try it, contribute>

<hashtags>
```

## Output

Write the post to `post.md` in the same folder as raw paste-ready text (no Markdown wrapper,
no front matter). Then print it to the user and list any facts you left out because they weren't verified.
