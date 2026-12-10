import pandas as pd
import streamlit as st
from scoring import SAMPLE, analyze, validate_data

st.set_page_config(page_title="ChurnGuard AI", page_icon="🛡️", layout="wide")
st.markdown("<style>.block-container{max-width:1200px;padding-top:2rem}.hero{padding:1.4rem 1.6rem;border-radius:18px;background:linear-gradient(120deg,#101d34,#173c4b);color:white;margin-bottom:1.2rem}.hero p{opacity:.8;margin-bottom:0}.risk{font-size:1.35rem;font-weight:700}</style>", unsafe_allow_html=True)
st.markdown('<div class="hero"><h1>🛡️ ChurnGuard</h1><p>Spot account risk early. Understand the signals. Plan a human-led recovery.</p></div>', unsafe_allow_html=True)
st.caption("Transparent heuristic scorecard · Illustrative mock data · Human approval for every action")
up = st.sidebar.file_uploader("Upload customer CSV", type=["csv"])
try:
    data = validate_data(pd.read_csv(up) if up else pd.DataFrame(SAMPLE))
except Exception as exc:
    st.error(f"Input needs attention: {exc}")
    st.stop()
results = [(row, analyze(row)) for row in data.itertuples(index=False)]
risk_filter = st.sidebar.multiselect("Show risk levels", ["Critical","Medium","Low"], default=["Critical","Medium","Low"])
shown = [(r,a) for r,a in results if a["risk"] in risk_filter]
critical = sum(a["risk"] == "Critical" for _,a in results)
c1,c2,c3,c4=st.columns(4)
c1.metric("Accounts monitored",len(results)); c2.metric("Critical risk",critical); c3.metric("Medium risk",sum(a["risk"]=="Medium" for _,a in results)); c4.metric("Average health",f"{sum(a['health_score'] for _,a in results)/len(results):.0f}/100")
st.subheader("Account scorecards")
if not shown: st.info("No accounts match the selected risk levels.")
for row,a in shown:
    with st.expander(f"{row.account_name}  ·  {a['risk']} risk  ·  {a['health_score']}/100", expanded=a['risk']=="Critical"):
        left,right=st.columns([1,1])
        with left:
            st.markdown(f"**{row.plan_name}** · renews in {int(row.days_to_renewal)} days")
            st.progress(a['health_score']/100, text=f"Health score {a['health_score']}/100")
            st.write(f"Login change: **{a['login_drop']:.0%} decline** · Open bugs: **{a['effective_bugs']}** · CSAT: **{row.csat:g}/5** · Payment overdue: **{int(row.payment_overdue_days)} days**")
            st.markdown("**Likely contributing factors**")
            st.write(a['root_cause'])
            st.caption("Rule-based hypothesis from available signals; verify with the customer before treating it as causal.")
        with right:
            st.markdown("**Retention playbook**")
            for item in a['actions']: st.write("• " + item)
            st.markdown("**Executive review**")
            if a['risk'] == "Critical":
                st.error("Recommend scheduling an executive review within 2 business days.")
            elif a['risk'] == "Medium":
                st.warning("Recommend offering an executive review within 1 week.")
            else:
                st.info("Keep on the regular success cadence; offer a review if the customer requests one.")
            task = f"[{a['priority']}] CSM follow-up: {row.account_name}\nRisk: {a['risk']} · Health: {a['health_score']}/100\nReview signals: {a['root_cause']}\nNext step: Confirm issue owners, customer impact, and a follow-up date."
            st.download_button("Download CSM task brief", task, file_name=f"{row.account_name.lower().replace(' ', '-')}-csm-task.txt", mime="text/plain", key=f"task-{row.account_name}")
            bugs = [x.strip() for x in row.bug_titles.split("|") if x.strip()]
            st.markdown("**What-if: resolve open bugs**")
            if int(row.open_bugs) > 0:
                n = st.slider("Tickets hypothetically resolved", 0, int(row.open_bugs), int(row.open_bugs), key=f"bugs-{row.account_name}")
            else:
                n = 0
                st.caption("No open bugs to simulate for this account.")
            future=analyze(row,resolved_bugs=n)
            st.write(f"If {n} bug(s) were resolved: health **{a['health_score']} → {future['health_score']}** ({future['health_score']-a['health_score']:+d}) · risk **{a['risk']} → {future['risk']}**")
            if bugs: st.caption("Open issues: " + ", ".join(bugs))
        name = row.contact_name if row.contact_name != "there" else "there"
        st.markdown("**Email draft**")
        email = f"Subject: Let's review your {row.plan_name} experience\n\nHi {name},\n\nI noticed your team's recent activity has changed, and we have {int(row.open_bugs)} open support issue(s). I’d value a short conversation to understand what is getting in the way and agree on next steps. Would you be available for an executive review this week?\n\nBest,\nYour Customer Success Manager"
        st.code(email, language=None)
        st.download_button("Download email draft", email, file_name=f"{row.account_name.lower().replace(' ', '-')}-email-draft.txt", mime="text/plain", key=f"email-{row.account_name}")
        st.markdown("**CSM meeting brief**")
        st.write(f"Priorities: {a['root_cause']} Ask which workflow matters most, confirm impact and timeline for each open issue, and agree on an owner and follow-up date. No meeting or task is created automatically.")
st.divider()
st.markdown("**Score model:** engagement 35 · support 25 · CSAT 20 · billing 10 · renewal timing 10. Risk labels use documented thresholds in README. This is a prioritization aid, not a trained probability estimate.")
