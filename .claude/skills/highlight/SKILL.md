---
name: highlight
description: End-to-end OSSPH open-source highlight - pick a project, gather facts, write the Facebook post, take screenshots. Use when the user says "/highlight", "highlight <repo>", "let's feature a project", or "suggest a project to highlight".
---

# Highlight a project

Argument: `owner/repo`, a GitHub URL, or nothing.

## 1. Pick

- **Argument given**: use it.
- **No argument**: build a mixed list of candidates:
  - 2–3 Filipino-made projects from `../awesome-pinoy-made/data.json`
  - 2–3 international projects that are trending or genuinely useful, e.g.
    `gh api -X GET search/repositories -f q='stars:>1000 pushed:>YYYY-MM-DD' -f sort=stars -f per_page=30`
    (date = 90 days ago; vary the query with `topic:`/`language:` to avoid always showing the same giants)

  Drop repos that already have a folder under `highlights/`. Check each with `gh api repos/<owner>/<repo>`
  and apply the eligibility rules in CLAUDE.md (active in the last 12 months, not archived, OSI-approved license).
  Show the candidates (name, Filipino-made yes/no, one-line description, stars, last push) and let the user choose.

## 2. Gather facts → `notes.md`

Create `highlights/<YYYY-MM-DD>-<owner>-<repo>/notes.md` (today's date) with only verified facts:

```bash
gh api repos/<owner>/<repo> --jq '{name,full_name,description,homepage,stargazers_count,forks_count,language,license:.license.spdx_id,topics,created_at,pushed_at,archived,owner:.owner.login}'
gh api repos/<owner>/<repo>/readme --jq .content | base64 -d
gh api repos/<owner>/<repo>/contributors --jq '.[:5][] | .login'
gh api users/<owner> --jq '{name,login,blog,twitter_username,type}'
gh api repos/<owner>/<repo>/releases/latest --jq '{tag_name,published_at}'   # may 404, fine
```

If `homepage` is set, fetch it and note what the site says the project does.

If the project is published as a package, record its usage too (with the date range):
`curl -s https://api.npmjs.org/downloads/point/last-month/<package>` for npm, or the equivalent for PyPI, crates.io, etc.

Decide `filipino_made: yes/no` from the source list, or from the owner's profile (location, bio). If unclear, ask the user.

`notes.md` sections: **Basics** (stats, license, language, links, `filipino_made`), **What it does**,
**Who made it**, **Notable features** (from README), **How to try it** (install/usage snippet), **Sources** (URLs used).

## 3. Post

Follow the `fb-post` skill.

## 4. Screenshots

Follow the `screenshots` skill.

## 5. Report

List the output folder path, paste the post text, and show the screenshots (Read the PNGs).
