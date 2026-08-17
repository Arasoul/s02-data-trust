"""TAG Smart Integrated Solutions | Session 02 learning companion.

Course-aligned topic: Can We Trust the Data? — Data Thinking & Quality.
"""
from __future__ import annotations

from pathlib import Path

import streamlit as st

st.set_page_config(page_title="TAG | Data Detective Mission", page_icon="🔎", layout="wide", initial_sidebar_state="expanded")

ROOT = Path(__file__).parent
NAV = ["Mission", "Detective Board", "Grain Lab", "Data Quality Lab", "Trust Score", "Final Challenge", "Case Closed"]
TRACKED = NAV[:-1]


@st.cache_data(show_spinner=False)
def supplied_logo() -> bytes | None:
    try:
        return (ROOT / "logo.png").read_bytes()
    except FileNotFoundError:
        return None


def init() -> None:
    for step in TRACKED:
        st.session_state.setdefault(f"done_{step}", False)
    st.session_state.setdefault("trust_score", None)
    st.session_state.setdefault("challenge_score", None)


def complete(step: str) -> None:
    st.session_state[f"done_{step}"] = True


def progress() -> int:
    return round(sum(st.session_state[f"done_{step}"] for step in TRACKED) / len(TRACKED) * 100)


def hero(kicker: str, title: str, text: str) -> None:
    st.markdown(f'<div class="hero"><div class="eyebrow">{kicker}</div><h1>{title}</h1><p>{text}</p></div>', unsafe_allow_html=True)


def card(title: str, body: str, icon: str = "") -> None:
    st.markdown(f'<div class="card"><div class="card-title">{icon} {title}</div>{body}</div>', unsafe_allow_html=True)


def done_button(step: str, label: str = "Mark this step complete") -> None:
    if st.button(label, key=f"finish_{step}", use_container_width=True):
        complete(step)
        st.toast("Progress recorded.")


def css() -> None:
    st.markdown("""<style>
    .stApp {background:radial-gradient(circle at 90% -10%,#15465a 0,transparent 31%),#07111e}
    [data-testid="stSidebar"]{background:#091729;border-right:1px solid #274259}
    .hero{padding:2.3rem 2.5rem;margin:.25rem 0 1.45rem;border:1px solid #28536c;border-radius:20px;background:linear-gradient(125deg,#102f45,#0b1728 70%)}
    .hero h1{font-size:clamp(2.1rem,4vw,3.7rem);line-height:1.05;margin:.35rem 0 .6rem;color:#fff}.hero p{max-width:780px;color:#c4d9e9;font-size:1.08rem;margin:0}
    .eyebrow{color:#4bf0d9;letter-spacing:.15em;font-size:.76rem;font-weight:700;text-transform:uppercase}.card{height:100%;min-height:120px;padding:1.05rem 1.1rem;background:linear-gradient(140deg,#102138,#0b1829);border:1px solid #25465f;border-radius:14px;color:#c7d8e7}.card-title{font-weight:700;font-size:1.06rem;color:#fff;margin-bottom:.4rem}
    .meter{padding:1.2rem;border:1px solid #25796f;border-radius:14px;background:#0a302e;color:#dffffa;text-align:center}.meter strong{font-size:2.2rem;color:#55f6df}.trap{padding:1rem 1.15rem;border-left:4px solid #f4bd55;background:#2b2316;border-radius:8px}.flow{display:grid;grid-template-columns:repeat(5,1fr);gap:8px}.flow div{text-align:center;padding:.8rem .35rem;border-radius:9px;background:#123248;border:1px solid #275b74;color:#e6f4ff}@media(max-width:700px){.hero{padding:1.5rem}.flow{grid-template-columns:1fr 1fr}}
    </style>""", unsafe_allow_html=True)


def sidebar() -> str:
    with st.sidebar:
        if logo := supplied_logo():
            st.image(logo, width=155)
        else:
            st.markdown("### TAG\nSmart Integrated Solutions")
        st.markdown("### Data Detective Mission")
        st.caption("Power BI for Business Data Analysis")
        st.divider()
        st.markdown("**SESSION 02 / 12**")
        st.caption("PHASE 01 — FOUNDATION")
        st.progress(progress() / 100)
        st.caption(f"{progress()}% mission progress")
        page = st.radio("Session navigation", NAV, label_visibility="collapsed")
        st.divider()
        st.caption("Core question")
        st.markdown("**Does the data deserve to be believed?**")
    return page


