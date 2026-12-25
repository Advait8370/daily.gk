# Daily GK

Daily current affairs for UPSC and Kerala PSC revision.

**Live site:** https://daily-gk-8370.vercel.app/

## Features
- News from Kerala, India and the world, with Economy, Science, Environment and Sports
- "On this day" history and a dated archive
- Search, saved stories and revision progress
- PDF download
- 30-question quiz

## How it works
1. GitHub Actions runs `update.py` every day at about 5:47 am IST.
2. The news is saved in `data/` and committed to this repository.
3. Vercel redeploys the site from the new commit.

## Files
| File | Purpose |
|---|---|
| `index.html` | Main site |
| `quiz.html` | Quiz page |
| `update.py` | Collects the news |
| `.github/workflows/daily.yml` | Daily schedule |
| `data/` | News archive |

## Update manually
Open **Actions**, choose **Daily GK**, then click **Run workflow**.

## Run locally
```bash
python update.py
python -m http.server 8000
```
Open http://localhost:8000.

## Sources
The Hindu, BBC and UN News feeds, and Wikipedia's "On this day". Headlines link to the original publishers. Verify important facts with official sources.

## Author
Advait S. Blog: [Beyond The Horizon](https://beyondthehorizon-8370.blogspot.com/)
