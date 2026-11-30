# OSSPH Open-Source Highlights

We pick one open-source project, write a Facebook post about it for the
Open Source Software Philippines (OSSPH) community, and take matching screenshots.

## Workflow

| Step | Skill | Output |
|------|-------|--------|
| 1. Pick a project (or get candidates) | `/highlight [owner/repo \| URL]` | `highlights/<YYYY-MM-DD>-<owner>-<repo>/notes.md` |
| 2. Write the post | `/fb-post` | `.../post.md` |
| 3. Take screenshots | `/screenshots` | `.../*.png` |

`/highlight` runs all three steps. Run `/fb-post` or `/screenshots` alone to redo one step.

## Layout

```
highlights/<YYYY-MM-DD>-<owner>-<repo>/
  notes.md        facts gathered about the project (source of truth for the post)
  post.md         the Facebook post, ready to paste
  github.png      repo page screenshot
  readme.png      README section screenshot
  website.png     project website screenshot (if it has one)
scripts/shoot.py  screenshot + standard OSSPH frame
assets/           OSSPH logo used in the frame
```

## Candidate sources

- `../awesome-pinoy-made/data.json`: curated Filipino-made projects
- GitHub search (`gh api search/repositories`): trending or useful international projects
- Projects the user names directly
- Skip any repo that already has a folder under `highlights/`

## Hard rules

- Every fact in the post (stars, license, language, maintainer, what it does)
  must come from `notes.md`, and every line in `notes.md` must come from the GitHub API, README, or website.
  Never invent numbers or features.
- Screenshots always go through `scripts/shoot.py` so every image has the same background.
- Never post to Facebook or create/push the GitHub remote without asking first.

## Rules and formats

### Projects
- A mix of Filipino-made projects and useful or trending international ones.
- Must be active: pushed to within the last 12 months, not archived, with a license approved by the Open Source Initiative (OSI).
- Record `filipino_made: yes/no` in `notes.md`.

### Post
- English, casual, friendly. 120–200 words.
- No emoji. Plain text only (Facebook doesn't render Markdown).
- Credit the maintainer by name and GitHub handle. Don't tag Facebook profiles.
- Hashtags: `#OSSPH #OpenSource`, plus `#PinoyMade` only if `filipino_made: yes`, plus 1–2 for the project's tech.
- No series numbering.

### Screenshots
- Portrait 1080×1350 (rendered at 2x), solid OSSPH blue `#0060A0`.
- Layout: project name and description on top, a browser window showing the page URL, and the white OSSPH logo at the bottom.
- Pages in light mode.
- Shots per highlight: `github.png` (repo page), `readme.png` (README section), `website.png` (homepage, if there is one).