def mission() -> None:
    hero("Session 02 · NovaMart · Data Detective Mission", "Before you trust the answer, trust the evidence.", "A polished dashboard with vibrant charts can look convincing, but beautiful output does not guarantee reliable input.")
    left, right = st.columns([1.1, .9], gap="large")
    with left:
        card("NOVA MART DATA DROP", "The finance export says: <b>Revenue is €4.8M.</b>", "🔎")
        choice = st.radio("Would you trust this number?", ["Yes — it came from a dataset", "No — investigate before believing it", "Yes — if it looks right in a chart"], index=None)
        if st.button("Reveal detective briefing", type="primary"):
            if choice == "No — investigate before believing it":
                st.success("Correct mindset. Before asking what the data says, ask whether the data deserves to be believed.")
            else:
                st.warning("Not yet. A precise number can still be built on missing records, duplicates, inconsistent categories, invalid values, or the wrong grain.")
        with st.expander("The analyst workflow"):
            st.markdown("**1. Inspect → 2. Understand → 3. Trust**\n\nValidation must precede chart building: Business Question → Data Source → **Validation** → Analysis → Decision.")
    with right:
        st.markdown("#### Your detective objectives")
        for item in ["Understand source and origin", "Verify rows, columns, and types", "Define granularity: what one row means", "Audit data quality", "Make assumptions explicit"]:
            st.markdown(f"✓ {item}")
        st.info("**Course principle**\n\n“Bad data doesn't produce bad charts. It produces bad decisions.”")
    done_button("Mission", "Accept the data detective mission")


def detective_board() -> None:
    hero("Detective Board", "Interrogate the evidence before the chart.", "Different sources come with different definitions, formats, update frequencies, and structural rules.")
    st.markdown("#### Evidence cards")
    items = [
        ("Source", "Where did it originate: SQL database, Excel / CSV, API, business application, warehouse, or manual entry?"),
        ("Provenance", "Who created it, what business process produced it, and which rules or transformations already affected it?"),
        ("Grain", "What does one row represent: an item, order, day, customer, or monthly summary?"),
        ("Completeness", "Are critical fields populated without unexpected gaps?"),
        ("Consistency", "Are values uniform across systems and reports?"),
        ("Validity", "Do values conform to expected syntax and rules?"),
        ("Accuracy", "Does the data reflect real-world business transactions?"),
        ("Timeliness", "Is the extract current enough for the decision being made?"),
    ]
    for start in range(0, len(items), 4):
        cols = st.columns(4)
        for col, (title, text) in zip(cols, items[start:start + 4]):
            with col:
                card(title, text, "◈")
    st.info("**Course quality framework:** Completeness, Consistency, Validity, Accuracy, and **Uniqueness** (records free from duplicates). Timeliness is also a practical source-check: an accurate extract can still be too old for a current decision.")
    st.markdown("#### Validation checkpoints")
    st.markdown('<div class="flow"><div>Sense check<br><small>Does revenue fit finance expectations?</small></div><div>Source match<br><small>Do record counts match the source?</small></div><div>Category check<br><small>Unexpected categories?</small></div><div>Date ranges<br><small>Future or pre-business dates?</small></div><div>Assumptions<br><small>Are business rules explicit?</small></div></div>', unsafe_allow_html=True)
    done_button("Detective Board")


def grain_lab() -> None:
    hero("Grain Lab", "What does one row represent?", "If you do not understand the grain, you can misread the entire dataset—and create duplicate-counting errors.")
    options = {
        "One row = customer": ("Customer level", "A customer could appear once with a lifetime total. Summing a repeated customer total after joining orders can overstate revenue."),
        "One row = order": ("Order level", "Each order should contribute its order total once. This is often suitable for total order revenue."),
        "One row = order line": ("Item level", "Each line is an item inside an order. Sum line revenue; do not join and repeat an order total for every item."),
        "One row = monthly summary": ("Executive level", "Each row is already aggregated, perhaps by month and region. Joining it to detailed orders can multiply the monthly total."),
    }
    selected = st.radio("Select the declared grain of the NovaMart table", list(options), horizontal=False)
    title, explanation = options[selected]
    left, right = st.columns(2, gap="large")
    with left:
        card(title, explanation, "🔍")
    with right:
        card("Same revenue, different risk", "Order N-100 has €100 total and 3 order lines. If €100 is repeated on each order-line row and summed, the report shows <b>€300</b> instead of €100.", "⚠")
    calculation = st.radio("A table has 3 item rows for Order N-100. Each row contains the full €100 order total. What happens if you sum Order Total?", ["€100 — correct", "€300 — duplicate counting", "€0 — invalid date"], index=None)
    if st.button("Check grain calculation"):
        if calculation == "€300 — duplicate counting":
            st.success("Correct. The grain tells you whether values can safely be summed. Mixing item-level rows with order-level totals creates duplicate counting.")
        else:
            st.error("Revisit the row meaning. The €100 order total appears on all three item-level rows.")
    done_button("Grain Lab")


