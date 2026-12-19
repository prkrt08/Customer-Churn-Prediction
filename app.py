import streamlit as st
import pandas as pd
import joblib

# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="ChurnIQ | Customer Churn Prediction",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

# =====================================================
# DARK TEAL DESIGN SYSTEM (MATCHING REFERENCE LAYOUT)
# =====================================================

st.markdown(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@500;600;700&display=swap');

:root {
    --bg-app: #080E1A;
    --bg-panel: #101A2B;
    --bg-panel-elevated: #131F33;
    --bg-input: #0B1322;
    --border-subtle: #1E2D45;
    --border-hover: #2C4161;
    --teal-500: #14B8A6;
    --teal-400: #2DD4BF;
    --teal-300: #5EEAD4;
    --teal-soft: rgba(45, 212, 191, 0.12);
    --teal-border: rgba(45, 212, 191, 0.35);
    --coral-400: #FB7185;
    --coral-soft: rgba(251, 113, 133, 0.12);
    --coral-border: rgba(251, 113, 133, 0.35);
    --text-primary: #F1F5F9;
    --text-secondary: #94A3B8;
    --text-muted: #64748B;
}

html, body, .stApp, [class*="css"] {
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
}

.stApp {
    background-color: var(--bg-app);
    background-image: radial-gradient(circle at 82% 8%, rgba(20, 184, 166, 0.06) 0%, transparent 42%);
    color: var(--text-primary);
}

.block-container {
    max-width: 1280px;
    padding-top: 1.5rem;
    padding-bottom: 3rem;
}

header[data-testid="stHeader"] {
    background: transparent;
}

/* Force dark scrollbar styling */
::-webkit-scrollbar {
    width: 8px;
    height: 8px;
}

::-webkit-scrollbar-track {
    background: #080E1A;
}

::-webkit-scrollbar-thumb {
    background: #243550;
    border-radius: 999px;
}

::-webkit-scrollbar-thumb:hover {
    background: #334E73;
}

/* Permanent Navigation Sidebar */
section[data-testid="stSidebar"] {
    background-color: #0B1220;
    border-right: 1px solid var(--border-subtle);
    min-width: 245px;
    max-width: 265px;
}

section[data-testid="stSidebar"] > div:first-child {
    padding: 1.4rem 1rem 1.5rem 1rem;
}

section[data-testid="stSidebar"] hr {
    border-color: var(--border-subtle);
    margin: 1rem 0;
}

/* Sidebar collapse button subtle styling */
button[data-testid="stSidebarCollapseButton"],
button[data-testid="collapsedControl"] {
    color: var(--text-secondary) !important;
}

.brand-bar {
    display: flex;
    align-items: center;
    gap: 13px;
    padding: 2px 2px 18px 2px;
    border-bottom: 1px solid var(--border-subtle);
    margin-bottom: 18px;
}

.brand-icon {
    width: 38px;
    height: 38px;
    border-radius: 10px;
    background: linear-gradient(135deg, #14B8A6 0%, #0D9488 100%);
    display: flex;
    align-items: center;
    justify-content: center;
    box-shadow: 0 6px 18px rgba(20, 184, 166, 0.28);
    flex-shrink: 0;
}

.brand-wordmark {
    color: #FFFFFF;
    font-size: 19px;
    font-weight: 800;
    letter-spacing: 0.04em;
    text-transform: uppercase;
    line-height: 1;
}

.sidebar-panel-box {
    background-color: var(--bg-panel);
    border: 1px solid var(--border-subtle);
    border-radius: 14px;
    padding: 14px 12px 10px 12px;
    margin-top: 4px;
}

.sidebar-menu-label {
    color: #8395B0;
    font-size: 12px;
    font-weight: 600;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    padding: 2px 10px 10px 10px;
}

/* Style st.radio as clean sidebar navigation links */
section[data-testid="stSidebar"] div[data-testid="stRadio"] > label {
    display: none;
}

section[data-testid="stSidebar"] div[data-testid="stRadio"] div[role="radiogroup"] {
    display: flex;
    flex-direction: column;
    gap: 4px;
    background-color: var(--bg-panel);
    border: 1px solid var(--border-subtle);
    border-radius: 14px;
    padding: 12px 10px;
}

section[data-testid="stSidebar"] div[data-testid="stRadio"] div[role="radiogroup"]::before {
    content: "MENU";
    display: block;
    color: #8395B0;
    font-size: 12px;
    font-weight: 600;
    letter-spacing: 0.08em;
    padding: 4px 12px 10px 12px;
}

section[data-testid="stSidebar"] div[data-testid="stRadio"] label[data-baseweb="radio"] {
    margin: 0 !important;
    padding: 10px 12px !important;
    border-radius: 9px;
    cursor: pointer;
    border: 1px solid transparent;
    transition: background-color 0.15s ease, color 0.15s ease, border-color 0.15s ease;
}

section[data-testid="stSidebar"] div[data-testid="stRadio"] label[data-baseweb="radio"] > div:first-child {
    display: none !important;
}

section[data-testid="stSidebar"] div[data-testid="stRadio"] label[data-baseweb="radio"] p {
    color: #A3B3CA !important;
    font-size: 14.5px !important;
    font-weight: 500 !important;
    margin: 0 !important;
}

section[data-testid="stSidebar"] div[data-testid="stRadio"] label[data-baseweb="radio"]:hover {
    background-color: rgba(255, 255, 255, 0.04);
}

section[data-testid="stSidebar"] div[data-testid="stRadio"] label[data-baseweb="radio"]:hover p {
    color: #F1F5F9 !important;
}

section[data-testid="stSidebar"] div[data-testid="stRadio"] label[data-baseweb="radio"]:has(input:checked) {
    background-color: rgba(45, 212, 191, 0.10);
    border-color: rgba(45, 212, 191, 0.25);
    border-left: 3px solid var(--teal-400);
}

section[data-testid="stSidebar"] div[data-testid="stRadio"] label[data-baseweb="radio"]:has(input:checked) p {
    color: var(--teal-400) !important;
    font-weight: 600 !important;
}

.sb-info-card {
    background-color: var(--bg-panel);
    border: 1px solid var(--border-subtle);
    border-radius: 14px;
    padding: 14px 16px;
    margin-top: 16px;
}

.sb-info-title {
    color: #64748B;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    margin-bottom: 10px;
}

.sb-kv {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 6px 0;
    border-bottom: 1px solid rgba(30, 45, 69, 0.7);
    font-size: 12.5px;
}

.sb-kv:last-child {
    border-bottom: none;
    padding-bottom: 0;
}

.sb-k {
    color: #94A3B8;
}

.sb-v {
    color: #E2E8F0;
    font-family: 'JetBrains Mono', monospace;
    font-size: 11.5px;
    font-weight: 600;
}

.sb-dot-pill {
    display: inline-flex;
    align-items: center;
    gap: 7px;
    color: var(--teal-400);
    font-size: 12px;
    font-weight: 600;
    margin-top: 10px;
}

.sb-dot {
    width: 7px;
    height: 7px;
    border-radius: 999px;
    background-color: var(--teal-400);
    box-shadow: 0 0 0 3px rgba(45, 212, 191, 0.18);
}

/* Main Top Brand Header */
.top-header-line {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding-bottom: 18px;
    margin-bottom: 24px;
    border-bottom: 1px solid var(--border-subtle);
    flex-wrap: wrap;
    gap: 12px;
}

.top-header-left {
    display: flex;
    align-items: center;
    gap: 12px;
}

.top-header-title {
    color: #FFFFFF;
    font-size: 20px;
    font-weight: 800;
    letter-spacing: 0.05em;
    text-transform: uppercase;
}

.top-header-tag {
    color: var(--teal-400);
    background: var(--teal-soft);
    border: 1px solid var(--teal-border);
    border-radius: 999px;
    padding: 4px 12px;
    font-size: 11.5px;
    font-weight: 600;
    letter-spacing: 0.04em;
}

/* Page Title */
.page-heading {
    color: #FFFFFF;
    font-size: 28px;
    font-weight: 750;
    letter-spacing: -0.025em;
    margin: 0 0 18px 0;
    line-height: 1.2;
}

.page-subheading {
    color: var(--text-secondary);
    font-size: 14px;
    margin: -10px 0 20px 0;
}

/* Dark Panels matching reference */
.dark-panel {
    background-color: var(--bg-panel);
    border: 1px solid var(--border-subtle);
    border-radius: 14px;
    padding: 24px 26px;
    margin-bottom: 18px;
}

.dark-panel-label {
    color: #8395B0;
    font-size: 12.5px;
    font-weight: 600;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    margin-bottom: 10px;
}

.churn-prob-hero {
    color: var(--teal-400);
    font-size: 48px;
    font-weight: 750;
    letter-spacing: -0.02em;
    line-height: 1.05;
    font-family: 'Inter', 'JetBrains Mono', sans-serif;
}

.churn-prob-muted {
    color: #475569;
    font-size: 38px;
    font-weight: 700;
    line-height: 1.1;
}

.panel-hint {
    color: var(--text-secondary);
    font-size: 13.5px;
    margin-top: 8px;
}

.panel-card-title {
    color: #F1F5F9;
    font-size: 16.5px;
    font-weight: 650;
    margin: 0;
}

.panel-card-breadcrumb {
    color: #8395B0;
    font-size: 14px;
    margin-top: 4px;
    letter-spacing: 0.01em;
}

/* Streamlit Bordered Containers => Dark Panels */
div[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: var(--bg-panel);
    border: 1px solid var(--border-subtle);
    border-radius: 14px;
    padding: 20px 22px 16px 22px;
    transition: border-color 0.15s ease;
}

div[data-testid="stVerticalBlockBorderWrapper"]:hover {
    border-color: var(--border-hover);
}

/* Remove outer border on st.form */
div[data-testid="stForm"] {
    background: transparent !important;
    border: none !important;
    padding: 0 !important;
}

/* Dark Panel Section Header */
.section-header-row {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding-bottom: 12px;
    margin-bottom: 16px;
    border-bottom: 1px solid var(--border-subtle);
    flex-wrap: wrap;
    gap: 8px;
}

.section-heading {
    color: #F1F5F9;
    font-size: 16.5px;
    font-weight: 700;
    letter-spacing: -0.01em;
    margin: 0;
}

.section-description {
    color: #8395B0;
    font-size: 13px;
    margin-top: 2px;
}

.section-pill {
    color: var(--teal-400);
    background: var(--teal-soft);
    border: 1px solid var(--teal-border);
    font-family: 'JetBrains Mono', monospace;
    font-size: 11px;
    font-weight: 600;
    padding: 3px 9px;
    border-radius: 999px;
}

/* Dark Theme Form Labels & Inputs */
div[data-testid="stForm"] label,
div[data-testid="stForm"] div[data-testid="stWidgetLabel"] p {
    color: #CBD5E1 !important;
    font-size: 13px !important;
    font-weight: 500 !important;
}

div[data-testid="stForm"] div[data-baseweb="select"] > div,
div[data-testid="stForm"] div[data-baseweb="input"] > div {
    background-color: var(--bg-input) !important;
    border: 1px solid var(--border-subtle) !important;
    border-radius: 9px !important;
    color: #F1F5F9 !important;
    min-height: 42px;
}

div[data-testid="stForm"] div[data-baseweb="select"] > div:hover,
div[data-testid="stForm"] div[data-baseweb="input"] > div:hover {
    border-color: var(--border-hover) !important;
}

div[data-testid="stForm"] div[data-baseweb="select"] > div:focus-within,
div[data-testid="stForm"] div[data-baseweb="input"] > div:focus-within {
    border-color: var(--teal-400) !important;
    box-shadow: 0 0 0 2px rgba(45, 212, 191, 0.2) !important;
}

div[data-testid="stForm"] div[data-baseweb="select"] span,
div[data-testid="stForm"] div[data-baseweb="select"] svg,
div[data-testid="stForm"] input {
    color: #F1F5F9 !important;
    fill: #94A3B8 !important;
}

div[data-testid="stForm"] button[data-testid="stNumberInputStepDown"],
div[data-testid="stForm"] button[data-testid="stNumberInputStepUp"] {
    background-color: #131F33 !important;
    border-color: var(--border-subtle) !important;
    color: #CBD5E1 !important;
}

div[data-testid="stForm"] button[data-testid="stNumberInputStepDown"]:hover,
div[data-testid="stForm"] button[data-testid="stNumberInputStepUp"]:hover {
    background-color: #1B2B45 !important;
    color: var(--teal-400) !important;
}

/* BaseWeb dropdown popover menu portal (dark mode) */
div[data-baseweb="popover"] > div,
div[data-baseweb="popover"] ul[role="listbox"] {
    background-color: #101A2B !important;
    border: 1px solid #243550 !important;
    border-radius: 10px !important;
}

div[data-baseweb="popover"] li[role="option"] {
    color: #E2E8F0 !important;
    background-color: transparent !important;
}

div[data-baseweb="popover"] li[role="option"]:hover,
div[data-baseweb="popover"] li[aria-selected="true"] {
    background-color: rgba(45, 212, 191, 0.14) !important;
    color: #2DD4BF !important;
}

/* Primary Buttons (Teal accent) */
div.stButton > button,
div[data-testid="stFormSubmitButton"] > button {
    background: linear-gradient(135deg, #14B8A6 0%, #0D9488 100%) !important;
    color: #042F2E !important;
    border: 1px solid rgba(94, 234, 212, 0.4) !important;
    border-radius: 10px !important;
    min-height: 48px !important;
    font-size: 15px !important;
    font-weight: 700 !important;
    letter-spacing: -0.01em !important;
    transition: all 0.15s ease !important;
    box-shadow: 0 8px 22px -6px rgba(20, 184, 166, 0.45) !important;
}

div.stButton > button:hover,
div[data-testid="stFormSubmitButton"] > button:hover {
    background: linear-gradient(135deg, #2DD4BF 0%, #14B8A6 100%) !important;
    color: #042F2E !important;
    transform: translateY(-1px);
    box-shadow: 0 12px 26px -6px rgba(45, 212, 191, 0.55) !important;
}

/* Result Cards & Badges */
.status-pill {
    display: inline-flex;
    align-items: center;
    gap: 7px;
    padding: 6px 13px;
    border-radius: 999px;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 0.05em;
    text-transform: uppercase;
    margin-bottom: 12px;
}

.pill-churn {
    background-color: var(--coral-soft);
    border: 1px solid var(--coral-border);
    color: var(--coral-400);
}

.pill-stay {
    background-color: var(--teal-soft);
    border: 1px solid var(--teal-border);
    color: var(--teal-400);
}

.result-headline {
    font-size: 20px;
    font-weight: 700;
    line-height: 1.35;
    margin: 0;
}

.result-sub {
    color: var(--text-secondary);
    font-size: 14px;
    margin-top: 6px;
}

.result-label {
    color: #8395B0;
    font-size: 12px;
    font-weight: 600;
    letter-spacing: 0.08em;
    text-transform: uppercase;
}

.result-value {
    color: var(--teal-400);
    font-size: 40px;
    font-weight: 750;
    margin-top: 8px;
    margin-bottom: 12px;
    letter-spacing: -0.02em;
    line-height: 1.1;
}

/* Progress bar styling */
div[data-testid="stProgress"] > div > div {
    background-color: #1E2D45 !important;
    border-radius: 999px !important;
    height: 10px !important;
}

div[data-testid="stProgress"] > div > div > div {
    background-color: var(--teal-400) !important;
    border-radius: 999px !important;
}

/* Overview Summary Grid */
.grid-3 {
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 14px;
    margin-top: 16px;
}

.grid-4 {
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    gap: 12px;
    margin-top: 14px;
}

.mini-panel {
    background-color: var(--bg-input);
    border: 1px solid var(--border-subtle);
    border-radius: 11px;
    padding: 14px 16px;
}

.mini-label {
    color: #8395B0;
    font-size: 11px;
    font-weight: 600;
    letter-spacing: 0.07em;
    text-transform: uppercase;
}

.mini-value {
    color: #F1F5F9;
    font-size: 18px;
    font-weight: 700;
    margin-top: 5px;
    font-family: 'JetBrains Mono', monospace;
}

.mini-desc {
    color: #64748B;
    font-size: 12px;
    margin-top: 4px;
}

/* Divider */
hr {
    border-color: var(--border-subtle) !important;
}

/* Footer */
.footer {
    text-align: center;
    color: #64748B;
    font-size: 12.5px;
    line-height: 1.7;
    padding-top: 26px;
    padding-bottom: 10px;
    margin-top: 28px;
    border-top: 1px solid var(--border-subtle);
}

.footer strong {
    color: #94A3B8;
}

@media (max-width: 900px) {
    .grid-3, .grid-4 {
        grid-template-columns: repeat(2, minmax(0, 1fr));
    }
    .churn-prob-hero {
        font-size: 38px;
    }
}
</style>
    """,
    unsafe_allow_html=True,
)

# =====================================================
# LOAD TRAINED MODEL
# =====================================================

@st.cache_resource
def load_model():
    model = joblib.load("customer_churn_model.pkl")
    feature_columns = joblib.load("feature_columns.pkl")
    return model, feature_columns


model, feature_columns = load_model()

# =====================================================
# UI NAVIGATION STATE (PRESENTATION ONLY)
# =====================================================

if "nav_page" not in st.session_state:
    st.session_state["nav_page"] = "Predict"

if "last_result" not in st.session_state:
    st.session_state["last_result"] = None

# =====================================================
# PERMANENT NAVIGATION SIDEBAR
# =====================================================

with st.sidebar:
    st.markdown(
        """
<div class="brand-bar">
<div class="brand-icon">
<svg width="21" height="21" viewBox="0 0 24 24" fill="none" stroke="#042F2E" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round">
<rect x="3" y="3" width="18" height="18" rx="3"></rect>
<path d="M7 15l3-3 3 2 4-5"></path>
</svg>
</div>
<div class="brand-wordmark">CHURNIQ</div>
</div>
        """,
        unsafe_allow_html=True,
    )

    selected_page = st.radio(
        "MENU",
        ["Overview", "Predict", "About"],
        key="nav_page",
        label_visibility="collapsed",
    )

    st.markdown(
        """
<div class="sb-info-card">
<div class="sb-info-title">Model Status</div>
<div class="sb-kv">
<span class="sb-k">Features</span>
<span class="sb-v">19</span>
</div>
<div class="sb-kv">
<span class="sb-k">Encoded Cols</span>
<span class="sb-v">__FEAT_COUNT__</span>
</div>
<div class="sb-kv">
<span class="sb-k">Classes</span>
<span class="sb-v">Yes / No</span>
</div>
<div class="sb-dot-pill">
<span class="sb-dot"></span>
Model Loaded
</div>
</div>
        """.replace("__FEAT_COUNT__", str(len(feature_columns))),
        unsafe_allow_html=True,
    )

# =====================================================
# APPLICATION HEADER
# =====================================================

st.markdown(
    """
<div class="top-header-line">
<div class="top-header-left">
<div class="brand-icon">
<svg width="21" height="21" viewBox="0 0 24 24" fill="none" stroke="#042F2E" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round">
<rect x="3" y="3" width="18" height="18" rx="3"></rect>
<path d="M7 15l3-3 3 2 4-5"></path>
</svg>
</div>
<div class="top-header-title">CHURNIQ</div>
</div>
<div class="top-header-tag">Customer Churn Prediction</div>
</div>
    """,
    unsafe_allow_html=True,
)

# =====================================================
# PAGE 1: OVERVIEW (PRESENTATION SUMMARY)
# =====================================================

if selected_page == "Overview":

    st.markdown(
        '<div class="page-heading">Customer risk analysis</div>',
        unsafe_allow_html=True,
    )

    last_result = st.session_state["last_result"]

    if last_result is not None and last_result["probability_percentage"] is not None:
        prob_display = f'{last_result["probability_percentage"]:.1f}%'
        prob_note = (
            "Latest prediction: likely to churn."
            if last_result["prediction"] == "Yes"
            else "Latest prediction: likely to stay."
        )
        prob_html = f'<div class="churn-prob-hero">{prob_display}</div>'
        pill_cls = "pill-churn" if last_result["prediction"] == "Yes" else "pill-stay"
        pill_txt = (
            "⚠️ Likely to Churn"
            if last_result["prediction"] == "Yes"
            else "✅ Likely to Stay"
        )
        status_pill_html = f'<div class="status-pill {pill_cls}" style="margin-top:12px;margin-bottom:0;">{pill_txt}</div>'
    elif last_result is not None:
        prob_html = '<div class="churn-prob-muted">Predicted</div>'
        prob_note = (
            "This customer is likely to churn."
            if last_result["prediction"] == "Yes"
            else "This customer is likely to stay."
        )
        status_pill_html = ""
    else:
        prob_html = '<div class="churn-prob-muted">—</div>'
        prob_note = "Run a prediction in the Predict tab to view the customer's churn probability."
        status_pill_html = ""

    st.markdown(
        f'<div class="dark-panel">'
        f'<div class="dark-panel-label">CHURN PROBABILITY</div>'
        f'{prob_html}'
        f'<div class="panel-hint">{prob_note}</div>'
        f'{status_pill_html}'
        f'</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        """
<div class="dark-panel">
<div class="panel-card-title">Customer details</div>
<div class="panel-card-breadcrumb">Profile &middot; Services &middot; Billing</div>
<div class="grid-3">
<div class="mini-panel">
<div class="mini-label">01 &middot; Profile</div>
<div class="mini-value">8 Fields</div>
<div class="mini-desc">Demographics, tenure, phone &amp; internet.</div>
</div>
<div class="mini-panel">
<div class="mini-label">02 &middot; Services</div>
<div class="mini-value">6 Fields</div>
<div class="mini-desc">Security, backup, support &amp; streaming.</div>
</div>
<div class="mini-panel">
<div class="mini-label">03 &middot; Billing</div>
<div class="mini-value">5 Fields</div>
<div class="mini-desc">Contract, payment &amp; charge totals.</div>
</div>
</div>
</div>
        """,
        unsafe_allow_html=True,
    )

    def _go_to_predict():
        st.session_state["nav_page"] = "Predict"

    col_cta, _ = st.columns([1, 2.2])
    with col_cta:
        st.button(
            "Open Prediction Form →",
            use_container_width=True,
            on_click=_go_to_predict,
        )

# =====================================================
# PAGE 2: PREDICT (ORIGINAL FORM & ML LOGIC)
# =====================================================

elif selected_page == "Predict":

    st.markdown(
        '<div class="page-heading">Customer risk analysis</div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        '<div class="page-subheading">Enter customer details below to generate a churn prediction.</div>',
        unsafe_allow_html=True,
    )

    with st.form("customer_form"):

        # SECTION 1: CUSTOMER PROFILE

        with st.container(border=True):

            st.markdown(
                """
<div class="section-header-row">
<div>
<div class="section-heading">Customer Profile</div>
<div class="section-description">Personal information and service usage.</div>
</div>
<div class="section-pill">01 &middot; Profile</div>
</div>
                """,
                unsafe_allow_html=True,
            )

            col1, col2, col3 = st.columns(3)

            with col1:
                gender = st.selectbox(
                    "Gender",
                    ["Female", "Male"],
                )

                senior_citizen = st.selectbox(
                    "Senior Citizen",
                    [0, 1],
                    format_func=lambda x: "Yes" if x == 1 else "No",
                )

                partner = st.selectbox(
                    "Partner",
                    ["Yes", "No"],
                )

            with col2:
                dependents = st.selectbox(
                    "Dependents",
                    ["Yes", "No"],
                )

                tenure = st.number_input(
                    "Tenure (Months)",
                    min_value=0,
                    max_value=100,
                    value=12,
                )

                phone_service = st.selectbox(
                    "Phone Service",
                    ["Yes", "No"],
                )

            with col3:
                multiple_lines = st.selectbox(
                    "Multiple Lines",
                    ["No", "Yes", "No phone service"],
                )

                internet_service = st.selectbox(
                    "Internet Service",
                    ["DSL", "Fiber optic", "No"],
                )

        st.write("")

        # SECTION 2: ADDITIONAL SERVICES

        with st.container(border=True):

            st.markdown(
                """
<div class="section-header-row">
<div>
<div class="section-heading">Additional Services</div>
<div class="section-description">Select the services subscribed to by the customer.</div>
</div>
<div class="section-pill">02 &middot; Services</div>
</div>
                """,
                unsafe_allow_html=True,
            )

            col1, col2, col3 = st.columns(3)

            service_options = [
                "No",
                "Yes",
                "No internet service",
            ]

            with col1:
                online_security = st.selectbox(
                    "Online Security",
                    service_options,
                )

                online_backup = st.selectbox(
                    "Online Backup",
                    service_options,
                )

            with col2:
                device_protection = st.selectbox(
                    "Device Protection",
                    service_options,
                )

                tech_support = st.selectbox(
                    "Tech Support",
                    service_options,
                )

            with col3:
                streaming_tv = st.selectbox(
                    "Streaming TV",
                    service_options,
                )

                streaming_movies = st.selectbox(
                    "Streaming Movies",
                    service_options,
                )

        st.write("")

        # SECTION 3: BILLING AND CONTRACT

        with st.container(border=True):

            st.markdown(
                """
<div class="section-header-row">
<div>
<div class="section-heading">Billing &amp; Contract</div>
<div class="section-description">Provide the customer's payment and billing details.</div>
</div>
<div class="section-pill">03 &middot; Billing</div>
</div>
                """,
                unsafe_allow_html=True,
            )

            col1, col2, col3 = st.columns(3)

            with col1:
                contract = st.selectbox(
                    "Contract",
                    ["Month-to-month", "One year", "Two year"],
                )

                paperless_billing = st.selectbox(
                    "Paperless Billing",
                    ["Yes", "No"],
                )

            with col2:
                payment_method = st.selectbox(
                    "Payment Method",
                    [
                        "Electronic check",
                        "Mailed check",
                        "Bank transfer (automatic)",
                        "Credit card (automatic)",
                    ],
                )

                monthly_charges = st.number_input(
                    "Monthly Charges ($)",
                    min_value=0.0,
                    value=70.0,
                    step=1.0,
                )

            with col3:
                total_charges = st.number_input(
                    "Total Charges ($)",
                    min_value=0.0,
                    value=840.0,
                    step=1.0,
                )

        st.write("")

        submitted = st.form_submit_button(
            "🔍 Predict Customer Churn",
            use_container_width=True,
        )

    # =================================================
    # PREDICTION LOGIC (UNCHANGED)
    # =================================================

    if submitted:

        customer = {
            "gender": gender,
            "SeniorCitizen": senior_citizen,
            "Partner": partner,
            "Dependents": dependents,
            "tenure": tenure,
            "PhoneService": phone_service,
            "MultipleLines": multiple_lines,
            "InternetService": internet_service,
            "OnlineSecurity": online_security,
            "OnlineBackup": online_backup,
            "DeviceProtection": device_protection,
            "TechSupport": tech_support,
            "StreamingTV": streaming_tv,
            "StreamingMovies": streaming_movies,
            "Contract": contract,
            "PaperlessBilling": paperless_billing,
            "PaymentMethod": payment_method,
            "MonthlyCharges": monthly_charges,
            "TotalCharges": total_charges,
        }

        customer_encoded = pd.DataFrame(
            0,
            index=[0],
            columns=feature_columns,
        )

        numeric_features = [
            "SeniorCitizen",
            "tenure",
            "MonthlyCharges",
            "TotalCharges",
        ]

        categorical_features = [
            "gender",
            "Partner",
            "Dependents",
            "PhoneService",
            "MultipleLines",
            "InternetService",
            "OnlineSecurity",
            "OnlineBackup",
            "DeviceProtection",
            "TechSupport",
            "StreamingTV",
            "StreamingMovies",
            "Contract",
            "PaperlessBilling",
            "PaymentMethod",
        ]

        # Add numerical values

        for feature in numeric_features:
            customer_encoded[feature] = customer[feature]

        # Add categorical values

        for feature in categorical_features:

            for column in feature_columns:

                prefix = feature + "_"

                if column.startswith(prefix):

                    category = column[len(prefix):]

                    if customer[feature] == category:
                        customer_encoded.at[0, column] = 1

        # Generate prediction

        prediction = model.predict(customer_encoded)[0]

        # =============================================
        # PREDICTION RESULT
        # =============================================

        st.write("")
        st.divider()

        st.markdown(
            '<div class="page-heading" style="font-size:22px;margin-bottom:14px;">Prediction Result</div>',
            unsafe_allow_html=True,
        )

        if hasattr(model, "predict_proba"):

            probabilities = model.predict_proba(customer_encoded)[0]

            churn_probability = probabilities[
                list(model.classes_).index("Yes")
            ]

            probability_percentage = churn_probability * 100

            st.session_state["last_result"] = {
                "prediction": prediction,
                "churn_probability": float(churn_probability),
                "probability_percentage": float(probability_percentage),
            }

            with st.container(border=True):

                col1, col2 = st.columns([1.4, 1])

                with col1:

                    st.markdown(
                        '<div class="result-label">CUSTOMER STATUS</div>',
                        unsafe_allow_html=True,
                    )

                    if prediction == "Yes":

                        st.markdown(
                            """
<div style="margin-top:12px;">
<div class="status-pill pill-churn">Churn Risk</div>
<div class="result-headline" style="color:#FB7185;">⚠️ This customer is likely to churn.</div>
<div class="result-sub">Potential churn risk detected.</div>
</div>
                            """,
                            unsafe_allow_html=True,
                        )

                    else:

                        st.markdown(
                            """
<div style="margin-top:12px;">
<div class="status-pill pill-stay">Predicted Stay</div>
<div class="result-headline" style="color:#2DD4BF;">✅ This customer is likely to stay.</div>
<div class="result-sub">Customer is predicted to stay.</div>
</div>
                            """,
                            unsafe_allow_html=True,
                        )

                with col2:

                    st.markdown(
                        '<div class="result-label">CHURN PROBABILITY</div>',
                        unsafe_allow_html=True,
                    )

                    st.markdown(
                        f'<div class="result-value">{probability_percentage:.2f}%</div>',
                        unsafe_allow_html=True,
                    )

                    st.progress(float(churn_probability))

            st.markdown(
                f"""
<div class="dark-panel" style="margin-top:16px;padding:18px 22px;">
<div class="panel-card-title">Customer details</div>
<div class="panel-card-breadcrumb">Profile &middot; Services &middot; Billing</div>
<div class="grid-4">
<div class="mini-panel">
<div class="mini-label">Contract</div>
<div class="mini-value" style="font-size:15px;">{contract}</div>
</div>
<div class="mini-panel">
<div class="mini-label">Tenure</div>
<div class="mini-value" style="font-size:15px;">{tenure} Months</div>
</div>
<div class="mini-panel">
<div class="mini-label">Monthly Charges</div>
<div class="mini-value" style="font-size:15px;">${monthly_charges:,.2f}</div>
</div>
<div class="mini-panel">
<div class="mini-label">Total Charges</div>
<div class="mini-value" style="font-size:15px;">${total_charges:,.2f}</div>
</div>
</div>
</div>
                """,
                unsafe_allow_html=True,
            )

        else:

            st.session_state["last_result"] = {
                "prediction": prediction,
                "churn_probability": None,
                "probability_percentage": None,
            }

            with st.container(border=True):

                st.markdown(
                    '<div class="result-label">CUSTOMER STATUS</div>',
                    unsafe_allow_html=True,
                )

                if prediction == "Yes":
                    st.markdown(
                        """
<div style="margin-top:12px;">
<div class="status-pill pill-churn">Churn Risk</div>
<div class="result-headline" style="color:#FB7185;">⚠️ This customer is likely to churn.</div>
</div>
                        """,
                        unsafe_allow_html=True,
                    )

                else:
                    st.markdown(
                        """
<div style="margin-top:12px;">
<div class="status-pill pill-stay">Predicted Stay</div>
<div class="result-headline" style="color:#2DD4BF;">✅ This customer is likely to stay.</div>
</div>
                        """,
                        unsafe_allow_html=True,
                    )

# =====================================================
# PAGE 3: ABOUT (INFORMATION ONLY)
# =====================================================

elif selected_page == "About":

    st.markdown(
        '<div class="page-heading">About ChurnIQ</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        """
<div class="dark-panel">
<div class="dark-panel-label">APPLICATION OVERVIEW</div>
<div class="panel-card-title">Customer Churn Prediction</div>
<div class="panel-hint" style="margin-top:10px;line-height:1.65;">
Understand customer behavior and identify potential churn risks using a trained machine learning model loaded from <code style="color:#2DD4BF;background:#0B1322;padding:2px 6px;border-radius:5px;">customer_churn_model.pkl</code> with column alignment from <code style="color:#2DD4BF;background:#0B1322;padding:2px 6px;border-radius:5px;">feature_columns.pkl</code>.
</div>
</div>
<div class="dark-panel">
<div class="dark-panel-label">TECHNICAL STACK</div>
<div class="grid-3">
<div class="mini-panel">
<div class="mini-label">Language</div>
<div class="mini-value" style="font-size:16px;">Python</div>
</div>
<div class="mini-panel">
<div class="mini-label">ML Framework</div>
<div class="mini-value" style="font-size:16px;">Scikit-learn</div>
</div>
<div class="mini-panel">
<div class="mini-label">Interface</div>
<div class="mini-value" style="font-size:16px;">Streamlit</div>
</div>
</div>
</div>
<div class="dark-panel">
<div class="dark-panel-label">INPUT SCHEMA</div>
<div class="panel-card-title">19 Customer Features</div>
<div class="panel-card-breadcrumb">Profile (8) &middot; Services (6) &middot; Billing (5)</div>
</div>
        """,
        unsafe_allow_html=True,
    )

# =====================================================
# FOOTER
# =====================================================

st.markdown(
    """
<div class="footer">
<strong>Customer Churn Prediction</strong> | Machine Learning Project<br>
Built with Python, Scikit-learn and Streamlit
</div>
    """,
    unsafe_allow_html=True,
)
