import pandas as pd

SAMPLE = [
    {"account_name":"Northstar Analytics","contact_name":"Maya Chen","contact_email":"maya@example.com","plan_name":"Enterprise","logins_4w_ago":145,"logins_last_week":38,"open_bugs":4,"csat":2,"payment_overdue_days":18,"days_to_renewal":24,"bug_titles":"SSO login failures|Dashboard exports time out|Alerts delayed|Role permissions inconsistent"},
    {"account_name":"BrightPath Retail","contact_name":"Jordan Lee","contact_email":"jordan@example.com","plan_name":"Growth","logins_4w_ago":90,"logins_last_week":58,"open_bugs":2,"csat":3,"payment_overdue_days":0,"days_to_renewal":75,"bug_titles":"Inventory sync lag|Mobile checkout crash"},
    {"account_name":"Cedar Labs","contact_name":"Sam Patel","contact_email":"sam@example.com","plan_name":"Enterprise","logins_4w_ago":110,"logins_last_week":104,"open_bugs":0,"csat":5,"payment_overdue_days":0,"days_to_renewal":150,"bug_titles":""},
    {"account_name":"Atlas Freight","contact_name":"Taylor Brooks","contact_email":"taylor@example.com","plan_name":"Growth","logins_4w_ago":64,"logins_last_week":40,"open_bugs":1,"csat":4,"payment_overdue_days":42,"days_to_renewal":55,"bug_titles":"EDI connection drops"},
]
REQUIRED = ["account_name", "logins_4w_ago", "logins_last_week", "open_bugs", "csat", "payment_overdue_days", "days_to_renewal"]


def validate_data(frame):
    missing = [c for c in REQUIRED if c not in frame.columns]
    if missing:
        raise ValueError("Missing required columns: " + ", ".join(missing))
    if frame.empty:
        raise ValueError("The uploaded CSV has no customer rows.")
    frame = frame.copy()
    for col in REQUIRED[1:]:
        frame[col] = pd.to_numeric(frame[col], errors="coerce")
    bad = frame[REQUIRED].isna().any(axis=1)
    if bad.any():
        rows = ", ".join(str(i + 2) for i in frame.index[bad])
        raise ValueError(f"Invalid or blank required values on CSV row(s): {rows}.")
    if (frame[["logins_4w_ago", "logins_last_week", "open_bugs", "payment_overdue_days", "days_to_renewal"]] < 0).any().any():
        raise ValueError("Logins, bug count, overdue days, and renewal days cannot be negative.")
    if ((frame.csat < 1) | (frame.csat > 5)).any():
        raise ValueError("CSAT must be between 1 and 5.")
    if ((frame.open_bugs % 1 != 0)).any():
        raise ValueError("Open bug counts must be whole numbers.")
    if frame.account_name.astype(str).str.strip().eq("").any():
        raise ValueError("Every row needs an account_name.")
    for col, default in [("contact_name", "there"), ("contact_email", ""), ("plan_name", "Customer"), ("bug_titles", "")]:
        if col not in frame: frame[col] = default
        frame[col] = frame[col].fillna(default).astype(str)
    return frame


def analyze(row, resolved_bugs=0):
    bugs = max(0, int(row.open_bugs) - int(resolved_bugs))
    base, recent = float(row.logins_4w_ago), float(row.logins_last_week)
    drop = max(0.0, (base - recent) / base) if base > 0 else (1.0 if recent == 0 else 0.0)
    engagement = 35 if drop < .1 else max(0, round(35 * (1 - drop)))
    support = max(0, 25 - 7 * bugs)
    csat = max(0, round((float(row.csat) - 1) / 4 * 20))
    billing = 10 if row.payment_overdue_days == 0 else max(0, 10 - min(10, int(row.payment_overdue_days) // 7 + 1))
    renewal = 10 if row.days_to_renewal > 90 else 7 if row.days_to_renewal > 30 else 3 if row.days_to_renewal > 14 else 0
    score = int(max(0, min(100, engagement + support + csat + billing + renewal)))
    severe = score < 40 or row.payment_overdue_days >= 30 or (row.csat <= 2 and bugs >= 2) or (drop >= .6 and bugs >= 2)
    medium = score < 70 or drop >= .3 or bugs >= 2 or row.csat <= 3 or row.payment_overdue_days > 0
    risk = "Critical" if severe else "Medium" if medium else "Low"
    factors = []
    if drop >= .3 and bugs >= 2: factors.append("Engagement fell while multiple bugs remain open, suggesting technical friction may be suppressing adoption.")
    elif bugs >= 2: factors.append("Several unresolved bugs may be undermining the product experience.")
    elif drop >= .3: factors.append("Weekly login activity has declined materially, indicating lower engagement.")
    if row.csat <= 3: factors.append("Low CSAT points to a poor recent support or product experience.")
    if row.payment_overdue_days > 0: factors.append(f"Payment is {int(row.payment_overdue_days)} days overdue; confirm billing context with the account owner.")
    if row.days_to_renewal <= 30: factors.append("Renewal is within 30 days, increasing the urgency of outreach.")
    cause = " ".join(factors[:2]) or "No major warning signal stands out; continue routine monitoring."
    priority = "Urgent" if risk == "Critical" else "High" if risk == "Medium" else "Routine"
    task_phrase = "urgent CSM task" if priority == "Urgent" else f"{priority.lower()}-priority CSM task"
    article = "an" if task_phrase.startswith("urgent") else "a"
    actions = [f"Open {article} {task_phrase} to review the account signals and assign owners to open issues.", "Offer an executive review to align on outcomes and recovery priorities.", "Send a personalized check-in (draft below) and confirm the customer's preferred next step."]
    return {"health_score":score,"risk":risk,"login_drop":drop,"engagement_points":engagement,"support_points":support,"csat_points":csat,"billing_points":billing,"renewal_points":renewal,"effective_bugs":bugs,"root_cause":cause,"actions":actions,"priority":priority}
