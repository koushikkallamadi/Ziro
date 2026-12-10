# Demo recording plan (2–3 minutes)

Keep the app open locally with `streamlit run app.py`. Record the screen and narrate the following.

## 0:00–0:20 — Problem and scope

“ChurnGuard is an explainable early-warning dashboard for customer success teams. It combines product usage, open bugs, CSAT, billing, and renewal timing. It uses transparent heuristics, not a trained churn probability model, and it does not contact customers or create external tasks automatically.”

## 0:20–0:55 — Account overview

Show the four sample accounts and summary metrics. Open Northstar Analytics. Point out the 74% login decline, four open bugs, CSAT 2/5, payment 18 days overdue, and renewal in 24 days. Explain that the rule-based root-cause text is a hypothesis to validate with the customer.

## 0:55–1:25 — What-if and playbook

Show that resolving all four Northstar bugs hypothetically changes its score from 24 to 49 and risk from Critical to Medium. Explain the slider allows partial resolution and the scenario does not change source data. Show the executive review recommendation, downloadable CSM task brief, email draft, and meeting briefing sheet.

## 1:25–1:55 — Different risk driver

Open Atlas Freight. Explain that its 42-day overdue invoice keeps risk Critical even if its one open bug is hypothetically resolved. This demonstrates that one improved signal does not erase an independent severe billing signal.

## 1:55–2:25 — Input and safe failure

Optionally upload `sample_customers.csv` to demonstrate the CSV workflow. For the safe-failure case, use a copy with the `csat` column removed: the app reports the missing required column and stops scoring rather than inventing a result. Mention malformed CSAT values are rejected in the same way.

## Before sharing

- Use mock customer data only; the sample names and emails are illustrative.
- Keep the recording between 2 and 3 minutes.
- Upload the recording as unlisted or public and paste its URL into the Ziro submission form.
