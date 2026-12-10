# ChurnGuard AI

ChurnGuard is a small, explainable early-warning agent for SaaS customer success teams. It combines weekly product logins, unresolved support bugs, CSAT, overdue billing, and renewal timing into an account health scorecard, a Low/Medium/Critical risk label, likely contributing factors, and a human-reviewed retention plan.

The app uses deterministic, documented heuristics. It does not claim to produce statistically calibrated churn probabilities. It does not send messages, schedule meetings, or create CRM records; it prepares drafts and task briefs for a CSM to review and act on.

## Run locally

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Open the local URL printed by Streamlit (usually `http://localhost:8501`). The app opens with four illustrative sample accounts. To load a CSV, use **Upload customer CSV**.

## Input CSV

Required columns:

| Column | Meaning |
| --- | --- |
| `account_name` | Customer account name |
| `logins_4w_ago` | Weekly logins four weeks ago |
| `logins_last_week` | Weekly logins in the latest week |
| `open_bugs` | Current unresolved bug count (whole number) |
| `csat` | Customer satisfaction score, 1–5 |
| `payment_overdue_days` | Days the invoice is overdue; use 0 when current |
| `days_to_renewal` | Days until contract renewal |

Optional columns: `contact_name`, `contact_email`, `plan_name`, and `bug_titles`. Separate multiple bug titles with `|`. A ready-to-upload file is included as `sample_customers.csv`.

Invalid or missing required values stop analysis and show a validation message. Numeric fields cannot be negative, CSAT must be from 1 to 5, and the bug count must be a whole number.

## How the agent works

1. It validates and normalizes CSV input.
2. It calculates a transparent health score from five weighted dimensions: engagement (35 points), support backlog (25), CSAT (20), billing (10), and renewal proximity (10).
3. It assigns Low, Medium, or Critical risk using the rules below.
4. It applies causal heuristics to surface likely contributors. These are hypotheses for a CSM to validate, not proof of cause.
5. It generates recommended actions, an executive-review timing recommendation, a downloadable CSM task brief, a personalized email draft, a meeting brief, and a what-if bug-resolution simulation.

## Scoring and risk rules

Higher health is better, on a 0–100 scale. Engagement is based on the decline from logins four weeks ago to last week. Support loses 7 points per open bug, down to zero. CSAT maps linearly from 1→0 points to 5→20 points. Billing starts at 10 and loses one point per overdue week (or part of a week), down to zero. Renewal earns 10 points beyond 90 days, 7 beyond 30 days, 3 beyond 14 days, and 0 within 14 days. A zero-login baseline is handled without division by zero.

- **Critical:** score below 40; or payment at least 30 days overdue; or CSAT at most 2 with at least 2 open bugs; or login decline at least 60% with at least 2 bugs.
- **Medium:** otherwise, score below 70; or login decline at least 30%; or at least 2 open bugs; or CSAT at most 3; or any payment overdue.
- **Low:** no Critical or Medium rule applies.

Critical accounts get an Urgent task priority and an executive-review recommendation within 2 business days. Medium accounts get High priority and a review recommendation within 1 week. Low accounts stay on the regular success cadence. These are suggested actions; a person executes them.

The what-if slider starts with all current bugs hypothetically resolved so the potential score change is visible. Adjust it to model partial resolution. Billing, CSAT, usage, and other fields remain unchanged in that scenario.

## Testing and safe failure

The sample records exercise each risk tier, severe billing, engagement decline, poor CSAT, and accounts with no bugs. `sample_customers.csv` is also available for the upload workflow. To test safe failure, remove a required column (for example `csat`) or enter a CSAT outside 1–5: the app displays a validation error and stops instead of presenting a misleading account score. For the what-if check, resolve all Northstar bugs: its illustrative score rises from 24 to 49; Atlas Freight remains Critical after its bug is resolved because its invoice is 42 days overdue.

## Deploy on Streamlit Community Cloud

1. Push this repository to GitHub.
2. In Streamlit Community Cloud, create an app from `koushikkallamadi/Ziro`, branch `main`, file `app.py`.
3. Deploy and open the generated public URL in a private/incognito window to confirm it loads without your local session.
4. Share that URL in the Ziro submission form.

The repository includes `.streamlit/config.toml` for a clean light theme and `.gitignore` to exclude local environments and secrets. The app uses mock data; do not upload confidential customer data to a public demo.

## Demo video

Follow [`DEMO_SCRIPT.md`](DEMO_SCRIPT.md) to record a 2–3 minute end-to-end walkthrough. Publish it as unlisted or public, then paste the video URL into the submission form.
