# ChurnGuard AI

A transparent SaaS customer churn early warning dashboard built with Python, Pandas and Streamlit. It uses explicit rules rather than claiming to be a statistically trained churn model.

## Run locally

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
streamlit run app.py
```

The app starts with realistic illustrative sample accounts. Upload a CSV with the columns below to analyze your own mock data.

## Input columns

Required: `account_name`, `logins_4w_ago`, `logins_last_week`, `open_bugs`, `csat`, `payment_overdue_days`, `days_to_renewal`.

Optional: `contact_name`, `contact_email`, `plan_name`, `bug_titles` (separate multiple tickets with `|`). Login values are weekly counts; CSAT uses a 1–5 scale. Missing or invalid required fields are rejected with a clear message. The app does not send emails, create calendar events, or write to an external CRM; it produces drafts and action records for a human to execute.

## How it works

1. Validate each input row and normalize its values.
2. Compare recent weekly logins with activity four weeks earlier and calculate transparent weighted health points: engagement (35), support backlog (25), CSAT (20), billing (10), and renewal proximity (10).
3. Assign Low, Medium, or Critical risk using the score and explicit severe-signal rules.
4. Apply causal heuristics to identify likely contributors. These are prioritization rules, not proof of causation.
5. Produce a personalized email draft, executive review recommendation, urgent CSM task, meeting brief, and hypothetical ticket-resolution scenario.

## Score and risk rules

Health is 0–100, where higher is healthier. Each dimension receives its listed maximum points when healthy, with penalties for declining use, open bugs, poor CSAT, late payment, or an approaching renewal. A zero-logins baseline avoids percentage-division errors. Missing or invalid fields fail closed: the record is not scored and the app reports the issue. Risk is Critical for score < 40, payment at least 30 days overdue, CSAT <= 2 with at least 2 bugs, or login drop >= 60% with at least 2 bugs; Medium for score < 70, login drop >= 30%, at least 2 bugs, CSAT <= 3, or payment overdue; otherwise Low.

## Testing and safe failure

Try the included sample data and upload `sample_customers.csv`. Check that resolving selected tickets changes only the hypothetical score. For safe failure, remove a required CSV field or enter an invalid CSAT: the app displays a validation error and does not produce a misleading score or trigger external action. Also try zero baseline logins to confirm no division-by-zero occurs.

## Deployment

Deploy this repository on Streamlit Community Cloud with `app.py` as the main file. The app contains mock data only; do not upload personal or confidential customer information to a public demo.
