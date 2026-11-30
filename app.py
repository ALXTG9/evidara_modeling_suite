from pathlib import Path
import base64
import streamlit as st

IMAGE_DIR = Path(".")
LOGO_PATH = IMAGE_DIR / "evidara_logo.png"

st.set_page_config(
    page_title="Evidara Health Modeling Suite",
    page_icon=str(LOGO_PATH) if LOGO_PATH.exists() else None,
    layout="wide",
    initial_sidebar_state="expanded",
)

# Evidara Health Palette
# Pure White Canvas: #FFFFFF | Soft Mint Sidebar/Cards: #F4FAFA / #F7FCFB
# True Navy Text & Border: #13294B (headings & nav), #1E437A (navy border/active nav), #1B365D (body)
# Wave Highlights: #4399B8 (blue), #45B2BD (cyan), #5EC2BA (teal), #8CD6C3 (mint)

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

    /* Global Inter typography with crisp system fallbacks */
    html, body, [class*="css"], .stApp, [data-testid="stAppViewContainer"],
    [data-testid="stSidebar"], button, input, select, textarea, table, th, td,
    h1, h2, h3, h4, h5, h6, p, li, span, label, div {
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif !important;
        -webkit-font-smoothing: antialiased;
        -moz-osx-font-smoothing: grayscale;
    }

    /* Tabular numerals for aligned AUROCs, CIs, and probability tables */
    .kpi-value, .kpi-delta, .drug-table td, .patient-baseline, .patient-note-box, .narrative-card p {
        font-variant-numeric: tabular-nums !important;
    }

    /* Pure white main canvas & remove blank top header bar */
    .stApp, [data-testid="stAppViewContainer"] {
        background-color: #FFFFFF !important;
        color: #13294B !important;
    }
    [data-testid="stHeader"], [data-testid="stToolbar"] {
        display: none !important;
    }
    .block-container {
        padding-top: 1.25rem !important;
        padding-bottom: 2.5rem !important;
        max-width: 1520px;
    }

    /* Sidebar with crisp Navy right border & zero top gap above logo */
    [data-testid="stSidebar"], [data-testid="stSidebar"] > div:first-child {
        background-color: #F4FAFA !important;
        border-right: 2px solid #4399B8 !important;
    }
    [data-testid="stSidebarHeader"] {
        display: none !important;
        height: 0 !important;
        padding: 0 !important;
    }
    [data-testid="stSidebarContent"],
    [data-testid="stSidebar"] [data-testid="stSidebarUserContent"] {
        padding-top: 0.85rem !important;
    }

    /* Pure white-filled borderless logo card matching the tabs */
    .sidebar-logo-box {
        background-color: #FFFFFF !important;
        border: none !important;
        border-radius: 6px !important;
        padding: 12px 14px !important;
        margin-bottom: 14px !important;
        display: flex !important;
        align-items: center !important;
        justify-content: center !important;
        box-shadow: none !important;
    }
    .sidebar-logo-box img {
        width: 100% !important;
        height: auto !important;
        display: block !important;
    }

    /* Uniform full-width left-justified white-filled borderless pill-box tabs */
    [data-testid="stSidebar"] .stButton {
        width: 100% !important;
        margin-bottom: 0.5rem !important;
    }
    [data-testid="stSidebar"] .stButton > button {
        width: 100% !important;
        height: 3.2rem !important;
        min-height: 3.2rem !important;
        max-height: 3.2rem !important;
        display: flex !important;
        align-items: center !important;
        justify-content: flex-start !important;
        text-align: left !important;
        padding: 0 1rem !important;
        border: none !important;
        border-radius: 6px !important;
        font-size: 20px !important;
        line-height: 1.25 !important;
        color: #13294B !important;
        box-shadow: none !important;
        outline: none !important;
        transition: background-color 0.15s ease-in-out !important;
    }
    [data-testid="stSidebar"] .stButton > button > div,
    [data-testid="stSidebar"] .stButton > button [data-testid="stMarkdownContainer"] {
        width: 100% !important;
        display: flex !important;
        justify-content: flex-start !important;
        text-align: left !important;
    }
    [data-testid="stSidebar"] .stButton > button p,
    [data-testid="stSidebar"] .stButton > button span {
        width: 100% !important;
        text-align: left !important;
        color: #13294B !important;
        font-size: 18px !important;
        margin: 0 !important;
        white-space: nowrap !important;
        overflow: hidden !important;
        text-overflow: ellipsis !important;
    }
    /* Inactive sidebar tab buttons — solid white fill, zero outline */
    [data-testid="stSidebar"] .stButton > button[kind="secondary"] {
        background-color: #FFFFFF !important;
        border: none !important;
        border-left: 4px solid transparent !important;
        font-weight: 600 !important;
    }
    [data-testid="stSidebar"] .stButton > button[kind="secondary"]:hover {
        background-color: #EAF7F5 !important;
        border: none !important;
        border-left: 4px solid #45B2BD !important;
    }
    /* Active sidebar tab button — soft mint fill & navy left bar, zero outline */
    [data-testid="stSidebar"] .stButton > button[kind="primary"] {
        background-color: #E5F4F2 !important;
        border: none !important;
        border-left: 4px solid #1E437A !important;
        font-weight: 700 !important;
    }
    [data-testid="stSidebar"] .stButton > button[kind="primary"] p {
        font-weight: 700 !important;
    }
    [data-testid="stSidebar"] .stButton > button:focus,
    [data-testid="stSidebar"] .stButton > button:focus-visible,
    [data-testid="stSidebar"] .stButton > button:active {
        border: none !important;
        box-shadow: none !important;
        outline: none !important;
    }
    [data-testid="stSidebar"] .stButton > button[kind="primary"]:focus,
    [data-testid="stSidebar"] .stButton > button[kind="primary"]:active {
        border-left: 4px solid #1E437A !important;
    }

    /* Explicit Top Page Header Hierarchy */
    .evidara-page-title {
        color: #13294B !important;
        font-size: 34px !important;
        font-weight: 700 !important;
        line-height: 1.18 !important;
        letter-spacing: -0.022em !important;
        margin: 0 0 6px 0 !important;
    }
    .evidara-page-subtitle {
        color: #365985 !important;
        font-size: 24px !important;
        font-weight: 400 !important;
        line-height: 1.48 !important;
        margin: 0 0 18px 0 !important;
    }
    .evidara-section-title {
        color: #13294B !important;
        font-size: 23px !important;
        font-weight: 700 !important;
        line-height: 1.25 !important;
        letter-spacing: -0.015em !important;
        margin: 4px 0 16px 0 !important;
    }
    .evidara-subsection-title {
        color: #13294B !important;
        font-size: 19.5px !important;
        font-weight: 700 !important;
        line-height: 1.3 !important;
        letter-spacing: -0.01em !important;
        margin: 8px 0 6px 0 !important;
    }
    .evidara-subsection-caption {
        color: #365985 !important;
        font-size: 14.5px !important;
        font-weight: 400 !important;
        line-height: 1.48 !important;
        margin: 0 0 16px 0 !important;
    }

    /* Custom KPI Flash Cards */
    .kpi-card {
        background-color: #FFFFFF !important;
        border: 1px solid #D5ECEA !important;
        border-top: 3px solid #4399B8 !important;
        border-radius: 6px !important;
        padding: 15px 18px !important;
        box-shadow: 0 1px 3px rgba(19, 41, 75, 0.05) !important;
        height: 100% !important;
    }
    .kpi-label {
        color: #2B4C7E !important;
        font-size: 13px !important;
        font-weight: 600 !important;
        line-height: 1.3 !important;
        margin: 0 0 6px 0 !important;
    }
    .kpi-value {
        color: #13294B !important;
        font-size: 29px !important;
        font-weight: 700 !important;
        line-height: 1.15 !important;
        letter-spacing: -0.02em !important;
        margin: 0 0 10px 0 !important;
    }
    .kpi-delta {
        display: inline-block !important;
        background-color: #E5F4F2 !important;
        color: #13294B !important;
        border: 1px solid #BFE3DF !important;
        border-radius: 999px !important;
        padding: 3px 10px !important;
        font-size: 12px !important;
        font-weight: 600 !important;
        line-height: 1.3 !important;
    }

    /* Scoped Markdown Body Copy */
    [data-testid="stMarkdownContainer"] p,
    [data-testid="stMarkdownContainer"] li {
        color: #1B365D !important;
        font-size: 14.5px !important;
        line-height: 1.58 !important;
    }

    /* Narrative Explanation Cards (Plot Text Boxes) */
    .narrative-card {
        background-color: #F7FCFB !important;
        border: 1px solid #D5ECEA;
        border-left: 4px solid #4399B8;
        border-radius: 6px;
        padding: 22px 24px;
        margin-bottom: 14px;
    }
    .narrative-card-title {
        margin: 0 0 14px 0 !important;
        color: #13294B !important;
        font-size: 21px !important;
        font-weight: 700 !important;
        line-height: 1.35 !important;
        letter-spacing: -0.012em !important;
        border-bottom: 1px solid #DFEFEF;
        padding-bottom: 10px;
    }
    .narrative-card p {
        margin: 0 0 14px 0 !important;
        font-size: 17.5px !important;
        line-height: 1.62 !important;
        color: #1B365D !important;
    }
    .narrative-card p:last-child {
        margin-bottom: 0 !important;
    }
    .narrative-card .badge-label {
        color: #2B7E9B !important;
        font-size: 17.5px !important;
        font-weight: 700 !important;
    }
    .badge-label {
        color: #2B7E9B !important;
        font-size: 14.5px !important;
        font-weight: 700 !important;
    }

    /* Patient Vignette Counterfactual Profile Cards */
    .patient-card {
        background-color: #FFFFFF !important;
        border: 1px solid #D5ECEA;
        border-top: 4px solid #1E437A;
        border-radius: 6px;
        padding: 16px 18px;
        height: 100%;
        box-shadow: 0 1px 4px rgba(19, 41, 75, 0.06);
    }
    .patient-card-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        border-bottom: 1px solid #DFEFEF;
        padding-bottom: 8px;
        margin-bottom: 10px;
    }
    .patient-title {
        font-weight: 700 !important;
        font-size: 17.5px !important;
        color: #13294B !important;
    }
    .patient-tag {
        background-color: #E5F4F2 !important;
        color: #13294B !important;
        border: 1px solid #BFE3DF;
        font-size: 12.5px !important;
        font-weight: 600 !important;
        padding: 3px 8px;
        border-radius: 4px;
    }
    .patient-baseline {
        background-color: #F4FAFA !important;
        border-radius: 4px;
        padding: 7px 10px;
        font-size: 13.5px !important;
        font-weight: 600 !important;
        color: #13294B !important;
        margin-bottom: 12px;
    }
    .drug-table {
        width: 100%;
        border-collapse: collapse;
        margin-bottom: 12px;
        font-size: 14px !important;
    }
    .drug-table th {
        text-align: left;
        color: #365985 !important;
        font-size: 12.5px !important;
        font-weight: 600 !important;
        border-bottom: 1px solid #DFEFEF;
        padding: 5px 4px;
    }
    .drug-table td {
        padding: 6px 4px;
        font-size: 14px !important;
        border-bottom: 1px solid #F0F7F6;
        color: #1B365D !important;
    }
    .patient-note-box {
        background-color: #F7FCFB !important;
        border-left: 3px solid #45B2BD;
        padding: 10px 12px;
        font-size: 13.5px !important;
        line-height: 1.5 !important;
        color: #1B365D !important;
    }

    hr {
        border-color: #E0F0EE !important;
        margin-top: 16px !important;
        margin-bottom: 20px !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


def render_sidebar_logo(logo_path: Path):
    """Renders the Evidara logo inside a borderless pure-white pill card matching the tabs."""
    if logo_path.exists():
        b64 = base64.b64encode(logo_path.read_bytes()).decode("utf-8")
        st.markdown(
            f'<div class="sidebar-logo-box"><img src="data:image/png;base64,{b64}" alt="Evidara Health" /></div>',
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            '<div class="sidebar-logo-box"><span style="font-size: 20px; font-weight: 700; color: #13294B;">Evidara Health</span></div>',
            unsafe_allow_html=True,
        )


def render_kpi_card(col, label: str, value: str, delta: str):
    """Renders a crisp, explicitly sized KPI card."""
    with col:
        st.markdown(
            f"""
            <div class="kpi-card">
                <div class="kpi-label">{label}</div>
                <div class="kpi-value">{value}</div>
                <div class="kpi-delta">{delta}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )


def render_plot_section(filename: str, title: str, what_it_is: str, evidara_capability: str):
    """Renders a 2-column layout pairing each PNG with its dedicated explanation card."""
    col_img, col_txt = st.columns([1.35, 1], gap="large")
    with col_img:
        path = IMAGE_DIR / filename
        if path.exists():
            st.image(str(path), use_container_width=True)
        else:
            st.error(f"File not found: `{path.resolve()}`")
    with col_txt:
        st.markdown(
            f"""
            <div class="narrative-card">
                <div class="narrative-card-title">{title}</div>
                <p><span class="badge-label">What this plot shows:</span> {what_it_is}</p>
                <p><span class="badge-label">Bottom Line:</span> {evidara_capability}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
    st.divider()


# Ordered: T, AC, U, V, MEH, CATT
COHORT_TABS = [
    "Performant",
    "Calibrated",
    "Real-World Ready",
    "Decision Enhancing",
    "Beat the Hype"
]

if "selected_tab" not in st.session_state or st.session_state.selected_tab not in COHORT_TABS:
    st.session_state.selected_tab = COHORT_TABS[0]

# --- SIDEBAR WITH WHITE-FILLED LOGO & EQUAL-SIZE LEFT-ALIGNED WHITE PILL TABS ---
with st.sidebar:
    render_sidebar_logo(LOGO_PATH)

    for idx, tab_label in enumerate(COHORT_TABS):
        is_active = st.session_state.selected_tab == tab_label
        if st.button(
            tab_label,
            key=f"nav_tab_{idx}",
            type="primary" if is_active else "secondary",
            use_container_width=True,
        ):
            st.session_state.selected_tab = tab_label
            st.rerun()

selected_idx = COHORT_TABS.index(st.session_state.selected_tab)

# --- COMPACT TOP HEADER ---
st.markdown(
    """
    <div class="evidara-page-title">Evidara Health Predictive Modeling Suite</div>
    <div class="evidara-page-subtitle">Enhancing Clinical Decision Making</div>
    """,
    unsafe_allow_html=True,
)

# --- KPI BANNER ---
m1, m2, m3, m4 = st.columns(4, gap="medium")
render_kpi_card(m1, "Depth and Breadth", ">10'000 Patients", "RCT and Real-World")
render_kpi_card(m2, "Peak Performance", "0.95 AUROC", "Patient Durability")
render_kpi_card(m3, "Population Calibration", "1.02 Slope", "Visual Gain (Perfect = 1.00 Slope)")
render_kpi_card(m4, "Architecture Advantage", "+5 to +9 AUROC", "Statistics versus Hype")

st.divider()

# ==============================================================================
# TAB 1
# ==============================================================================
if selected_idx == 0:
    st.markdown(
        '<div class="evidara-section-title">Highly Performant Models Across Clinical Outcomes</div>',
        unsafe_allow_html=True,
    )

    render_plot_section(
        filename="moorfields_namd_roc.png",
        title="Held-Out ROC Curves Across Clinical Outcomes",
        what_it_is=(
            "Held-out ROC discrimination curves on an unseen 20% patient cohort across three clinical outcomes: vision gain (≥10 ETDRS letters year 2, AUROC = 0.854), vision maintenance (<15 letters lost year 2, AUROC = 0.885), and durability (≤3 injections year 2, AUROC = 0.818)."
        ),
        evidara_capability=(
            "Evidara’s predictive modeling architecture works across international cohorts with over 10'000 patients to deliver highly performant models that accurately predict a range of clinical outcomes."
        ),
    )

# ==============================================================================
# TAB 2
# ==============================================================================
elif selected_idx == 1:
    st.markdown(
        '<div class="evidara-section-title">Predictions That Match Reality</div>',
        unsafe_allow_html=True,
    )

    render_plot_section(
        filename="catt_w12_y1_cal.png",
        title="Predicted vs. Observed Probability Alignment",
        what_it_is=(
            "Compares out-of-fold predicted risk probabilities from Week 12 post-loading clinical and OCT status against actual observed 1-year event rates across deciles. Shows how closely our model's probability curve tracks the ideal 45 degree diagonal reference line."
        ),
        evidara_capability=(
            "Reliable probability calibration is non-negotiable for clinical decision support and payer risk-sharing; this is what Evidara models provide: when our model's predict a 70% probability of an outcome, that is the approximate percentage of patient who will experience it."
        ),
    )

# ==============================================================================
# TAB 3
# ==============================================================================
elif selected_idx == 2:
    st.markdown(
        '<div class="evidara-section-title">Real-World Clinical Outcomes Validation</div>',
        unsafe_allow_html=True,
    )

    render_plot_section(
        filename="moorfields_namd_durability.png",
        title="Year 2 Injection Burden Stratified by Predicted Durability",
        what_it_is=(
            "Maps Month 12 predicted low-burden probability (x-axis) against the actual number of anti-VEGF injections each eye received during Year 2 (y-axis, ±95% CI). "
            "The shaded region marks the Low-Burden Target Zone (≤3 injections/year)."
        ),
        evidara_capability=(
            "Translates statistical accuracy into direct healthcare economics. Eyes flagged below 10% durability required ~7–8 injections in Year 2, whereas eyes above a ~45–50% predicted probability dropped cleanly into the ≤3 injection zone. These data provide decision support for extension of dosing intervals for certain patients and may cut injection capacity bottlenecks."
        ),
    )

# ==============================================================================
# TAB 4
# ==============================================================================
elif selected_idx == 3:
    st.markdown(
        """
        <div class="evidara-section-title">Counterfactual Response Profiles by Baseline Phenotype</div>
        <div class="evidara-section-caption">Illustrative model-predicted probabilities of early anatomical drying and visual gain across anti-VEGF regimens for three representative baseline phenotypes to support clinician judgment.</div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown('<div style="height: 24px;"></div>', unsafe_allow_html=True)

    p_col1, p_col2, p_col3 = st.columns(3, gap="medium")

    with p_col1:
        st.markdown(
            """
            <div class="patient-card">
                <div class="patient-card-header">
                    <span class="patient-title">Patient A</span>
                    <span class="patient-tag">Severe Edema</span>
                </div>
                <div class="patient-baseline">CST: 580 µm &nbsp;|&nbsp; VA: 56 letters &nbsp;|&nbsp; SRF: Yes</div>
                <table class="drug-table">
                    <thead>
                        <tr><th>Regimen</th><th>Drying Prob.</th><th>Vision Gain Prob.</th></tr>
                    </thead>
                    <tbody>
                        <tr><td>Aflibercept</td><td>91.4%</td><td>77.4%</td></tr>
                        <tr><td>Ranibizumab</td><td>87.0%</td><td>50.2%</td></tr>
                        <tr><td>Bevacizumab</td><td>66.5%</td><td>55.6%</td></tr>
                    </tbody>
                </table>
                <div class="patient-note-box">
                    <span class="badge-label">Prognostic Spread:</span> Marked divergence across agents in severe edema with subretinal fluid—predicted visual gain spans 50.2%–77.4% and early drying spans 66.5%–91.4%.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with p_col2:
        st.markdown(
            """
            <div class="patient-card">
                <div class="patient-card-header">
                    <span class="patient-title">Patient B</span>
                    <span class="patient-tag">Mild Edema</span>
                </div>
                <div class="patient-baseline">CST: 365 µm &nbsp;|&nbsp; VA: 68 letters &nbsp;|&nbsp; SRF: No</div>
                <table class="drug-table">
                    <thead>
                        <tr><th>Regimen</th><th>Drying Prob.</th><th>Vision Gain Prob.</th></tr>
                    </thead>
                    <tbody>
                        <tr><td>Aflibercept</td><td>37.8%</td><td>28.5%</td></tr>
                        <tr><td>Ranibizumab</td><td>33.1%</td><td>24.9%</td></tr>
                        <tr><td>Bevacizumab</td><td>24.3%</td><td>25.5%</td></tr>
                    </tbody>
                </table>
                <div class="patient-note-box">
                    <span class="badge-label">Prognostic Spread:</span> Narrow functional separation across agents—predicted visual gain probabilities cluster tightly between 24.9% and 28.5% alongside modest relative drying rates (24.3%–37.8%).
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with p_col3:
        st.markdown(
            """
            <div class="patient-card">
                <div class="patient-card-header">
                    <span class="patient-title">Patient C</span>
                    <span class="patient-tag">Moderate Edema, Good VA</span>
                </div>
                <div class="patient-baseline">CST: 420 µm &nbsp;|&nbsp; VA: 76 letters &nbsp;|&nbsp; SRF: No</div>
                <table class="drug-table">
                    <thead>
                        <tr><th>Regimen</th><th>Drying Prob.</th><th>Vision Gain Prob.</th></tr>
                    </thead>
                    <tbody>
                        <tr><td>Aflibercept</td><td>45.2%</td><td>25.3%</td></tr>
                        <tr><td>Ranibizumab</td><td>37.6%</td><td>21.9%</td></tr>
                        <tr><td>Bevacizumab</td><td>23.9%</td><td>19.3%</td></tr>
                    </tbody>
                </table>
                <div class="patient-note-box">
                    <span class="badge-label">Prognostic Spread:</span> Ceiling-constrained baseline visual acuity (76 letters) yields tight functional probabilities (19.3%–25.3%), while predicted anatomical drying varies from 23.9% to 45.2% across regimens.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

# ==============================================================================
# TAB 5
# ==============================================================================
elif selected_idx == 4:
    st.markdown(
        '<div class="evidara-section-title">The Most Accurate, Not Most Hyped Models</div>',
        unsafe_allow_html=True,
    )

    render_plot_section(
        filename="catt_w12_y2_all_models_roc.png",
        title="Explainable AND More Performant Models",
        what_it_is=(
            "Out-of-fold ROC discrimination curves comparing statistical models (generalised estimating equations; GEE) against complex machine learning architectures (XGBoost and Neural Networks) when predicting Year 2 clinical outcomes from Week 12 post-loading data. Not only do statistical models provide transparent explainable results, they outperformed deep neural networks at every clinical outcome predicted here."
        ),
        evidara_capability=(
            "Throwing black-box neural networks at structured clinical data does not magically outperform rigorous, explainable and domain-grounded statistical modeling. Evidara selects the right architecture for the data rather than chasing AI hype."
        ),
    )