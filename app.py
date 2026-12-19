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
    initial_sidebar_state="expanded"
)

# =====================================================
# CUSTOM UNIFIED DARK MODE DESIGN
# =====================================================

st.markdown(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@500;600;700&display=swap');

:root {
    color-scheme: dark;
    --bg-canvas: #0B0F14;
    --bg-sidebar: #0E131A;
    --bg-card: #141A23;
    --bg-card-hover: #18202B;
    --bg-input: #0F141C;
    --bg-popover: #161D27;
    --border-subtle: #232D3B;
    --border-strong: #324054;
    --text-primary: #F8FAFC;
    --text-secondary: #CBD5E1;
    --text-muted: #8B9BB0;
    --teal: #14B8A6;
    --teal-bright: #2DD4BF;
    --teal-deep: #0F766E;
    --teal-soft: rgba(20, 184, 166, 0.14);
    --teal-border: rgba(45, 212, 191, 0.32);
    --risk-fg: #FCA5A5;
    --risk-accent: #EF4444;
    --risk-bg: rgba(239, 68, 68, 0.12);
    --risk-border: rgba(248, 113, 113, 0.36);
    --safe-fg: #6EE7B7;
    --safe-accent: #10B981;
    --safe-bg: rgba(16, 185, 129, 0.12);
    --safe-border: rgba(52, 211, 153, 0.36);
}

/* ---------- GLOBAL DARK CANVAS ---------- */
html, body, [class*="css"], .stApp {
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif !important;
    color-scheme: dark !important;
}

html, body, .stApp,
[data-testid="stAppViewContainer"],
[data-testid="stAppViewContainer"] > .main,
[data-testid="stMain"],
[data-testid="stMainBlockContainer"] {
    background-color: var(--bg-canvas) !important;
    color: var(--text-primary) !important;
}

.stApp {
    background:
        radial-gradient(circle at 12% 0%, rgba(20, 184, 166, 0.09), transparent 36%),
        radial-gradient(circle at 88% 4%, rgba(13, 148, 136, 0.06), transparent 32%),
        var(--bg-canvas) !important;
}

.block-container {
    max-width: 1480px;
    padding-top: 1.5rem;
    padding-bottom: 2.5rem;
    padding-left: 2rem;
    padding-right: 2rem;
}

/* Top header toolbar & sidebar toggle */
header[data-testid="stHeader"] {
    background-color: transparent !important;
}

header[data-testid="stHeader"] button,
[data-testid="collapsedControl"],
[data-testid="collapsedControl"] button,
[data-testid="stSidebarCollapseButton"] button {
    color: #CBD5E1 !important;
    background-color: transparent !important;
}

[data-testid="stToolbar"] {
    color: #94A3B8 !important;
}

/* Dark scrollbars */
::-webkit-scrollbar {
    width: 8px;
    height: 8px;
}

::-webkit-scrollbar-track {
    background: #0B0F14;
}

::-webkit-scrollbar-thumb {
    background: #273242;
    border-radius: 999px;
}

::-webkit-scrollbar-thumb:hover {
    background: #38475C;
}

/* ---------- SIDEBAR ---------- */
section[data-testid="stSidebar"],
section[data-testid="stSidebar"] > div,
[data-testid="stSidebarContent"] {
    background-color: var(--bg-sidebar) !important;
    color: var(--text-secondary) !important;
}

section[data-testid="stSidebar"] {
    border-right: 1px solid var(--border-subtle) !important;
}

section[data-testid="stSidebar"] > div {
    padding-top: 1.5rem;
    padding-left: 1.15rem;
    padding-right: 1.15rem;
}

section[data-testid="stSidebar"] .stMarkdown p,
section[data-testid="stSidebar"] .stMarkdown div,
section[data-testid="stSidebar"] label {
    color: var(--text-secondary);
}

.sb-brand {
    display: flex;
    align-items: center;
    gap: 12px;
    padding-bottom: 1.25rem;
    margin-bottom: 1.25rem;
    border-bottom: 1px solid var(--border-subtle);
}

.sb-logo {
    width: 40px;
    height: 40px;
    border-radius: 11px;
    background: linear-gradient(135deg, #14B8A6 0%, #0F766E 100%);
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 19px;
    color: #FFFFFF;
    box-shadow: 0 8px 20px rgba(20, 184, 166, 0.25);
    flex-shrink: 0;
}

.sb-title {
    font-size: 18px;
    font-weight: 800;
    color: #FFFFFF !important;
    letter-spacing: -0.02em;
    line-height: 1.15;
}

.sb-subtitle {
    font-size: 11px;
    color: var(--teal-bright) !important;
    font-weight: 600;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    margin-top: 2px;
}

.sb-label {
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    color: #64748B !important;
    margin: 1.2rem 0 0.55rem 0;
}

.sb-card {
    background: var(--bg-card);
    border: 1px solid var(--border-subtle);
    border-radius: 12px;
    padding: 13px 14px;
    margin-bottom: 10px;
}

.sb-status-row {
    display: flex;
    align-items: center;
    gap: 9px;
    font-size: 12.5px;
    font-weight: 600;
    color: #F1F5F9 !important;
}

.sb-dot {
    width: 8px;
    height: 8px;
    border-radius: 999px;
    background: #14B8A6;
    box-shadow: 0 0 0 4px rgba(20, 184, 166, 0.2);
    flex-shrink: 0;
}

.sb-muted {
    font-size: 12px;
    color: var(--text-muted) !important;
    margin-top: 6px;
    line-height: 1.5;
}

.sb-step {
    display: flex;
    align-items: flex-start;
    gap: 10px;
    padding: 9px 0;
    border-bottom: 1px solid #1E2733;
}

.sb-step:last-child {
    border-bottom: none;
    padding-bottom: 0;
}

.sb-step-num {
    font-family: 'JetBrains Mono', monospace;
    font-size: 10px;
    font-weight: 700;
    color: var(--teal-bright) !important;
    background: var(--teal-soft);
    border: 1px solid var(--teal-border);
    border-radius: 6px;
    padding: 2px 6px;
    margin-top: 1px;
    flex-shrink: 0;
}

.sb-step-title {
    font-size: 12.5px;
    font-weight: 600;
    color: #F1F5F9 !important;
    line-height: 1.25;
}

.sb-step-meta {
    font-size: 11px;
    color: var(--text-muted) !important;
    margin-top: 2px;
}

/* ---------- HERO HEADER ---------- */
.hero-shell {
    background:
        linear-gradient(135deg, rgba(20, 184, 166, 0.10) 0%, rgba(20, 26, 35, 0.0) 42%),
        var(--bg-card);
    border: 1px solid var(--border-subtle);
    border-left: 4px solid var(--teal);
    border-radius: 18px;
    padding: 28px 32px;
    margin-bottom: 24px;
    box-shadow: 0 14px 36px rgba(0, 0, 0, 0.35);
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 24px;
    flex-wrap: wrap;
}

.hero-title-group {
    display: flex;
    flex-direction: column;
    align-items: flex-start;
}

.hero-title {
    color: #FFFFFF !important;
    font-size: 36px !important;
    font-weight: 800 !important;
    letter-spacing: -0.035em !important;
    line-height: 1.12 !important;
    margin: 0 !important;
    padding: 0 !important;
    text-shadow: 0 2px 20px rgba(20, 184, 166, 0.16);
}

.hero-accent-line {
    width: 68px;
    height: 3.5px;
    border-radius: 999px;
    background: linear-gradient(90deg, #2DD4BF 0%, #0D9488 100%);
    margin-top: 12px;
    margin-bottom: 12px;
    box-shadow: 0 0 14px rgba(45, 212, 191, 0.45);
}

.hero-subtitle {
    color: #9FB0C4;
    font-size: 14.5px;
    font-weight: 400;
    line-height: 1.5;
    max-width: 620px;
}

.hero-stats {
    display: flex;
    gap: 10px;
    flex-wrap: wrap;
}

.hero-stat-pill {
    background: var(--bg-input);
    border: 1px solid var(--border-subtle);
    border-radius: 12px;
    padding: 11px 16px;
    min-width: 116px;
}

.hero-stat-label {
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 0.09em;
    text-transform: uppercase;
    color: #64748B;
}

.hero-stat-value {
    font-family: 'JetBrains Mono', monospace;
    font-size: 15px;
    font-weight: 700;
    color: var(--teal-bright);
    margin-top: 3px;
}

/* ---------- FORM WRAPPER & CARDS ---------- */
div[data-testid="stForm"] {
    border: none !important;
    padding: 0 !important;
    background: transparent !important;
}

div[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: var(--bg-card) !important;
    border: 1px solid var(--border-subtle) !important;
    border-radius: 16px !important;
    padding: 20px 22px !important;
    box-shadow: 0 10px 28px rgba(0, 0, 0, 0.28) !important;
}

.workspace-bar {
    display: flex;
    align-items: baseline;
    justify-content: space-between;
    margin-bottom: 12px;
    padding-bottom: 4px;
}

.workspace-title {
    color: var(--text-primary);
    font-size: 16.5px;
    font-weight: 700;
    letter-spacing: -0.02em;
}

.workspace-sub {
    color: var(--text-muted);
    font-size: 12.5px;
    font-weight: 500;
}

.card-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding-bottom: 13px;
    margin-bottom: 15px;
    border-bottom: 1px solid #1F2937;
}

.card-header-left {
    display: flex;
    align-items: center;
    gap: 11px;
}

.step-badge {
    font-family: 'JetBrains Mono', monospace;
    font-size: 11px;
    font-weight: 700;
    color: var(--teal-bright);
    background: var(--teal-soft);
    border: 1px solid var(--teal-border);
    border-radius: 8px;
    padding: 4px 8px;
    flex-shrink: 0;
}

.section-heading {
    color: #F8FAFC;
    font-size: 15.5px;
    font-weight: 700;
    letter-spacing: -0.01em;
    line-height: 1.2;
}

.section-description {
    color: var(--text-muted);
    font-size: 12px;
    margin-top: 2px;
}

.section-chip {
    font-family: 'JetBrains Mono', monospace;
    font-size: 10.5px;
    font-weight: 600;
    color: #9FB0C4;
    background: var(--bg-input);
    border: 1px solid var(--border-subtle);
    border-radius: 999px;
    padding: 3px 9px;
    white-space: nowrap;
}

/* ---------- ALL INPUT CONTROLS (DARK UNIFIED) ---------- */
div[data-testid="stWidgetLabel"],
div[data-testid="stWidgetLabel"] label,
div[data-testid="stWidgetLabel"] p {
    color: #CBD5E1 !important;
    font-size: 12.5px !important;
    font-weight: 600 !important;
    letter-spacing: 0.005em;
}

/* Selectbox, text input, number input containers */
div[data-baseweb="select"],
div[data-baseweb="select"] > div,
div[data-baseweb="input"],
div[data-baseweb="input"] > div,
div[data-baseweb="base-input"],
div[data-testid="stNumberInputContainer"] {
    background-color: var(--bg-input) !important;
    border-color: var(--border-strong) !important;
    color: var(--text-primary) !important;
}

div[data-baseweb="select"] > div,
div[data-baseweb="input"] > div,
div[data-testid="stNumberInputContainer"] {
    border-width: 1px !important;
    border-style: solid !important;
    border-radius: 9px !important;
    transition: border-color 0.15s ease, box-shadow 0.15s ease, background-color 0.15s ease;
}

/* Prevent inner white input backgrounds */
div[data-baseweb="input"] input,
div[data-baseweb="base-input"] input,
div[data-baseweb="select"] input,
div[data-testid="stNumberInput"] input,
div[data-testid="stTextInput"] input {
    background-color: transparent !important;
    color: var(--text-primary) !important;
    -webkit-text-fill-color: var(--text-primary) !important;
    caret-color: var(--teal-bright) !important;
    font-size: 13.5px !important;
    font-weight: 500 !important;
}

div[data-baseweb="select"] span,
div[data-baseweb="select"] div[value] {
    color: var(--text-primary) !important;
    font-size: 13.5px !important;
    font-weight: 500 !important;
}

/* Hover & focus states */
div[data-baseweb="select"] > div:hover,
div[data-baseweb="input"] > div:hover,
div[data-testid="stNumberInputContainer"]:hover {
    border-color: #4A5D78 !important;
    background-color: #121822 !important;
}

div[data-baseweb="select"] > div:focus-within,
div[data-baseweb="input"] > div:focus-within,
div[data-testid="stNumberInputContainer"]:focus-within {
    border-color: var(--teal) !important;
    background-color: #121822 !important;
    box-shadow: 0 0 0 3px rgba(20, 184, 166, 0.22) !important;
}

/* Selectbox dropdown icons */
div[data-baseweb="select"] svg {
    fill: #94A3B8 !important;
    color: #94A3B8 !important;
}

/* Number input +/- buttons */
div[data-baseweb="input"] button,
div[data-testid="stNumberInput"] button,
button[data-testid="stNumberInputStepDown"],
button[data-testid="stNumberInputStepUp"] {
    background-color: #161D28 !important;
    color: #CBD5E1 !important;
    border-color: var(--border-subtle) !important;
}

div[data-testid="stNumberInput"] button svg,
div[data-baseweb="input"] button svg {
    fill: #CBD5E1 !important;
    color: #CBD5E1 !important;
}

div[data-baseweb="input"] button:hover,
div[data-testid="stNumberInput"] button:hover,
button[data-testid="stNumberInputStepDown"]:hover,
button[data-testid="stNumberInputStepUp"]:hover {
    background-color: #1F2A38 !important;
    color: var(--teal-bright) !important;
}

div[data-testid="stNumberInput"] button:hover svg,
div[data-baseweb="input"] button:hover svg {
    fill: var(--teal-bright) !important;
    color: var(--teal-bright) !important;
}

/* ---------- DROPDOWN POPOVERS & MENUS (PORTAL LEVEL) ---------- */
div[data-baseweb="popover"],
div[data-baseweb="popover"] > div,
div[data-baseweb="popover"] > div > div,
div[data-baseweb="menu"],
ul[role="listbox"],
ul[data-baseweb="menu"] {
    background-color: var(--bg-popover) !important;
    color: var(--text-primary) !important;
    border-color: var(--border-strong) !important;
}

div[data-baseweb="popover"] {
    border-radius: 10px !important;
    box-shadow: 0 18px 40px rgba(0, 0, 0, 0.6) !important;
}

div[data-baseweb="popover"] li,
ul[role="listbox"] li,
li[role="option"],
li[data-baseweb="option"] {
    background-color: var(--bg-popover) !important;
    color: #E2E8F0 !important;
    font-size: 13.5px !important;
}

div[data-baseweb="popover"] li:hover,
ul[role="listbox"] li:hover,
li[role="option"]:hover,
li[data-baseweb="option"]:hover {
    background-color: #202B3A !important;
    color: #FFFFFF !important;
}

li[role="option"][aria-selected="true"],
li[data-baseweb="option"][aria-selected="true"] {
    background-color: rgba(20, 184, 166, 0.18) !important;
    color: var(--teal-bright) !important;
    font-weight: 600 !important;
}

/* ---------- PRIMARY ACTION BUTTON ---------- */
div.stButton > button,
div[data-testid="stFormSubmitButton"] > button {
    background: linear-gradient(135deg, #0D9488 0%, #0F766E 100%) !important;
    color: #FFFFFF !important;
    border: 1px solid rgba(45, 212, 191, 0.35) !important;
    border-radius: 11px !important;
    min-height: 52px !important;
    font-size: 15px !important;
    font-weight: 700 !important;
    letter-spacing: -0.01em !important;
    box-shadow: 0 10px 24px rgba(13, 148, 136, 0.28) !important;
    transition: transform 0.15s ease, box-shadow 0.15s ease, background 0.15s ease !important;
    margin-top: 6px;
}

div.stButton > button p,
div[data-testid="stFormSubmitButton"] > button p {
    color: #FFFFFF !important;
    font-weight: 700 !important;
}

div.stButton > button:hover,
div[data-testid="stFormSubmitButton"] > button:hover {
    background: linear-gradient(135deg, #14B8A6 0%, #0D9488 100%) !important;
    border-color: rgba(45, 212, 191, 0.55) !important;
    transform: translateY(-1px);
    box-shadow: 0 14px 28px rgba(20, 184, 166, 0.35) !important;
    color: #FFFFFF !important;
}

div.stButton > button:active,
div[data-testid="stFormSubmitButton"] > button:active {
    transform: translateY(0);
}

/* ---------- RESULT PANEL ---------- */
.result-badge-risk {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: var(--risk-fg);
    background: var(--risk-bg);
    border: 1px solid var(--risk-border);
    padding: 4px 10px;
    border-radius: 999px;
}

.result-badge-safe {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: var(--safe-fg);
    background: var(--safe-bg);
    border: 1px solid var(--safe-border);
    padding: 4px 10px;
    border-radius: 999px;
}

.result-badge-idle {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: var(--teal-bright);
    background: var(--teal-soft);
    border: 1px solid var(--teal-border);
    padding: 4px 10px;
    border-radius: 999px;
}

.gauge-wrap {
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    padding: 18px 8px 10px 8px;
}

.result-label {
    color: var(--text-muted);
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 0.08em;
    text-transform: uppercase;
}

.result-value {
    font-family: 'JetBrains Mono', monospace;
    color: var(--text-primary);
    font-size: 28px;
    font-weight: 700;
    letter-spacing: -0.02em;
    margin-top: 2px;
}

.result-caption {
    color: var(--text-secondary);
    font-size: 12.5px;
    line-height: 1.5;
    margin-top: 4px;
    text-align: center;
}

.idle-title {
    color: #F8FAFC;
    font-size: 17px;
    font-weight: 700;
    margin-top: 12px;
    text-align: center;
}

.idle-text {
    color: var(--text-muted);
    font-size: 13px;
    line-height: 1.55;
    text-align: center;
    max-width: 300px;
    margin: 6px auto 14px auto;
}

.idle-text strong {
    color: #E2E8F0;
}

.snapshot-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 9px;
    margin-top: 16px;
}

.snapshot-item {
    background: var(--bg-input);
    border: 1px solid var(--border-subtle);
    border-radius: 10px;
    padding: 9px 11px;
}

.snapshot-k {
    font-size: 10px;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: #64748B;
}

.snapshot-v {
    font-size: 13px;
    font-weight: 600;
    color: #F1F5F9;
    margin-top: 2px;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
}

.check-list {
    margin-top: 14px;
    border-top: 1px solid #1F2937;
    padding-top: 12px;
}

.check-row {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 8px 0;
    font-size: 12.5px;
    color: #CBD5E1;
    border-bottom: 1px dashed #253041;
}

.check-row:last-child {
    border-bottom: none;
}

.check-tag {
    font-family: 'JetBrains Mono', monospace;
    font-size: 11px;
    font-weight: 600;
    color: var(--teal-bright);
    background: var(--teal-soft);
    border: 1px solid var(--teal-border);
    border-radius: 6px;
    padding: 2px 7px;
}

/* Native alerts & progress bar (dark mode safe) */
div[data-testid="stAlert"] {
    border-radius: 11px !important;
    margin-top: 10px !important;
    margin-bottom: 8px !important;
}

div[data-testid="stAlert"] > div,
div[data-testid="stAlertContainer"] {
    border-radius: 11px !important;
    padding: 12px 14px !important;
    font-weight: 600 !important;
    font-size: 13.5px !important;
}

div[data-testid="stProgress"] {
    margin-top: 8px !important;
}

div[data-testid="stProgress"] > div > div,
div[data-testid="stProgress"] [role="progressbar"] {
    background-color: #1F2937 !important;
    border-radius: 999px !important;
    height: 9px !important;
}

div[data-testid="stProgress"] > div > div > div > div,
div[data-testid="stProgress"] [role="progressbar"] > div {
    border-radius: 999px !important;
    background-color: var(--teal) !important;
}

/* Horizontal dividers */
hr {
    border-color: var(--border-subtle) !important;
}

/* ---------- FOOTER ---------- */
.footer {
    text-align: center;
    color: #64748B;
    font-size: 12.5px;
    padding-top: 24px;
    padding-bottom: 6px;
    margin-top: 22px;
    border-top: 1px solid var(--border-subtle);
}

.footer strong {
    color: var(--teal-bright);
}
</style>
""",
    unsafe_allow_html=True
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
# SIDEBAR NAVIGATION
# =====================================================

with st.sidebar:
    st.markdown(
        """
<div class="sb-brand">
<div class="sb-logo">📊</div>
<div>
<div class="sb-title">ChurnIQ</div>
<div class="sb-subtitle">Retention Suite</div>
</div>
</div>

<div class="sb-label">Status</div>
<div class="sb-card">
<div class="sb-status-row"><span class="sb-dot"></span>Ready for Prediction</div>
<div class="sb-muted">Complete the customer details to evaluate churn risk in real time.</div>
</div>

<div class="sb-label">Input Workflow</div>
<div class="sb-card">
<div class="sb-step">
<div class="sb-step-num">01</div>
<div>
<div class="sb-step-title">Customer Profile</div>
<div class="sb-step-meta">Demographics &amp; core lines</div>
</div>
</div>
<div class="sb-step">
<div class="sb-step-num">02</div>
<div>
<div class="sb-step-title">Additional Services</div>
<div class="sb-step-meta">Security, support &amp; streaming</div>
</div>
</div>
<div class="sb-step">
<div class="sb-step-num">03</div>
<div>
<div class="sb-step-title">Billing &amp; Contract</div>
<div class="sb-step-meta">Terms, payment &amp; charges</div>
</div>
</div>
<div class="sb-step">
<div class="sb-step-num">04</div>
<div>
<div class="sb-step-title">Prediction Output</div>
<div class="sb-step-meta">Status &amp; churn probability</div>
</div>
</div>
</div>
""",
        unsafe_allow_html=True
    )

# =====================================================
# APPLICATION HEADER
# =====================================================

st.markdown(
    """
<div class="hero-shell">
<div class="hero-title-group">
<h1 class="hero-title">Customer Churn Prediction</h1>
<div class="hero-accent-line"></div>
<div class="hero-subtitle">Understand customer behavior, evaluate service subscriptions, and identify potential churn risks in a unified assessment workspace.</div>
</div>
<div class="hero-stats">
<div class="hero-stat-pill">
<div class="hero-stat-label">Inputs</div>
<div class="hero-stat-value">19 Fields</div>
</div>
<div class="hero-stat-pill">
<div class="hero-stat-label">Sections</div>
<div class="hero-stat-value">3 Groups</div>
</div>
<div class="hero-stat-pill">
<div class="hero-stat-label">Output</div>
<div class="hero-stat-value">Live Score</div>
</div>
</div>
</div>
""",
    unsafe_allow_html=True
)

# =====================================================
# MAIN TWO-COLUMN WORKSPACE
# =====================================================

form_col, result_col = st.columns([1.62, 1], gap="large")

with form_col:

    st.markdown(
        """
<div class="workspace-bar">
<div class="workspace-title">Customer Information</div>
<div class="workspace-sub">Complete the three sections below to generate a prediction</div>
</div>
""",
        unsafe_allow_html=True
    )

    with st.form("customer_form"):

        # SECTION 1: CUSTOMER PROFILE

        with st.container(border=True):

            st.markdown(
                """
<div class="card-header">
<div class="card-header-left">
<span class="step-badge">01</span>
<div>
<div class="section-heading">Customer Profile</div>
<div class="section-description">Personal information and core service usage</div>
</div>
</div>
<span class="section-chip">8 fields</span>
</div>
""",
                unsafe_allow_html=True
            )

            col1, col2, col3 = st.columns(3)

            with col1:
                gender = st.selectbox(
                    "Gender",
                    ["Female", "Male"]
                )

                senior_citizen = st.selectbox(
                    "Senior Citizen",
                    [0, 1],
                    format_func=lambda x: "Yes" if x == 1 else "No"
                )

                partner = st.selectbox(
                    "Partner",
                    ["Yes", "No"]
                )

            with col2:
                dependents = st.selectbox(
                    "Dependents",
                    ["Yes", "No"]
                )

                tenure = st.number_input(
                    "Tenure (Months)",
                    min_value=0,
                    max_value=100,
                    value=12
                )

                phone_service = st.selectbox(
                    "Phone Service",
                    ["Yes", "No"]
                )

            with col3:
                multiple_lines = st.selectbox(
                    "Multiple Lines",
                    ["No", "Yes", "No phone service"]
                )

                internet_service = st.selectbox(
                    "Internet Service",
                    ["DSL", "Fiber optic", "No"]
                )

        # SECTION 2: ADDITIONAL SERVICES

        with st.container(border=True):

            st.markdown(
                """
<div class="card-header">
<div class="card-header-left">
<span class="step-badge">02</span>
<div>
<div class="section-heading">Additional Services</div>
<div class="section-description">Add-on security, support, and streaming subscriptions</div>
</div>
</div>
<span class="section-chip">6 fields</span>
</div>
""",
                unsafe_allow_html=True
            )

            col1, col2, col3 = st.columns(3)

            service_options = [
                "No",
                "Yes",
                "No internet service"
            ]

            with col1:
                online_security = st.selectbox(
                    "Online Security",
                    service_options
                )

                online_backup = st.selectbox(
                    "Online Backup",
                    service_options
                )

            with col2:
                device_protection = st.selectbox(
                    "Device Protection",
                    service_options
                )

                tech_support = st.selectbox(
                    "Tech Support",
                    service_options
                )

            with col3:
                streaming_tv = st.selectbox(
                    "Streaming TV",
                    service_options
                )

                streaming_movies = st.selectbox(
                    "Streaming Movies",
                    service_options
                )

        # SECTION 3: BILLING AND CONTRACT

        with st.container(border=True):

            st.markdown(
                """
<div class="card-header">
<div class="card-header-left">
<span class="step-badge">03</span>
<div>
<div class="section-heading">Billing &amp; Contract</div>
<div class="section-description">Contract duration, payment method, and charge history</div>
</div>
</div>
<span class="section-chip">5 fields</span>
</div>
""",
                unsafe_allow_html=True
            )

            col1, col2, col3 = st.columns(3)

            with col1:
                contract = st.selectbox(
                    "Contract",
                    ["Month-to-month", "One year", "Two year"]
                )

                paperless_billing = st.selectbox(
                    "Paperless Billing",
                    ["Yes", "No"]
                )

            with col2:
                payment_method = st.selectbox(
                    "Payment Method",
                    [
                        "Electronic check",
                        "Mailed check",
                        "Bank transfer (automatic)",
                        "Credit card (automatic)"
                    ]
                )

                monthly_charges = st.number_input(
                    "Monthly Charges ($)",
                    min_value=0.0,
                    value=70.0,
                    step=1.0
                )

            with col3:
                total_charges = st.number_input(
                    "Total Charges ($)",
                    min_value=0.0,
                    value=840.0,
                    step=1.0
                )

        submitted = st.form_submit_button(
            "🔍 Predict Customer Churn",
            use_container_width=True
        )

# =====================================================
# PREDICTION LOGIC & RESULT CONSOLE
# =====================================================

with result_col:

    st.markdown(
        """
<div class="workspace-bar">
<div class="workspace-title">Prediction Result</div>
<div class="workspace-sub">Risk readout</div>
</div>
""",
        unsafe_allow_html=True
    )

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
            "TotalCharges": total_charges
        }

        customer_encoded = pd.DataFrame(
            0,
            index=[0],
            columns=feature_columns
        )

        numeric_features = [
            "SeniorCitizen",
            "tenure",
            "MonthlyCharges",
            "TotalCharges"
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
            "PaymentMethod"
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

        # =================================================
        # PREDICTION RESULT DISPLAY
        # =================================================

        if hasattr(model, "predict_proba"):

            probabilities = model.predict_proba(customer_encoded)[0]

            churn_probability = probabilities[
                list(model.classes_).index("Yes")
            ]

            probability_percentage = churn_probability * 100

            # Visual styling tokens derived strictly from prediction
            is_churn = prediction == "Yes"
            ring_color = "#EF4444" if is_churn else "#10B981"
            track_color = "rgba(239, 68, 68, 0.18)" if is_churn else "rgba(16, 185, 129, 0.18)"
            alert_bg = "rgba(239, 68, 68, 0.12)" if is_churn else "rgba(16, 185, 129, 0.12)"
            alert_border = "rgba(248, 113, 113, 0.36)" if is_churn else "rgba(52, 211, 153, 0.36)"
            alert_text = "#FCA5A5" if is_churn else "#6EE7B7"
            badge_html = (
                '<span class="result-badge-risk">● Churn Risk</span>'
                if is_churn
                else '<span class="result-badge-safe">● Likely Retained</span>'
            )
            circumference = 364.42
            clamped_prob = max(0.0, min(1.0, float(churn_probability)))
            dash_offset = circumference * (1.0 - clamped_prob)

            with st.container(border=True):

                st.markdown(
                    f"""
<style>
div[data-testid="stAlert"] > div,
div[data-testid="stAlertContainer"] {{
    background-color: {alert_bg} !important;
    border: 1px solid {alert_border} !important;
    color: {alert_text} !important;
}}
div[data-testid="stAlert"] p,
div[data-testid="stAlert"] div {{
    color: {alert_text} !important;
}}
div[data-testid="stAlert"] svg {{
    fill: {alert_text} !important;
    color: {alert_text} !important;
}}
div[data-testid="stProgress"] > div > div > div > div,
div[data-testid="stProgress"] [role="progressbar"] > div {{
    background-color: {ring_color} !important;
}}
</style>
<div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:4px;">
<div class="result-label">CUSTOMER STATUS</div>
{badge_html}
</div>
<div class="gauge-wrap">
<svg width="172" height="172" viewBox="0 0 140 140">
<circle cx="70" cy="70" r="58" fill="none" stroke="{track_color}" stroke-width="11" />
<circle cx="70" cy="70" r="58" fill="none" stroke="{ring_color}" stroke-width="11"
stroke-linecap="round"
stroke-dasharray="{circumference:.2f}"
stroke-dashoffset="{dash_offset:.2f}"
transform="rotate(-90 70 70)" />
<text x="70" y="67" text-anchor="middle" font-family="JetBrains Mono, monospace"
font-size="22" font-weight="700" fill="#F8FAFC">{probability_percentage:.2f}%</text>
<text x="70" y="86" text-anchor="middle" font-family="Inter, sans-serif"
font-size="8.5" font-weight="700" letter-spacing="0.9" fill="#8B9BB0">CHURN PROBABILITY</text>
</svg>
</div>
""",
                    unsafe_allow_html=True
                )

                if prediction == "Yes":

                    st.error(
                        "⚠️ This customer is likely to churn."
                    )

                    st.markdown(
                        '<div class="result-caption">Potential churn risk detected.</div>',
                        unsafe_allow_html=True
                    )

                else:

                    st.success(
                        "✅ This customer is likely to stay."
                    )

                    st.markdown(
                        '<div class="result-caption">Customer is predicted to stay.</div>',
                        unsafe_allow_html=True
                    )

                st.markdown(
                    f"""
<div style="display:flex; justify-content:space-between; align-items:baseline; margin-top:16px;">
<div class="result-label">CHURN PROBABILITY</div>
<div class="result-value" style="font-size:20px; color:{ring_color};">{probability_percentage:.2f}%</div>
</div>
""",
                    unsafe_allow_html=True
                )

                st.progress(float(churn_probability))

                st.markdown(
                    f"""
<div class="snapshot-grid">
<div class="snapshot-item">
<div class="snapshot-k">Contract</div>
<div class="snapshot-v">{contract}</div>
</div>
<div class="snapshot-item">
<div class="snapshot-k">Tenure</div>
<div class="snapshot-v">{tenure} months</div>
</div>
<div class="snapshot-item">
<div class="snapshot-k">Monthly Charges</div>
<div class="snapshot-v">&#36;{monthly_charges:,.2f}</div>
</div>
<div class="snapshot-item">
<div class="snapshot-k">Total Charges</div>
<div class="snapshot-v">&#36;{total_charges:,.2f}</div>
</div>
<div class="snapshot-item">
<div class="snapshot-k">Internet Service</div>
<div class="snapshot-v">{internet_service}</div>
</div>
<div class="snapshot-item">
<div class="snapshot-k">Payment Method</div>
<div class="snapshot-v" title="{payment_method}">{payment_method}</div>
</div>
</div>
""",
                    unsafe_allow_html=True
                )

        else:

            is_churn = prediction == "Yes"
            alert_bg = "rgba(239, 68, 68, 0.12)" if is_churn else "rgba(16, 185, 129, 0.12)"
            alert_border = "rgba(248, 113, 113, 0.36)" if is_churn else "rgba(52, 211, 153, 0.36)"
            alert_text = "#FCA5A5" if is_churn else "#6EE7B7"

            with st.container(border=True):

                st.markdown(
                    f"""
<style>
div[data-testid="stAlert"] > div,
div[data-testid="stAlertContainer"] {{
    background-color: {alert_bg} !important;
    border: 1px solid {alert_border} !important;
    color: {alert_text} !important;
}}
div[data-testid="stAlert"] p,
div[data-testid="stAlert"] div {{
    color: {alert_text} !important;
}}
</style>
<div class="result-label" style="margin-bottom:8px;">CUSTOMER STATUS</div>
""",
                    unsafe_allow_html=True
                )

                if prediction == "Yes":
                    st.error(
                        "⚠️ This customer is likely to churn."
                    )

                else:
                    st.success(
                        "✅ This customer is likely to stay."
                    )

                st.markdown(
                    f"""
<div class="snapshot-grid">
<div class="snapshot-item">
<div class="snapshot-k">Contract</div>
<div class="snapshot-v">{contract}</div>
</div>
<div class="snapshot-item">
<div class="snapshot-k">Tenure</div>
<div class="snapshot-v">{tenure} months</div>
</div>
<div class="snapshot-item">
<div class="snapshot-k">Monthly Charges</div>
<div class="snapshot-v">&#36;{monthly_charges:,.2f}</div>
</div>
<div class="snapshot-item">
<div class="snapshot-k">Total Charges</div>
<div class="snapshot-v">&#36;{total_charges:,.2f}</div>
</div>
</div>
""",
                    unsafe_allow_html=True
                )

    else:

        with st.container(border=True):

            st.markdown(
                """
<div style="display:flex; justify-content:space-between; align-items:center;">
<div class="result-label">ASSESSMENT PANEL</div>
<span class="result-badge-idle">● Awaiting Input</span>
</div>
<div class="gauge-wrap" style="padding-top:24px;">
<svg width="164" height="164" viewBox="0 0 140 140">
<circle cx="70" cy="70" r="58" fill="none" stroke="#263242" stroke-width="10" stroke-dasharray="6 6" />
<text x="70" y="68" text-anchor="middle" font-family="JetBrains Mono, monospace"
font-size="24" font-weight="700" fill="#64748B">--%</text>
<text x="70" y="86" text-anchor="middle" font-family="Inter, sans-serif"
font-size="8.5" font-weight="700" letter-spacing="0.9" fill="#64748B">CHURN PROBABILITY</text>
</svg>
</div>
<div class="idle-title">Ready to Score Customer</div>
<div class="idle-text">Review or update the customer attributes on the left, then click <strong>Predict Customer Churn</strong> to view status and risk probability here.</div>
<div class="check-list">
<div class="check-row">
<span>01 · Customer Profile</span>
<span class="check-tag">8 inputs</span>
</div>
<div class="check-row">
<span>02 · Additional Services</span>
<span class="check-tag">6 inputs</span>
</div>
<div class="check-row">
<span>03 · Billing &amp; Contract</span>
<span class="check-tag">5 inputs</span>
</div>
</div>
""",
                unsafe_allow_html=True
            )

# =====================================================
# FOOTER
# =====================================================

st.markdown(
    """
<div class="footer">
<strong>ChurnIQ</strong> · Customer Churn Prediction<br>
Built with Python, Scikit-learn and Streamlit
</div>
""",
    unsafe_allow_html=True
)
