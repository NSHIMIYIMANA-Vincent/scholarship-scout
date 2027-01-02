# Scholarship Scout

A Python data pipeline that gathers scholarship/fellowship opportunities, cleans and filters them for Africa-eligible data/AI/quantitative applicants, saves CSV outputs, creates a report, and emails the five closest deadlines.

## Pipeline
Collect → Clean/enrich → Filter → Save CSV/JSON/report → Email.

## Project structure
```text
scholarship-scout/
├── notebooks/                 # step-by-step Jupyter notebooks
├── src/                       # reusable Python modules
├── outputs/                   # generated files (not committed)
├── website/                   # static project website
├── .github/workflows/         # scheduled GitHub Actions workflow
├── run_pipeline.py
├── requirements.txt
├── .env.example
└── README.md
```

## 1. Run locally in VS Codium
1. Install Python 3.11+ and VS Codium.
2. Open this folder in VS Codium.
3. Open Terminal → New Terminal.
4. Create an environment:
   - Windows: `py -m venv .venv` then `.venv\\Scripts\\activate`
   - Linux/macOS: `python3 -m venv .venv` then `source .venv/bin/activate`
5. Install packages: `python -m pip install -r requirements.txt`
6. Copy `.env.example` to `.env` and edit settings.
7. Start notebooks: `jupyter lab` or open a notebook in VS Codium and select the `.venv` kernel.
8. Run notebooks in order: 01_collect, 02_clean, 03_filter, 04_save_report, 05_email.
9. Run the complete pipeline: `python run_pipeline.py`

## 2. Data source and responsible collection
The default source is the public WordPress posts endpoint configured in `.env`. WordPress sites may expose posts through `/wp-json/wp/v2/posts`; confirm that the chosen source actually exposes it before relying on it. Read the site's `robots.txt` and terms of use, use a descriptive User-Agent, and keep request delays. The WordPress API supports pagination; see https://developer.wordpress.org/rest-api/reference/posts/.

The current collector stores the post title, body, date and link. Provider, type, level, eligibility, field, funding and deadline are extracted heuristically. **These fields are not guaranteed to be correct. Open the original opportunity page and verify them before applying or distributing.** The filter deliberately excludes unknown deadlines and opportunities without detected Africa eligibility; adjust only after checking examples manually.

## 3. Gmail setup
1. Enable 2-Step Verification on your Google account.
2. Create a Google App Password from Google Account → Security → App passwords (if the option is available).
3. Put the 16-character app password in `.env`, not your normal password.
4. Set `EMAIL_ENABLED=true` and add recipient email addresses.
5. Run `python run_pipeline.py` and check the recipient inbox.

Never commit `.env`. For GitHub Actions, add repository secrets named `EMAIL_SENDER`, `EMAIL_PASSWORD`, and `EMAIL_RECIPIENTS`.

## 4. GitHub upload
Create an empty GitHub repository named `scholarship-scout`. In the VS Codium terminal:
```bash
git init
git add .
git commit -m "Build Scholarship Scout pipeline"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/scholarship-scout.git
git push -u origin main
```
Replace `YOUR-USERNAME` with your GitHub username. Never push `.env`.

## 5. Automatic runs
The included GitHub Actions workflow runs Monday and Thursday at 06:00 UTC. Add the three email secrets under GitHub repository Settings → Secrets and variables → Actions. GitHub scheduled workflows use UTC and may start later than the exact minute. You can also run it manually from Actions → Run workflow.

## 6. Publish the website
The `website/` folder is a static GitHub Pages site. The included `.github/workflows/pages.yml` deploys the `website/` folder with GitHub Actions. In GitHub, open Settings → Pages and set the source to GitHub Actions. Push to `main`; then open the Pages deployment in Actions. Replace `YOUR-USERNAME` in `website/index.html` with your GitHub username. The website is a project landing page; it does not run Python. GitHub Actions runs the Python pipeline.

## Limitations and next improvements
- This starter uses one source first, as recommended in the assignment.
- Opportunity fields are extracted with transparent keyword/date heuristics, not a guaranteed structured source. Manual verification is essential.
- Add a second source only after the first source works end-to-end.
- Consider a review queue for rolling deadlines, explicit provider extraction, duplicate matching across sites, and `.ics` calendar export.

## Project website
After publishing GitHub Pages, add its URL here: **[Open Scholarship Scout website](https://YOUR-USERNAME.github.io/scholarship-scout/)**.
