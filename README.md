# Daily GK
Daily current affairs with a dated archive, updated by GitHub Actions.

## Setup
1. Create a public repository on github.com (for example `daily-gk`).
2. Upload `index.html`, `update.py` and `README.md`.
3. Choose Add file > Create new file, name it `.github/workflows/daily.yml`, and paste in that file's contents.
4. Settings > Pages > Source: **GitHub Actions**.
5. Actions > Daily GK > Run workflow.

Your site: `https://YOUR-USERNAME.github.io/daily-gk/`

Change sources by editing `FEEDS` in `update.py`.
