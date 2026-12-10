# Ziro submission text

## Public repository

https://github.com/koushikkallamadi/Ziro

## Live demo

https://ziro-churnguard.streamlit.app/

## How the agent works (paste into the submission form)

The agent validates weekly login counts, unresolved support bugs, CSAT, invoice overdue days, and contract renewal dates from a CSV. It calculates a transparent weighted account health score, labels risk Low/Medium/Critical with explicit rules, and uses causal heuristics to explain likely contributors. It prepares an executive review recommendation, CSM task brief, personalized email draft, meeting brief, and a what-if bug-resolution simulation. No external actions are sent; a CSM reviews and carries out the plan.

## How it was tested (paste into the submission form)

Checked the four sample accounts across Low, Medium, and Critical risk; verified bug-resolution what-if scores, including Northstar improving 24→49 and Atlas remaining Critical due to its 42-day overdue invoice. Streamlit AppTest rendered without exceptions and confirmed zero-bug accounts skip the slider. Missing required CSV columns fail safely with a validation error before scoring; malformed CSAT and negative values are also rejected.

## Video

Record a 2–3 minute walkthrough using `DEMO_SCRIPT.md`, upload it as unlisted or public, and paste the video URL into the Ziro submission form.
