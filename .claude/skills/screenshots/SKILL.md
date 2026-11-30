---
name: screenshots
description: Take framed screenshots (repo page, README, website) of a highlighted project in the standard OSSPH frame. Use when the user says "/screenshots", "take screenshots", "redo the screenshots", or wants a different page captured.
---

# Screenshots

Input: the newest `highlights/*/` folder, or the one the user names. Get the repo URL, name,
description, and homepage from `notes.md`.

Always use `scripts/shoot.py` so every image gets the standard frame (OSSPH blue, title, browser bar, logo).
Never take raw screenshots with other tools.

```bash
D=highlights/<folder>
T=(--title "<project name>" --subtitle "<one-line description>")
python3 scripts/shoot.py https://github.com/<owner>/<repo> $D/github.png "${T[@]}"
python3 scripts/shoot.py https://github.com/<owner>/<repo> $D/readme.png "${T[@]}" --selector article.markdown-body
python3 scripts/shoot.py <homepage> $D/website.png "${T[@]}"     # only if a homepage exists
```

The three commands are independent, so run them in parallel (`&` ... `wait`).

Keep the subtitle short. It's clamped to 2 lines; rewrite a long repo description into a short tagline (facts only).

| Flag | Meaning |
|------|---------|
| `--title` / `--subtitle` | caption above the browser window |
| `--selector CSS` | scroll this element near the top before capturing (e.g. a README heading, a demo section) |
| `--viewport WxH` | browser size used to load the page (default 1280x1600; the frame crops the bottom) |
| `--dark` | load the page in dark mode (off by default, per CLAUDE.md) |
| `--bg`, `--canvas` | frame color/size. Don't change: these are set by CLAUDE.md |

## Check

Read every PNG you produced and verify that:
- the page actually loaded (no login wall, cookie banner covering content, blank page, or 404)
- the project name is visible and the README shot starts at real content (not just badges)

If a check fails, retry with a different `--selector` (e.g. `article.markdown-body h2`) or `--viewport`,
or tell the user. Don't hand over a broken image.
