import html
import joblib
import pandas as pd
import streamlit as st

# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="CHURNIQ | Customer Churn Prediction",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

# =====================================================
# CONSTANTS
# =====================================================

NAV_PAGES = [
    "Overview",
    "Customer Prediction",
    "Model Insights",
    "About Project",
]

NUMERIC_FEATURES = [
    "SeniorCitizen",
    "tenure",
    "MonthlyCharges",
    "TotalCharges",
]

CATEGORICAL_FEATURES = [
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

INTERNET_ADDON_FEATURES = [
    ("OnlineSecurity", "Online Security"),
    ("OnlineBackup", "Online Backup"),
    ("DeviceProtection", "Device Protection"),
    ("TechSupport", "Tech Support"),
    ("StreamingTV", "Streaming TV"),
    ("StreamingMovies", "Streaming Movies"),
]

# Actual test performance metrics reported for the trained Random Forest model
MODEL_METRICS = [
    ("Accuracy", "77.47%", 77.47, "Overall correct predictions on 2,113 test rows."),
    ("Churn Precision", "56%", 56.0, "Share of flagged churners who actually churned."),
    ("Churn Recall", "75%", 75.0, "Share of actual churners successfully detected."),
    ("Churn F1 Score", "64%", 64.0, "Harmonic mean of churn precision and recall."),
]

FEATURE_DISPLAY_NAMES = {
    "tenure": "Tenure (Months)",
    "TotalCharges": "Total Charges",
    "MonthlyCharges": "Monthly Charges",
    "SeniorCitizen": "Senior Citizen",
    "Contract_Two year": "Contract: Two Year",
    "Contract_One year": "Contract: One Year",
    "InternetService_Fiber optic": "Internet: Fiber Optic",
    "InternetService_No": "Internet: None",
    "PaymentMethod_Electronic check": "Payment: Electronic Check",
    "PaymentMethod_Mailed check": "Payment: Mailed Check",
    "PaymentMethod_Credit card (automatic)": "Payment: Credit Card (Auto)",
    "OnlineSecurity_Yes": "Online Security: Yes",
    "OnlineBackup_Yes": "Online Backup: Yes",
    "DeviceProtection_Yes": "Device Protection: Yes",
    "TechSupport_Yes": "Tech Support: Yes",
    "StreamingTV_Yes": "Streaming TV: Yes",
    "StreamingMovies_Yes": "Streaming Movies: Yes",
    "PaperlessBilling_Yes": "Paperless Billing: Yes",
    "Partner_Yes": "Partner: Yes",
    "Dependents_Yes": "Dependents: Yes",
    "PhoneService_Yes": "Phone Service: Yes",
    "MultipleLines_Yes": "Multiple Lines: Yes",
    "MultipleLines_No phone service": "Multiple Lines: No Phone",
    "gender_Male": "Gender: Male",
}

# =====================================================
# MODERN DARK SIDEBAR DESIGN SYSTEM (LAYOUT E)
# =====================================================


def inject_styles() -> None:
    """Inject custom dark navy/teal SaaS styling."""
    st.markdown(
        """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@500;600;700&display=swap');

:root {
    --bg-app: #080E1A;
    --bg-sidebar: #0B1220;
    --bg-panel: #101A2B;
    --bg-panel-elevated: #131F33;
    --bg-input: #0B1322;
    --border-subtle: #1E2D45;
    --border-hover: #2C4161;
    --teal-500: #14B8A6;
    --teal-400: #2DD4BF;
    --teal-300: #5EEAD4;
    --cyan-400: #22D3EE;
    --teal-soft: rgba(45, 212, 191, 0.12);
    --teal-border: rgba(45, 212, 191, 0.34);
    --coral-400: #FB7185;
    --coral-soft: rgba(251, 113, 133, 0.12);
    --coral-border: rgba(251, 113, 133, 0.35);
    --amber-400: #FBBF24;
    --amber-soft: rgba(251, 191, 36, 0.10);
    --amber-border: rgba(251, 191, 36, 0.32);
    --text-primary: #F1F5F9;
    --text-secondary: #94A3B8;
    --text-muted: #64748B;
    --shadow-card: 0 12px 32px -18px rgba(0, 0, 0, 0.72);
}

html, body, .stApp, [class*="css"] {
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
}

.stApp {
    background-color: var(--bg-app);
    background-image:
        radial-gradient(circle at 86% 6%, rgba(20, 184, 166, 0.08) 0%, transparent 38%),
        radial-gradient(circle at 18% 92%, rgba(34, 211, 238, 0.05) 0%, transparent 40%);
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

/* Custom dark scrollbar */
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
    background-color: var(--bg-sidebar);
    border-right: 1px solid var(--border-subtle);
    min-width: 262px;
    max-width: 278px;
}

section[data-testid="stSidebar"] > div:first-child {
    padding: 1.35rem 1rem 1.4rem 1rem;
}

button[data-testid="stSidebarCollapseButton"],
button[data-testid="collapsedControl"] {
    color: var(--text-secondary) !important;
}

/* Brand Block */
.sb-brand {
    display: flex;
    align-items: center;
    gap: 12px;
    padding: 4px 4px 18px 4px;
    margin-bottom: 16px;
    border-bottom: 1px solid var(--border-subtle);
}

.brand-icon {
    width: 40px;
    height: 40px;
    border-radius: 11px;
    background: linear-gradient(135deg, #22D3EE 0%, #14B8A6 55%, #0D9488 100%);
    display: flex;
    align-items: center;
    justify-content: center;
    box-shadow: 0 8px 20px -4px rgba(20, 184, 166, 0.42);
    flex-shrink: 0;
}

.brand-icon-sm {
    width: 36px;
    height: 36px;
    border-radius: 10px;
}

.sb-brand-name {
    color: #FFFFFF;
    font-size: 18px;
    font-weight: 800;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    line-height: 1.1;
}

.sb-brand-sub {
    color: #8395B0;
    font-size: 11.5px;
    font-weight: 500;
    margin-top: 3px;
    line-height: 1.25;
}

/* Sidebar Navigation Radio Styling */
section[data-testid="stSidebar"] div[data-testid="stRadio"] > label {
    display: none;
}

section[data-testid="stSidebar"] div[data-testid="stRadio"] div[role="radiogroup"] {
    display: flex;
    flex-direction: column;
    gap: 5px;
    background-color: var(--bg-panel);
    border: 1px solid var(--border-subtle);
    border-radius: 14px;
    padding: 12px 10px;
    box-shadow: var(--shadow-card);
}

section[data-testid="stSidebar"] div[data-testid="stRadio"] div[role="radiogroup"]::before {
    content: "NAVIGATION";
    display: block;
    color: #64748B;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 0.1em;
    padding: 3px 12px 9px 12px;
}

section[data-testid="stSidebar"] div[data-testid="stRadio"] label[data-baseweb="radio"] {
    margin: 0 !important;
    padding: 10px 12px !important;
    border-radius: 10px;
    cursor: pointer;
    border: 1px solid transparent;
    border-left: 3px solid transparent;
    transition: background-color 0.15s ease, border-color 0.15s ease, transform 0.12s ease;
}

section[data-testid="stSidebar"] div[data-testid="stRadio"] label[data-baseweb="radio"] > div:first-child {
    display: none !important;
}

section[data-testid="stSidebar"] div[data-testid="stRadio"] label[data-baseweb="radio"] p {
    color: #9FB0C8 !important;
    font-size: 13.8px !important;
    font-weight: 500 !important;
    margin: 0 !important;
}

section[data-testid="stSidebar"] div[data-testid="stRadio"] label[data-baseweb="radio"]:hover {
    background-color: rgba(255, 255, 255, 0.045);
}

section[data-testid="stSidebar"] div[data-testid="stRadio"] label[data-baseweb="radio"]:hover p {
    color: #F1F5F9 !important;
}

section[data-testid="stSidebar"] div[data-testid="stRadio"] label[data-baseweb="radio"]:has(input:checked) {
    background: linear-gradient(90deg, rgba(45, 212, 191, 0.16) 0%, rgba(34, 211, 238, 0.05) 100%);
    border-color: rgba(45, 212, 191, 0.24);
    border-left: 3px solid var(--teal-400);
}

section[data-testid="stSidebar"] div[data-testid="stRadio"] label[data-baseweb="radio"]:has(input:checked) p {
    color: var(--teal-300) !important;
    font-weight: 650 !important;
}

/* Sidebar Bottom Engine Card */
.sb-engine-card {
    background-color: var(--bg-panel);
    border: 1px solid var(--border-subtle);
    border-radius: 14px;
    padding: 15px 15px 14px 15px;
    margin-top: 18px;
    box-shadow: var(--shadow-card);
}

.sb-engine-head {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 8px;
    padding-bottom: 10px;
    margin-bottom: 8px;
    border-bottom: 1px solid rgba(30, 45, 69, 0.9);
}

.sb-engine-title {
    color: #E2E8F0;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 0.02em;
}

.sb-status-badge {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    background: var(--teal-soft);
    border: 1px solid var(--teal-border);
    color: var(--teal-300);
    font-size: 10.5px;
    font-weight: 700;
    letter-spacing: 0.04em;
    text-transform: uppercase;
    padding: 3px 8px;
    border-radius: 999px;
}

.status-dot {
    width: 7px;
    height: 7px;
    border-radius: 999px;
    background-color: var(--teal-400);
    box-shadow: 0 0 0 3px rgba(45, 212, 191, 0.22);
    flex-shrink: 0;
}

.sb-kv {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 6px 0;
    border-bottom: 1px solid rgba(30, 45, 69, 0.55);
    font-size: 12.2px;
}

.sb-kv:last-child {
    border-bottom: none;
    padding-bottom: 0;
}

.sb-k {
    color: #8395B0;
}

.sb-v {
    color: #F1F5F9;
    font-family: 'JetBrains Mono', monospace;
    font-size: 11.5px;
    font-weight: 600;
}

.sb-v-teal {
    color: var(--teal-400);
}

/* Main Top Bar */
.topbar {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding-bottom: 16px;
    margin-bottom: 22px;
    border-bottom: 1px solid var(--border-subtle);
    flex-wrap: wrap;
    gap: 12px;
}

.topbar-left {
    display: flex;
    align-items: center;
    gap: 12px;
}

.topbar-brand {
    color: #FFFFFF;
    font-size: 18px;
    font-weight: 800;
    letter-spacing: 0.05em;
    text-transform: uppercase;
    line-height: 1.1;
}

.topbar-sep {
    color: #334155;
    font-size: 16px;
}

.topbar-page {
    color: #94A3B8;
    font-size: 14px;
    font-weight: 500;
}

.topbar-right {
    display: flex;
    align-items: center;
    gap: 10px;
}

.engine-online-pill {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    background: var(--teal-soft);
    border: 1px solid var(--teal-border);
    color: var(--teal-300);
    padding: 5px 12px;
    border-radius: 999px;
    font-size: 11.5px;
    font-weight: 600;
    letter-spacing: 0.03em;
}

/* Typography Headings */
.page-title {
    color: #FFFFFF;
    font-size: 29px;
    font-weight: 800;
    letter-spacing: -0.025em;
    margin: 0 0 6px 0;
    line-height: 1.2;
}

.page-subtitle {
    color: var(--text-secondary);
    font-size: 14.5px;
    margin: 0 0 22px 0;
    line-height: 1.5;
}

.section-block-title {
    color: #F1F5F9;
    font-size: 17px;
    font-weight: 700;
    letter-spacing: -0.015em;
    margin: 6px 0 12px 0;
}

/* Reusable Dark Panels & Cards */
.hero-banner {
    background: linear-gradient(135deg, #101E35 0%, #0D182A 60%, #0E232B 100%);
    border: 1px solid rgba(45, 212, 191, 0.24);
    border-radius: 16px;
    padding: 26px 28px;
    margin-bottom: 18px;
    box-shadow: var(--shadow-card);
    display: flex;
    align-items: flex-start;
    justify-content: space-between;
    gap: 20px;
    flex-wrap: wrap;
}

.hero-eyebrow {
    color: var(--teal-400);
    font-size: 11.5px;
    font-weight: 700;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    margin-bottom: 8px;
}

.hero-title {
    color: #FFFFFF;
    font-size: 25px;
    font-weight: 800;
    letter-spacing: -0.02em;
    margin: 0 0 8px 0;
    line-height: 1.2;
}

.hero-desc {
    color: #9FB0C8;
    font-size: 14.2px;
    line-height: 1.62;
    max-width: 680px;
    margin: 0;
}

.dark-panel {
    background-color: var(--bg-panel);
    border: 1px solid var(--border-subtle);
    border-radius: 14px;
    padding: 22px 24px;
    margin-bottom: 16px;
    box-shadow: var(--shadow-card);
}

.panel-eyebrow {
    color: #8395B0;
    font-size: 11.5px;
    font-weight: 700;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    margin-bottom: 10px;
}

.panel-title {
    color: #F8FAFC;
    font-size: 17px;
    font-weight: 700;
    margin: 0;
    line-height: 1.3;
}

.panel-desc {
    color: var(--text-secondary);
    font-size: 13.8px;
    line-height: 1.6;
    margin-top: 8px;
}

/* Grids */
.grid-4 {
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    gap: 14px;
    margin-bottom: 18px;
}

.grid-3 {
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 14px;
}

.grid-2 {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 14px;
    margin-bottom: 16px;
}

.kpi-card {
    background-color: var(--bg-panel);
    border: 1px solid var(--border-subtle);
    border-radius: 13px;
    padding: 18px 18px 16px 18px;
    box-shadow: var(--shadow-card);
    transition: border-color 0.15s ease, transform 0.15s ease;
}

.kpi-card:hover {
    border-color: rgba(45, 212, 191, 0.34);
    transform: translateY(-1px);
}

.kpi-label {
    color: #8395B0;
    font-size: 11.2px;
    font-weight: 700;
    letter-spacing: 0.07em;
    text-transform: uppercase;
    margin-bottom: 8px;
}

.kpi-value {
    color: #F8FAFC;
    font-size: 20px;
    font-weight: 750;
    letter-spacing: -0.02em;
    line-height: 1.25;
}

.kpi-value-teal {
    color: var(--teal-400);
    font-family: 'JetBrains Mono', monospace;
    font-size: 26px;
}

.kpi-value-cyan {
    color: var(--cyan-400);
    font-family: 'JetBrains Mono', monospace;
    font-size: 26px;
}

.kpi-sub {
    color: #64748B;
    font-size: 12px;
    margin-top: 6px;
    line-height: 1.45;
}

.mini-panel {
    background-color: var(--bg-input);
    border: 1px solid var(--border-subtle);
    border-radius: 11px;
    padding: 15px 16px;
}

.mini-label {
    color: var(--teal-400);
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 0.08em;
    text-transform: uppercase;
}

.mini-value {
    color: #F1F5F9;
    font-size: 17px;
    font-weight: 700;
    margin-top: 6px;
}

.mini-mono {
    font-family: 'JetBrains Mono', monospace;
}

.mini-desc {
    color: #8395B0;
    font-size: 12.5px;
    margin-top: 5px;
    line-height: 1.45;
}

/* Status Pills */
.status-pill {
    display: inline-flex;
    align-items: center;
    gap: 7px;
    padding: 5px 12px;
    border-radius: 999px;
    font-size: 11.5px;
    font-weight: 700;
    letter-spacing: 0.05em;
    text-transform: uppercase;
}

.pill-churn {
    background-color: var(--coral-soft);
    border: 1px solid var(--coral-border);
    color: var(--coral-400);
}

.pill-stay {
    background-color: var(--teal-soft);
    border: 1px solid var(--teal-border);
    color: var(--teal-300);
}

.pill-neutral {
    background-color: rgba(148, 163, 184, 0.10);
    border: 1px solid rgba(148, 163, 184, 0.25);
    color: #CBD5E1;
}

/* Latest Prediction Card */
.latest-grid {
    display: grid;
    grid-template-columns: 1.45fr 1fr;
    gap: 20px;
    align-items: center;
}

.prob-hero {
    font-family: 'JetBrains Mono', monospace;
    font-size: 44px;
    font-weight: 700;
    line-height: 1.05;
    letter-spacing: -0.02em;
    margin-top: 4px;
}

.prob-teal {
    color: var(--teal-400);
}

.prob-coral {
    color: var(--coral-400);
}

.empty-state {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 16px;
    flex-wrap: wrap;
}

.empty-dash {
    font-family: 'JetBrains Mono', monospace;
    font-size: 32px;
    font-weight: 700;
    color: #475569;
    line-height: 1;
}

/* Progress Track (HTML) */
.bar-track {
    width: 100%;
    height: 9px;
    border-radius: 999px;
    background-color: #1A273D;
    overflow: hidden;
    margin-top: 10px;
}

.bar-fill-teal {
    height: 100%;
    border-radius: 999px;
    background: linear-gradient(90deg, #0D9488 0%, #2DD4BF 65%, #22D3EE 100%);
}

.bar-fill-coral {
    height: 100%;
    border-radius: 999px;
    background: linear-gradient(90deg, #E11D48 0%, #FB7185 100%);
}

/* Streamlit Bordered Containers -> Dark Form Cards */
div[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: var(--bg-panel);
    border: 1px solid var(--border-subtle);
    border-radius: 14px;
    padding: 20px 22px 16px 22px;
    box-shadow: var(--shadow-card);
    transition: border-color 0.15s ease;
}

div[data-testid="stVerticalBlockBorderWrapper"]:hover {
    border-color: var(--border-hover);
}

div[data-testid="stForm"] {
    background: transparent !important;
    border: none !important;
    padding: 0 !important;
}

/* Form Section Header */
.section-header-row {
    display: flex;
    align-items: flex-start;
    justify-content: space-between;
    padding-bottom: 12px;
    margin-bottom: 16px;
    border-bottom: 1px solid var(--border-subtle);
    gap: 10px;
    flex-wrap: wrap;
}

.section-heading {
    color: #F8FAFC;
    font-size: 16.5px;
    font-weight: 700;
    letter-spacing: -0.01em;
    margin: 0;
}

.section-description {
    color: #8395B0;
    font-size: 13px;
    margin-top: 3px;
}

.section-pill {
    color: var(--teal-300);
    background: var(--teal-soft);
    border: 1px solid var(--teal-border);
    font-family: 'JetBrains Mono', monospace;
    font-size: 11px;
    font-weight: 600;
    padding: 4px 10px;
    border-radius: 999px;
    white-space: nowrap;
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
    transition: border-color 0.15s ease, box-shadow 0.15s ease;
}

div[data-testid="stForm"] div[data-baseweb="select"] > div:hover,
div[data-testid="stForm"] div[data-baseweb="input"] > div:hover {
    border-color: var(--border-hover) !important;
}

div[data-testid="stForm"] div[data-baseweb="select"] > div:focus-within,
div[data-testid="stForm"] div[data-baseweb="input"] > div:focus-within {
    border-color: var(--teal-400) !important;
    box-shadow: 0 0 0 2px rgba(45, 212, 191, 0.22) !important;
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

/* BaseWeb Popover Dropdowns */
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

/* Primary Buttons */
div.stButton > button,
div[data-testid="stFormSubmitButton"] > button {
    background: linear-gradient(135deg, #22D3EE 0%, #14B8A6 55%, #0D9488 100%) !important;
    color: #042F2E !important;
    border: 1px solid rgba(94, 234, 212, 0.45) !important;
    border-radius: 11px !important;
    min-height: 50px !important;
    font-size: 14.5px !important;
    font-weight: 800 !important;
    letter-spacing: 0.04em !important;
    transition: transform 0.15s ease, box-shadow 0.15s ease, filter 0.15s ease !important;
    box-shadow: 0 10px 24px -8px rgba(20, 184, 166, 0.52) !important;
}

div.stButton > button:hover,
div[data-testid="stFormSubmitButton"] > button:hover {
    filter: brightness(1.07);
    transform: translateY(-1px);
    box-shadow: 0 14px 28px -8px rgba(45, 212, 191, 0.62) !important;
}

/* Result Card */
.result-card-churn {
    border-left: 4px solid var(--coral-400) !important;
    background: linear-gradient(135deg, rgba(251, 113, 133, 0.07) 0%, #101A2B 45%) !important;
}

.result-card-stay {
    border-left: 4px solid var(--teal-400) !important;
    background: linear-gradient(135deg, rgba(45, 212, 191, 0.08) 0%, #101A2B 45%) !important;
}

.result-headline {
    font-size: 22px;
    font-weight: 750;
    line-height: 1.3;
    margin: 10px 0 6px 0;
}

.result-sub {
    color: var(--text-secondary);
    font-size: 13.8px;
    line-height: 1.5;
}

/* Validation Warning Box */
.validation-box {
    background-color: var(--amber-soft);
    border: 1px solid var(--amber-border);
    border-radius: 12px;
    padding: 13px 16px;
    margin: 14px 0 16px 0;
}

.validation-title {
    color: var(--amber-400);
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 0.05em;
    text-transform: uppercase;
    margin-bottom: 6px;
}

.validation-list {
    color: #E2E8F0;
    font-size: 13px;
    line-height: 1.55;
    margin: 0;
    padding-left: 18px;
}

/* Streamlit Progress Bar Fallback */
div[data-testid="stProgress"] > div > div {
    background-color: #1A273D !important;
    border-radius: 999px !important;
    height: 10px !important;
}

div[data-testid="stProgress"] > div > div > div {
    background: linear-gradient(90deg, #0D9488 0%, #2DD4BF 65%, #22D3EE 100%) !important;
    border-radius: 999px !important;
}

/* Feature Importance Chart */
.fi-chart {
    display: flex;
    flex-direction: column;
    gap: 12px;
    margin-top: 16px;
}

.fi-row {
    display: grid;
    grid-template-columns: 32px minmax(180px, 260px) 1fr 74px;
    align-items: center;
    gap: 12px;
}

.fi-rank {
    font-family: 'JetBrains Mono', monospace;
    font-size: 11.5px;
    font-weight: 700;
    color: #8395B0;
    background: var(--bg-input);
    border: 1px solid var(--border-subtle);
    border-radius: 7px;
    text-align: center;
    padding: 4px 0;
}

.fi-name-wrap {
    display: flex;
    flex-direction: column;
    min-width: 0;
}

.fi-name {
    color: #F1F5F9;
    font-size: 13px;
    font-weight: 600;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
}

.fi-raw {
    color: #64748B;
    font-family: 'JetBrains Mono', monospace;
    font-size: 10.8px;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
}

.fi-bar-bg {
    width: 100%;
    height: 12px;
    background-color: #0B1322;
    border: 1px solid #1A273D;
    border-radius: 999px;
    overflow: hidden;
}

.fi-bar-fill {
    height: 100%;
    border-radius: 999px;
    background: linear-gradient(90deg, #0D9488 0%, #14B8A6 45%, #22D3EE 100%);
}

.fi-value {
    font-family: 'JetBrains Mono', monospace;
    font-size: 12.5px;
    font-weight: 700;
    color: var(--teal-300);
    text-align: right;
}

/* Tag Chips (About Page) */
.chip-row {
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
    margin-top: 12px;
}

.tech-chip {
    background: var(--bg-input);
    border: 1px solid var(--border-subtle);
    color: #E2E8F0;
    border-radius: 8px;
    padding: 6px 12px;
    font-size: 12.8px;
    font-weight: 600;
}

.file-row {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 10px 14px;
    background: var(--bg-input);
    border: 1px solid var(--border-subtle);
    border-radius: 9px;
    margin-bottom: 8px;
    gap: 12px;
    flex-wrap: wrap;
}

.file-row:last-child {
    margin-bottom: 0;
}

.file-name {
    color: var(--teal-300);
    font-family: 'JetBrains Mono', monospace;
    font-size: 13px;
    font-weight: 600;
}

.file-role {
    color: #94A3B8;
    font-size: 12.8px;
}

.split-strip {
    display: flex;
    flex-wrap: wrap;
    gap: 10px;
    margin-top: 14px;
    padding-top: 14px;
    border-top: 1px solid var(--border-subtle);
}

.split-badge {
    background: var(--bg-input);
    border: 1px solid var(--border-subtle);
    border-radius: 8px;
    padding: 6px 12px;
    font-size: 12.2px;
    color: #CBD5E1;
}

.split-badge strong {
    color: var(--teal-300);
    font-family: 'JetBrains Mono', monospace;
}

hr {
    border-color: var(--border-subtle) !important;
}

/* Footer */
.footer {
    text-align: center;
    color: #64748B;
    font-size: 12.5px;
    line-height: 1.75;
    padding-top: 24px;
    padding-bottom: 8px;
    margin-top: 30px;
    border-top: 1px solid var(--border-subtle);
}

.footer strong {
    color: #94A3B8;
}

@media (max-width: 1000px) {
    .grid-4 {
        grid-template-columns: repeat(2, minmax(0, 1fr));
    }
    .grid-3 {
        grid-template-columns: repeat(2, minmax(0, 1fr));
    }
    .latest-grid {
        grid-template-columns: 1fr;
    }
}

@media (max-width: 680px) {
    .grid-4, .grid-3, .grid-2 {
        grid-template-columns: 1fr;
    }
    .fi-row {
        grid-template-columns: 28px 1fr 64px;
    }
    .fi-bar-bg {
        grid-column: 1 / -1;
    }
}
</style>
        """,
        unsafe_allow_html=True,
    )


# =====================================================
# LOAD TRAINED MODEL (ORIGINAL LOGIC PRESERVED)
# =====================================================


@st.cache_resource
def load_model():
    model = joblib.load("customer_churn_model.pkl")
    feature_columns = joblib.load("feature_columns.pkl")
    return model, feature_columns


# =====================================================
# MACHINE LEARNING HELPERS (ORIGINAL LOGIC PRESERVED)
# =====================================================


def encode_customer_features(
    customer: dict[str, object],
    feature_columns,
) -> pd.DataFrame:
    """Encode the 19 raw customer features into the saved training schema."""
    customer_encoded = pd.DataFrame(
        0,
        index=[0],
        columns=feature_columns,
    )

    # Add numerical values
    for feature in NUMERIC_FEATURES:
        customer_encoded[feature] = customer[feature]

    # Add categorical values (matches pd.get_dummies(drop_first=True, dtype=int))
    for feature in CATEGORICAL_FEATURES:
        prefix = feature + "_"
        for column in feature_columns:
            if column.startswith(prefix):
                category = column[len(prefix):]
                if customer[feature] == category:
                    customer_encoded.at[0, column] = 1

    return customer_encoded


def validate_customer_consistency(customer: dict[str, object]) -> list[str]:
    """Return non-blocking warnings for logically inconsistent selections."""
    warnings: list[str] = []

    if customer["PhoneService"] == "No" and customer["MultipleLines"] != "No phone service":
        warnings.append(
            "Phone Service is set to No, while Multiple Lines is not set to 'No phone service'."
        )

    if customer["PhoneService"] == "Yes" and customer["MultipleLines"] == "No phone service":
        warnings.append(
            "Phone Service is set to Yes, while Multiple Lines is set to 'No phone service'."
        )

    if customer["InternetService"] == "No":
        mismatched = [
            label
            for key, label in INTERNET_ADDON_FEATURES
            if customer[key] != "No internet service"
        ]
        if mismatched:
            warnings.append(
                "Internet Service is set to No, while these services are not 'No internet service': "
                + ", ".join(mismatched)
                + "."
            )
    else:
        mismatched = [
            label
            for key, label in INTERNET_ADDON_FEATURES
            if customer[key] == "No internet service"
        ]
        if mismatched:
            warnings.append(
                "Internet Service is active, while these services are marked 'No internet service': "
                + ", ".join(mismatched)
                + "."
            )

    tenure = int(customer["tenure"])
    monthly = float(customer["MonthlyCharges"])
    total = float(customer["TotalCharges"])

    if tenure == 0 and total > 0:
        warnings.append("Tenure is 0 months, but Total Charges is greater than $0.00.")
    elif tenure > 1 and total < monthly:
        warnings.append(
            "Total Charges is less than Monthly Charges even though Tenure is greater than 1 month."
        )

    return warnings


def predict_customer(model, customer_encoded: pd.DataFrame) -> dict[str, object]:
    """Run prediction and probability extraction using the loaded model."""
    prediction = model.predict(customer_encoded)[0]

    churn_probability = None
    probability_percentage = None

    if hasattr(model, "predict_proba"):
        probabilities = model.predict_proba(customer_encoded)[0]
        yes_index = list(model.classes_).index("Yes")
        churn_probability = float(probabilities[yes_index])
        probability_percentage = churn_probability * 100.0

    return {
        "prediction": prediction,
        "churn_probability": churn_probability,
        "probability_percentage": probability_percentage,
    }


def get_feature_importance_df(
    model,
    feature_columns,
    top_n: int = 10,
) -> pd.DataFrame | None:
    """Extract top feature importances directly from the trained model."""
    if not hasattr(model, "feature_importances_"):
        return None

    importances = model.feature_importances_
    if len(importances) != len(feature_columns):
        return None

    df = pd.DataFrame(
        {
            "feature": list(feature_columns),
            "importance": [float(val) for val in importances],
        }
    )
    df = df.sort_values("importance", ascending=False).head(top_n).reset_index(drop=True)
    return df


# =====================================================
# REUSABLE UI HELPERS
# =====================================================


def brand_svg(size: int = 21) -> str:
    """Return inline SVG icon for the CHURNIQ logo."""
    return (
        f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" '
        'stroke="#042F2E" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round">'
        '<rect x="3" y="3" width="18" height="18" rx="3"></rect>'
        '<path d="M7 15l3-3 3 2 4-5"></path>'
        "</svg>"
    )


def navigate_to(page_name: str) -> None:
    """Callback to switch active sidebar navigation page safely."""
    st.session_state["nav_page"] = page_name


def render_section_header(title: str, description: str, badge: str) -> None:
    """Render a consistent header row inside form cards."""
    st.markdown(
        f'<div class="section-header-row">'
        f'<div>'
        f'<div class="section-heading">{html.escape(title)}</div>'
        f'<div class="section-description">{html.escape(description)}</div>'
        f'</div>'
        f'<div class="section-pill">{html.escape(badge)}</div>'
        f'</div>',
        unsafe_allow_html=True,
    )


def render_sidebar(feature_columns) -> str:
    """Render the permanent modern dark sidebar."""
    with st.sidebar:
        st.markdown(
            f'<div class="sb-brand">'
            f'<div class="brand-icon">{brand_svg(21)}</div>'
            f'<div>'
            f'<div class="sb-brand-name">CHURNIQ</div>'
            f'<div class="sb-brand-sub">Customer Intelligence Platform</div>'
            f'</div>'
            f'</div>',
            unsafe_allow_html=True,
        )

        selected_page = st.radio(
            "NAVIGATION",
            NAV_PAGES,
            key="nav_page",
            label_visibility="collapsed",
        )

        encoded_count = len(feature_columns)
        st.markdown(
            f'<div class="sb-engine-card">'
            f'<div class="sb-engine-head">'
            f'<span class="sb-engine-title">ML Prediction Engine</span>'
            f'<span class="sb-status-badge"><span class="status-dot"></span>Active</span>'
            f'</div>'
            f'<div class="sb-kv"><span class="sb-k">Model Status</span><span class="sb-v sb-v-teal">Active</span></div>'
            f'<div class="sb-kv"><span class="sb-k">Input Features</span><span class="sb-v">19</span></div>'
            f'<div class="sb-kv"><span class="sb-k">Encoded Features</span><span class="sb-v">{encoded_count}</span></div>'
            f'<div class="sb-kv"><span class="sb-k">Classes</span><span class="sb-v">Yes / No</span></div>'
            f'</div>',
            unsafe_allow_html=True,
        )

    return selected_page


def render_top_header(active_page: str) -> None:
    """Render top brand bar inside the main workspace."""
    st.markdown(
        f'<div class="topbar">'
        f'<div class="topbar-left">'
        f'<div class="brand-icon brand-icon-sm">{brand_svg(19)}</div>'
        f'<span class="topbar-brand">CHURNIQ</span>'
        f'<span class="topbar-sep">/</span>'
        f'<span class="topbar-page">{html.escape(active_page)}</span>'
        f'</div>'
        f'<div class="topbar-right">'
        f'<span class="engine-online-pill"><span class="status-dot"></span>AI Engine Online</span>'
        f'</div>'
        f'</div>',
        unsafe_allow_html=True,
    )


def render_footer() -> None:
    """Render application footer."""
    st.markdown(
        '<div class="footer">'
        '<strong>CHURNIQ &mdash; Customer Churn Prediction</strong> | Machine Learning Project<br>'
        'Built with Python, Pandas, NumPy, Scikit-learn, Joblib &amp; Streamlit'
        '</div>',
        unsafe_allow_html=True,
    )


# =====================================================
# PAGE 1: OVERVIEW
# =====================================================


def render_overview_page(feature_columns) -> None:
    encoded_count = len(feature_columns)

    st.markdown('<div class="page-title">Customer Risk Analysis</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="page-subtitle">'
        'Understand customer information and explore churn prediction results.'
        '</div>',
        unsafe_allow_html=True,
    )

    # A. Welcome Header
    st.markdown(
        '<div class="hero-banner">'
        '<div>'
        '<div class="hero-eyebrow">CHURNIQ &middot; Customer Intelligence Platform</div>'
        '<div class="hero-title">Customer Churn Prediction</div>'
        '<p class="hero-desc">'
        'Evaluate telecom customer profiles, inspect subscription and billing risk factors, '
        'and generate real-time churn probability scores powered by a trained Random Forest Classifier.'
        '</p>'
        '</div>'
        '<div class="engine-online-pill"><span class="status-dot"></span>AI Engine Online</div>'
        '</div>',
        unsafe_allow_html=True,
    )

    # B. Project Information Cards
    st.markdown(
        f'<div class="grid-4">'
        f'<div class="kpi-card">'
        f'<div class="kpi-label">Machine Learning Model</div>'
        f'<div class="kpi-value">Random Forest</div>'
        f'<div class="kpi-sub">Tuned classifier (200 trees, balanced)</div>'
        f'</div>'
        f'<div class="kpi-card">'
        f'<div class="kpi-label">Dataset</div>'
        f'<div class="kpi-value">IBM Telco</div>'
        f'<div class="kpi-sub">Customer Churn (7,043 total records)</div>'
        f'</div>'
        f'<div class="kpi-card">'
        f'<div class="kpi-label">Customer Input Features</div>'
        f'<div class="kpi-value kpi-value-teal">19</div>'
        f'<div class="kpi-sub">Profile, services &amp; billing fields</div>'
        f'</div>'
        f'<div class="kpi-card">'
        f'<div class="kpi-label">Encoded Features</div>'
        f'<div class="kpi-value kpi-value-cyan">{encoded_count}</div>'
        f'<div class="kpi-sub">One-hot aligned model input columns</div>'
        f'</div>'
        f'</div>',
        unsafe_allow_html=True,
    )

    # C. Latest Prediction
    last_result = st.session_state.get("last_result")
    if last_result is not None:
        is_churn = last_result["prediction"] == "Yes"
        pill_cls = "pill-churn" if is_churn else "pill-stay"
        pill_label = "⚠️ Likely to Churn" if is_churn else "✅ Likely to Stay"
        risk_label = "Elevated Churn Risk" if is_churn else "Low Churn Risk"
        prob_pct = last_result.get("probability_percentage")
        prob_cls = "prob-coral" if is_churn else "prob-teal"
        bar_cls = "bar-fill-coral" if is_churn else "bar-fill-teal"

        if prob_pct is not None:
            prob_str = f"{prob_pct:.2f}%"
            width = max(0.0, min(100.0, prob_pct))
            prob_block = (
                f'<div>'
                f'<div class="panel-eyebrow" style="margin-bottom:4px;">Churn Probability</div>'
                f'<div class="prob-hero {prob_cls}">{prob_str}</div>'
                f'<div class="bar-track"><div class="{bar_cls}" style="width:{width:.1f}%;"></div></div>'
                f'</div>'
            )
        else:
            prob_block = (
                '<div>'
                '<div class="panel-eyebrow" style="margin-bottom:4px;">Prediction Status</div>'
                f'<div class="prob-hero {prob_cls}">{html.escape(str(last_result["prediction"]))}</div>'
                '</div>'
            )

        summary = last_result.get("summary") or {}
        summary_html = ""
        if summary:
            summary_html = (
                '<div class="split-strip">'
                f'<span class="split-badge">Contract: <strong>{html.escape(str(summary.get("Contract", "-")))}</strong></span>'
                f'<span class="split-badge">Tenure: <strong>{html.escape(str(summary.get("tenure", "-")))} mo</strong></span>'
                f'<span class="split-badge">Monthly: <strong>${float(summary.get("MonthlyCharges", 0.0)):,.2f}</strong></span>'
                f'<span class="split-badge">Total: <strong>${float(summary.get("TotalCharges", 0.0)):,.2f}</strong></span>'
                '</div>'
            )

        card_border_cls = "result-card-churn" if is_churn else "result-card-stay"
        st.markdown(
            f'<div class="dark-panel {card_border_cls}">'
            f'<div class="latest-grid">'
            f'<div>'
            f'<div class="panel-eyebrow">Latest Prediction</div>'
            f'<span class="status-pill {pill_cls}">{pill_label}</span>'
            f'<div class="panel-title" style="margin-top:12px;">{risk_label}</div>'
            f'<div class="panel-desc">'
            f'{"This customer was predicted as likely to leave the service. Consider targeted retention actions." if is_churn else "This customer was predicted as likely to continue with the service."}'
            f'</div>'
            f'</div>'
            f'{prob_block}'
            f'</div>'
            f'{summary_html}'
            f'</div>',
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            '<div class="dark-panel">'
            '<div class="empty-state">'
            '<div>'
            '<div class="panel-eyebrow">Latest Prediction</div>'
            '<div class="panel-title">No prediction generated yet</div>'
            '<div class="panel-desc">'
            'Visit <strong>Customer Prediction</strong> to enter the 19 customer features and generate a real-time churn risk assessment.'
            '</div>'
            '</div>'
            '<div class="empty-dash">&mdash;</div>'
            '</div>'
            '</div>',
            unsafe_allow_html=True,
        )

    # D. Customer Analysis Overview
    st.markdown(
        '<div class="dark-panel">'
        '<div class="panel-eyebrow">Customer Analysis Overview</div>'
        '<div class="panel-title">19-Feature Structured Evaluation Schema</div>'
        '<div class="panel-desc" style="margin-bottom:14px;">'
        'Inputs are grouped into three balanced sections matching the original trained schema.'
        '</div>'
        '<div class="grid-3">'
        '<div class="mini-panel">'
        '<div class="mini-label">Section 01</div>'
        '<div class="mini-value">Customer Profile</div>'
        '<div class="mini-desc"><strong class="mini-mono" style="color:#E2E8F0;">8 fields</strong> &middot; Gender, senior citizen, partner, dependents, tenure, phone &amp; internet.</div>'
        '</div>'
        '<div class="mini-panel">'
        '<div class="mini-label">Section 02</div>'
        '<div class="mini-value">Additional Services</div>'
        '<div class="mini-desc"><strong class="mini-mono" style="color:#E2E8F0;">6 fields</strong> &middot; Online security, backup, device protection, tech support &amp; streaming.</div>'
        '</div>'
        '<div class="mini-panel">'
        '<div class="mini-label">Section 03</div>'
        '<div class="mini-value">Billing &amp; Contract</div>'
        '<div class="mini-desc"><strong class="mini-mono" style="color:#E2E8F0;">5 fields</strong> &middot; Contract type, paperless billing, payment method &amp; charges.</div>'
        '</div>'
        '</div>'
        '</div>',
        unsafe_allow_html=True,
    )

    col_cta, _ = st.columns([1.2, 2.3])
    with col_cta:
        st.button(
            "Open Customer Prediction →",
            use_container_width=True,
            on_click=navigate_to,
            args=("Customer Prediction",),
        )


# =====================================================
# PAGE 2: CUSTOMER PREDICTION (ALL 19 INPUTS PRESERVED)
# =====================================================


def render_prediction_result(
    result: dict[str, object],
    customer: dict[str, object],
    warnings: list[str],
) -> None:
    """Display prediction result panel, probability bar, and summary."""
    st.write("")
    st.divider()

    st.markdown('<div class="section-block-title">Prediction Result</div>', unsafe_allow_html=True)

    if warnings:
        items_html = "".join(f"<li>{html.escape(msg)}</li>" for msg in warnings)
        st.markdown(
            f'<div class="validation-box">'
            f'<div class="validation-title">Input Consistency Check</div>'
            f'<ul class="validation-list">{items_html}</ul>'
            f'</div>',
            unsafe_allow_html=True,
        )

    prediction = result["prediction"]
    is_churn = prediction == "Yes"
    prob_pct = result["probability_percentage"]
    churn_prob = result["churn_probability"]

    card_cls = "result-card-churn" if is_churn else "result-card-stay"
    pill_cls = "pill-churn" if is_churn else "pill-stay"
    pill_text = "Likely to Churn" if is_churn else "Likely to Stay"
    headline_color = "#FB7185" if is_churn else "#2DD4BF"
    headline_text = (
        "⚠️ This customer is likely to churn."
        if is_churn
        else "✅ This customer is likely to stay."
    )
    sub_text = (
        "Potential churn risk detected based on the submitted customer profile."
        if is_churn
        else "Customer is predicted to stay based on the submitted customer profile."
    )

    if prob_pct is not None and churn_prob is not None:
        prob_color_cls = "prob-coral" if is_churn else "prob-teal"
        bar_fill_cls = "bar-fill-coral" if is_churn else "bar-fill-teal"
        bar_width = max(0.0, min(100.0, float(prob_pct)))

        st.markdown(
            f'<div class="dark-panel {card_cls}">'
            f'<div class="latest-grid">'
            f'<div>'
            f'<div class="panel-eyebrow">Customer Status</div>'
            f'<span class="status-pill {pill_cls}">{pill_text}</span>'
            f'<div class="result-headline" style="color:{headline_color};">{headline_text}</div>'
            f'<div class="result-sub">{sub_text}</div>'
            f'</div>'
            f'<div>'
            f'<div class="panel-eyebrow">Churn Probability</div>'
            f'<div class="prob-hero {prob_color_cls}">{prob_pct:.2f}%</div>'
            f'<div class="bar-track"><div class="{bar_fill_cls}" style="width:{bar_width:.1f}%;"></div></div>'
            f'</div>'
            f'</div>'
            f'</div>',
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            f'<div class="dark-panel {card_cls}">'
            f'<div class="panel-eyebrow">Customer Status</div>'
            f'<span class="status-pill {pill_cls}">{pill_text}</span>'
            f'<div class="result-headline" style="color:{headline_color};">{headline_text}</div>'
            f'<div class="result-sub">{sub_text}</div>'
            f'</div>',
            unsafe_allow_html=True,
        )

    # Customer Details Summary
    contract = html.escape(str(customer["Contract"]))
    tenure = int(customer["tenure"])
    monthly_charges = float(customer["MonthlyCharges"])
    total_charges = float(customer["TotalCharges"])
    internet_service = html.escape(str(customer["InternetService"]))
    payment_method = html.escape(str(customer["PaymentMethod"]))

    st.markdown(
        f'<div class="dark-panel">'
        f'<div class="panel-eyebrow">Customer Details Summary</div>'
        f'<div class="grid-4" style="margin-bottom:12px;">'
        f'<div class="mini-panel">'
        f'<div class="mini-label">Contract</div>'
        f'<div class="mini-value" style="font-size:15px;">{contract}</div>'
        f'</div>'
        f'<div class="mini-panel">'
        f'<div class="mini-label">Tenure</div>'
        f'<div class="mini-value mini-mono" style="font-size:15px;">{tenure} Months</div>'
        f'</div>'
        f'<div class="mini-panel">'
        f'<div class="mini-label">Monthly Charges</div>'
        f'<div class="mini-value mini-mono" style="font-size:15px;">${monthly_charges:,.2f}</div>'
        f'</div>'
        f'<div class="mini-panel">'
        f'<div class="mini-label">Total Charges</div>'
        f'<div class="mini-value mini-mono" style="font-size:15px;">${total_charges:,.2f}</div>'
        f'</div>'
        f'</div>'
        f'<div class="grid-2" style="margin-bottom:0;">'
        f'<div class="mini-panel">'
        f'<div class="mini-label">Internet Service</div>'
        f'<div class="mini-value" style="font-size:15px;">{internet_service}</div>'
        f'</div>'
        f'<div class="mini-panel">'
        f'<div class="mini-label">Payment Method</div>'
        f'<div class="mini-value" style="font-size:15px;">{payment_method}</div>'
        f'</div>'
        f'</div>'
        f'</div>',
        unsafe_allow_html=True,
    )


def render_prediction_page(model, feature_columns) -> None:
    st.markdown('<div class="page-title">Customer Risk Analysis</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="page-subtitle">'
        'Enter customer details below to generate a churn prediction.'
        '</div>',
        unsafe_allow_html=True,
    )

    with st.form("customer_form"):

        # SECTION 01 — CUSTOMER PROFILE (8 fields)
        with st.container(border=True):
            render_section_header(
                "Customer Profile",
                "Personal information and basic service usage.",
                "01 · Profile · 8 Fields",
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
                    max_value=72,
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

        # SECTION 02 — ADDITIONAL SERVICES (6 fields)
        with st.container(border=True):
            render_section_header(
                "Additional Services",
                "Select the services subscribed to by the customer.",
                "02 · Services · 6 Fields",
            )

            col1, col2, col3 = st.columns(3)
            service_options = ["No", "Yes", "No internet service"]

            with col1:
                online_security = st.selectbox("Online Security", service_options)
                online_backup = st.selectbox("Online Backup", service_options)

            with col2:
                device_protection = st.selectbox("Device Protection", service_options)
                tech_support = st.selectbox("Tech Support", service_options)

            with col3:
                streaming_tv = st.selectbox("Streaming TV", service_options)
                streaming_movies = st.selectbox("Streaming Movies", service_options)

        st.write("")

        # SECTION 03 — BILLING & CONTRACT (5 fields)
        with st.container(border=True):
            render_section_header(
                "Billing & Contract",
                "Provide the customer's contract and billing details.",
                "03 · Billing · 5 Fields",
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
                    format="%.2f",
                )

            with col3:
                total_charges = st.number_input(
                    "Total Charges ($)",
                    min_value=0.0,
                    value=840.0,
                    step=1.0,
                    format="%.2f",
                )

        st.write("")

        submitted = st.form_submit_button(
            "PREDICT CUSTOMER CHURN",
            use_container_width=True,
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
            "TotalCharges": total_charges,
        }

        warnings = validate_customer_consistency(customer)
        customer_encoded = encode_customer_features(customer, feature_columns)
        result = predict_customer(model, customer_encoded)

        st.session_state["last_result"] = {
            "prediction": result["prediction"],
            "churn_probability": result["churn_probability"],
            "probability_percentage": result["probability_percentage"],
            "summary": {
                "Contract": contract,
                "tenure": tenure,
                "MonthlyCharges": monthly_charges,
                "TotalCharges": total_charges,
                "InternetService": internet_service,
                "PaymentMethod": payment_method,
            },
        }

        render_prediction_result(result, customer, warnings)


# =====================================================
# PAGE 3: MODEL INSIGHTS
# =====================================================


def render_model_insights_page(model, feature_columns) -> None:
    st.markdown('<div class="page-title">Model Insights</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="page-subtitle">'
        'Explore the trained machine learning model and its performance.'
        '</div>',
        unsafe_allow_html=True,
    )

    n_estimators = getattr(model, "n_estimators", 200)
    max_depth = getattr(model, "max_depth", 10)
    raw_class_weight = getattr(model, "class_weight", "balanced")
    class_weight_display = str(raw_class_weight).title() if raw_class_weight is not None else "None"

    # A. Model Information
    st.markdown('<div class="section-block-title">Model Information</div>', unsafe_allow_html=True)
    st.markdown(
        f'<div class="grid-4">'
        f'<div class="kpi-card">'
        f'<div class="kpi-label">Algorithm</div>'
        f'<div class="kpi-value">Random Forest Classifier</div>'
        f'<div class="kpi-sub">Ensemble decision trees</div>'
        f'</div>'
        f'<div class="kpi-card">'
        f'<div class="kpi-label">Estimators</div>'
        f'<div class="kpi-value kpi-value-teal">{html.escape(str(n_estimators))}</div>'
        f'<div class="kpi-sub">Trees in the forest</div>'
        f'</div>'
        f'<div class="kpi-card">'
        f'<div class="kpi-label">Maximum Depth</div>'
        f'<div class="kpi-value kpi-value-cyan">{html.escape(str(max_depth))}</div>'
        f'<div class="kpi-sub">Controlled tree depth</div>'
        f'</div>'
        f'<div class="kpi-card">'
        f'<div class="kpi-label">Class Weight</div>'
        f'<div class="kpi-value">{html.escape(class_weight_display)}</div>'
        f'<div class="kpi-sub">Compensates class imbalance</div>'
        f'</div>'
        f'</div>',
        unsafe_allow_html=True,
    )

    # B. Model Performance
    st.markdown('<div class="section-block-title">Model Performance</div>', unsafe_allow_html=True)
    metric_cards = []
    for label, display_value, pct, description in MODEL_METRICS:
        metric_cards.append(
            f'<div class="kpi-card">'
            f'<div class="kpi-label">{html.escape(label)}</div>'
            f'<div class="kpi-value kpi-value-teal">{html.escape(display_value)}</div>'
            f'<div class="bar-track"><div class="bar-fill-teal" style="width:{pct:.1f}%;"></div></div>'
            f'<div class="kpi-sub">{html.escape(description)}</div>'
            f'</div>'
        )
    st.markdown(f'<div class="grid-4">{"".join(metric_cards)}</div>', unsafe_allow_html=True)

    st.markdown(
        f'<div class="dark-panel" style="padding:14px 20px;">'
        f'<div class="split-strip" style="margin-top:0;padding-top:0;border-top:none;">'
        f'<span class="split-badge">Training Rows: <strong>4,930</strong></span>'
        f'<span class="split-badge">Testing Rows: <strong>2,113</strong></span>'
        f'<span class="split-badge">Encoded Columns: <strong>{len(feature_columns)}</strong></span>'
        f'<span class="split-badge">Encoding: <strong>get_dummies(drop_first=True, dtype=int)</strong></span>'
        f'</div>'
        f'</div>',
        unsafe_allow_html=True,
    )

    # C. Feature Importance (extracted directly from the loaded model)
    importance_df = get_feature_importance_df(model, feature_columns, top_n=10)
    if importance_df is not None and not importance_df.empty:
        max_importance = float(importance_df["importance"].max()) or 1.0
        rows_html = []
        for idx, row in importance_df.iterrows():
            raw_name = str(row["feature"])
            friendly_name = FEATURE_DISPLAY_NAMES.get(raw_name, raw_name.replace("_", " "))
            imp_val = float(row["importance"])
            imp_pct = imp_val * 100.0
            bar_pct = (imp_val / max_importance) * 100.0
            rows_html.append(
                f'<div class="fi-row">'
                f'<div class="fi-rank">#{idx + 1}</div>'
                f'<div class="fi-name-wrap">'
                f'<span class="fi-name">{html.escape(friendly_name)}</span>'
                f'<span class="fi-raw">{html.escape(raw_name)}</span>'
                f'</div>'
                f'<div class="fi-bar-bg"><div class="fi-bar-fill" style="width:{bar_pct:.1f}%;"></div></div>'
                f'<div class="fi-value">{imp_pct:.2f}%</div>'
                f'</div>'
            )

        st.markdown(
            f'<div class="dark-panel">'
            f'<div class="panel-eyebrow">Live Model Attributes</div>'
            f'<div class="panel-title">Top 10 Feature Importances</div>'
            f'<div class="panel-desc">'
            f'Relative contribution values retrieved directly from <code style="color:#5EEAD4;background:#0B1322;padding:2px 6px;border-radius:5px;">model.feature_importances_</code> in the loaded Random Forest model.'
            f'</div>'
            f'<div class="fi-chart">{"".join(rows_html)}</div>'
            f'</div>',
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            '<div class="dark-panel">'
            '<div class="panel-eyebrow">Feature Importance</div>'
            '<div class="panel-title">Unavailable for current model</div>'
            '<div class="panel-desc">'
            'The loaded model artifact does not expose <code>feature_importances_</code> matching the saved feature column list.'
            '</div>'
            '</div>',
            unsafe_allow_html=True,
        )


# =====================================================
# PAGE 4: ABOUT PROJECT
# =====================================================


def render_about_page() -> None:
    st.markdown('<div class="page-title">About CHURNIQ</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="page-subtitle">'
        'Architecture, dataset background, technology stack, and deployment overview.'
        '</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        '<div class="grid-2">'
        '<div class="dark-panel" style="margin-bottom:0;">'
        '<div class="panel-eyebrow">A &middot; Project Overview</div>'
        '<div class="panel-title">Customer Churn Prediction Platform</div>'
        '<div class="panel-desc">'
        'CHURNIQ transforms a trained machine learning pipeline into an interactive dark-mode SaaS dashboard. '
        'It enables analysts and retention teams to evaluate individual telecom customer profiles, inspect model confidence, '
        'and understand key churn drivers through a clean, structured workflow.'
        '</div>'
        '</div>'
        '<div class="dark-panel" style="margin-bottom:0;">'
        '<div class="panel-eyebrow">B &middot; Project Objective</div>'
        '<div class="panel-title">Identify At-Risk Telecom Customers</div>'
        '<div class="panel-desc">'
        'The primary objective is to predict whether a telecom customer is likely to leave the service (Churn: Yes) '
        'or remain subscribed (Churn: No), providing real-time probability estimates so businesses can focus retention efforts effectively.'
        '</div>'
        '</div>'
        '</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        '<div class="grid-3" style="margin-bottom:16px;">'
        '<div class="dark-panel" style="margin-bottom:0;">'
        '<div class="panel-eyebrow">C &middot; Dataset</div>'
        '<div class="panel-title">IBM Telco Customer Churn</div>'
        '<div class="panel-desc">'
        '7,043 total customer records split into <strong>4,930 training rows</strong> and <strong>2,113 testing rows</strong>. '
        '<code>customerID</code> was removed and categorical features were encoded using <code>pd.get_dummies(drop_first=True, dtype=int)</code>.'
        '</div>'
        '</div>'
        '<div class="dark-panel" style="margin-bottom:0;">'
        '<div class="panel-eyebrow">E &middot; Machine Learning Algorithm</div>'
        '<div class="panel-title">Random Forest Classifier</div>'
        '<div class="panel-desc">'
        'Tuned ensemble model configured with <strong>200 estimators</strong>, <strong>maximum depth of 10</strong>, '
        'and <strong>balanced class weights</strong> across 30 aligned input columns.'
        '</div>'
        '</div>'
        '<div class="dark-panel" style="margin-bottom:0;">'
        '<div class="panel-eyebrow">F &middot; Deployment</div>'
        '<div class="panel-title">Render</div>'
        '<div class="panel-desc">'
        'Packaged for lightweight cloud deployment on Render using Python 3.12, Streamlit, and serialized Joblib artifacts.'
        '</div>'
        '</div>'
        '</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        '<div class="dark-panel">'
        '<div class="panel-eyebrow">D &middot; Technologies Used</div>'
        '<div class="panel-title">Core Stack</div>'
        '<div class="chip-row">'
        '<span class="tech-chip">Python</span>'
        '<span class="tech-chip">Pandas</span>'
        '<span class="tech-chip">NumPy</span>'
        '<span class="tech-chip">Scikit-learn</span>'
        '<span class="tech-chip">Streamlit</span>'
        '<span class="tech-chip">Joblib</span>'
        '</div>'
        '</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        '<div class="dark-panel">'
        '<div class="panel-eyebrow">G &middot; Project Files</div>'
        '<div class="panel-title" style="margin-bottom:12px;">Repository Structure</div>'
        '<div class="file-row"><span class="file-name">app.py</span><span class="file-role">CHURNIQ Streamlit application, dark UI design system, and inference flow.</span></div>'
        '<div class="file-row"><span class="file-name">customer_churn_model.pkl</span><span class="file-role">Serialized tuned Random Forest Classifier loaded via Joblib.</span></div>'
        '<div class="file-row"><span class="file-name">feature_columns.pkl</span><span class="file-role">Saved list of 30 training feature columns preserving order and schema.</span></div>'
        '<div class="file-row"><span class="file-name">requirements.txt</span><span class="file-role">Python package dependencies for local execution and Render deployment.</span></div>'
        '</div>',
        unsafe_allow_html=True,
    )


# =====================================================
# MAIN APPLICATION
# =====================================================


def main() -> None:
    inject_styles()

    model, feature_columns = load_model()

    if "nav_page" not in st.session_state:
        st.session_state["nav_page"] = "Overview"

    if "last_result" not in st.session_state:
        st.session_state["last_result"] = None

    selected_page = render_sidebar(feature_columns)
    render_top_header(selected_page)

    if selected_page == "Overview":
        render_overview_page(feature_columns)
    elif selected_page == "Customer Prediction":
        render_prediction_page(model, feature_columns)
    elif selected_page == "Model Insights":
        render_model_insights_page(model, feature_columns)
    elif selected_page == "About Project":
        render_about_page()

    render_footer()


main()