def quality_lab() -> None:
    hero("Data Quality Lab", "Messy data leaves clues.", "Inspect suspicious values, identify what is wrong, and connect the issue to business risk.")
    clues = [
        ("Egypt · EG · Egypt", "Inconsistent naming", "Power BI treats different text strings as different categories, fragmenting one market across the report."),
        ("01/05/2026 · 05/01/2026", "Ambiguous date format", "DD/MM/YYYY and MM/DD/YYYY in the same column can place transactions in the wrong period."),
        ("null customer ID", "Missing / null value", "You cannot reliably count, segment, or link the affected customer."),
        ("Duplicate order N-2007", "Duplicate record / uniqueness issue", "Revenue and order counts may be overstated."),
        ("Quantity = -500", "Impossible value / outlier", "The value may be an error, return, or adjustment requiring a business rule."),
    ]
    for num, (sample, problem, why) in enumerate(clues, 1):
        with st.expander(f"Clue {num}: {sample}"):
            answer = st.selectbox("What’s wrong?", ["Choose an issue", "Inconsistent naming", "Ambiguous date format", "Missing / null value", "Duplicate record / uniqueness issue", "Impossible value / outlier"], key=f"clue_{num}")
            if st.button("Inspect clue", key=f"inspect_{num}"):
                if answer == problem:
                    st.success(f"Correct — {problem}.")
                    st.markdown(f"**Why does it matter?** {why}")
                else:
                    st.warning("Inspect the value again, then choose the quality issue that best describes it.")
    st.markdown('<div class="trap"><b>Machine vs business reality</b><br>To Power BI, <i>USA</i>, <i>US</i>, <i>U.S.A.</i>, and <i>United States</i> are four separate strings. To the business, they may be one market. Standardize before reporting.</div>', unsafe_allow_html=True)
    done_button("Data Quality Lab")


def trust_score() -> None:
    hero("Trust Score", "How strong is the NovaMart evidence?", "Assign a score after inspecting the fictional dataset. Use the meter to make your judgment visible.")
    st.markdown("**Dataset notes:** 4% customer IDs are null; countries use Egypt / EG / Egypt; dates mix DD/MM/YYYY and MM/DD/YYYY; source reconciliation is pending; extract is from yesterday.")
    cols = st.columns(5)
    labels = ["Completeness", "Consistency", "Validity", "Accuracy", "Timeliness"]
    values = []
    for col, label in zip(cols, labels):
        with col:
            values.append(st.slider(label, 0, 100, 50, key=f"trust_{label}"))
    score = round(sum(values) / len(values))
    colour = "#55f6df" if score >= 75 else "#f7c75e" if score >= 50 else "#ff8b8b"
    st.markdown(f'<div class="meter"><strong style="color:{colour}">{score}/100</strong><br>NovaMart Data Trust Meter</div>', unsafe_allow_html=True)
    verdict = "Trust with documented checks" if score >= 75 else "Investigate before decision" if score >= 50 else "Do not use for an executive decision yet"
    st.caption(f"Detective verdict: **{verdict}**")
    if st.button("Record trust assessment", type="primary"):
        st.session_state.trust_score = score
        complete("Trust Score")
        st.success("Assessment recorded. Compare the score with your evidence notes—not with how polished the dataset looks.")
    st.info("Remember the course’s fifth quality dimension: **Uniqueness**. Check for duplicate records even though this meter focuses on the requested investigation dimensions.")


def final_challenge() -> None:
    hero("Final Challenge", "Make the validation decision.", "For each NovaMart issue, connect the problem to its risk, the validation action, and your decision.")
    scenarios = [
        ("Revenue does not match the ERP report", "Overstated or understated executive revenue", "Source match and reconciliation", "Investigate before reporting"),
        ("Customer appears under slightly different names", "Fragmented customer analysis", "Standardize names and check master data", "Transform, then validate"),
        ("Dates mix DD/MM/YYYY and MM/DD/YYYY", "Transactions assigned to the wrong period", "Parse dates using an agreed format and inspect ranges", "Investigate before analysis"),
        ("One transaction has quantity -500", "Impossible value may distort quantities", "Check whether it is a return, correction, or error", "Apply business rule after validation"),
        ("30% of customer ages are null", "Biased or incomplete segmentation", "Profile missingness and assess criticality", "Do not use age segmentation without a decision"),
    ]
    correct = 0
    for number, (problem, risk, validation, decision) in enumerate(scenarios, 1):
        st.markdown(f"#### {number}. {problem}")
        a, b, c = st.columns(3)
        with a:
            selected_risk = st.selectbox("Risk", ["Choose", risk, "Faster dashboard rendering", "A chart colour issue"], key=f"risk_{number}")
        with b:
            selected_validation = st.selectbox("Validation", ["Choose", validation, "Ignore the column", "Build the dashboard first"], key=f"validation_{number}")
        with c:
            selected_decision = st.selectbox("Decision", ["Choose", decision, "Trust without checking", "Delete the full dataset"], key=f"decision_{number}")
        correct += selected_risk == risk and selected_validation == validation and selected_decision == decision
    if st.button("Close the case and score", type="primary", use_container_width=True):
        score = correct * 20
        st.session_state.challenge_score = score
        if score == 100:
            complete("Final Challenge")
        st.markdown(f'<div class="meter"><strong>{score}%</strong><br>Validation challenge score</div>', unsafe_allow_html=True)
        if score == 100:
            st.success("Case closed. You connected each data-quality problem to its business risk, validation, and decision.")
        else:
            st.info("Review the relationship: Problem → Risk → Validation → Decision, then try again.")


def case_closed() -> None:
    hero("Case Closed", "Trust is earned—not assumed.", "The analyst’s job is not to make a number look convincing. It is to make the evidence credible enough for a decision.")
    trust = st.session_state.trust_score
    challenge = st.session_state.challenge_score
    a, b, c = st.columns(3)
    with a: card("Mission progress", f"{progress()}%", "◈")
    with b: card("Data Trust Meter", f"{trust}/100" if trust is not None else "Not assessed", "◈")
    with c: card("Validation challenge", f"{challenge}%" if challenge is not None else "Not attempted", "◈")
    st.markdown("## A precise number from unreliable data is still an unreliable answer.")
    st.markdown("#### Professional Artifact")
    card("Data Trust Report", "Your structured validation output: source, grain, completeness, consistency, validity, accuracy, timeliness — with a trust score and a recommendation on whether the data is fit for decision-making.", "◈")
    ready = challenge == 100 and trust is not None
    if ready:
        st.success("NEXT UNLOCKED: SESSION 03 — PREPARING REAL-WORLD DATA")
        st.caption("Now that you understand why data must be prepared, you are ready for Power Query and hands-on transformation.")
    else:
        st.info("Complete the Trust Score assessment and final validation challenge to unlock Session 03.")
    summary = f"""TAG Smart Integrated Solutions — Session 02: Can We Trust the Data?
Data Trust Meter: {trust if trust is not None else 'Not assessed'} / 100
Validation challenge: {challenge if challenge is not None else 'Not attempted'}%
Key takeaway: A precise number from unreliable data is still an unreliable answer.
Next: Session 03 — Preparing Real-World Data
"""
    st.download_button("Download detective case summary", summary, "TAG_Session_02_Data_Detective_Summary.txt", "text/plain", use_container_width=True)


def main() -> None:
    init()
    css()
    page = sidebar()
    pages = {"Mission": mission, "Detective Board": detective_board, "Grain Lab": grain_lab, "Data Quality Lab": quality_lab, "Trust Score": trust_score, "Final Challenge": final_challenge, "Case Closed": case_closed}
    pages[page]()


if __name__ == "__main__":
    main()
