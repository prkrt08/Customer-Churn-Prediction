import streamlit as st
import pandas as pd
import joblib

# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="ChurnIQ | Customer Churn Prediction",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded",
)

# =====================================================
# SESSION STATE DEFAULTS & FORM RESET
# =====================================================

if "nav_page" not in st.session_state:
    st.session_state["nav_page"] = "Overview"

if "form_reset_id" not in st.session_state:
    st.session_state["form_reset_id"] = 0

FORM_FIELD_KEYS = [
    "gender",
    "senior_citizen",
    "partner",
    "dependents",
    "tenure",
    "phone_service",
    "multiple_lines",
    "internet_service",
    "online_security",
    "online_backup",
    "device_protection",
    "tech_support",
    "streaming_tv",
    "streaming_movies",
    "contract",
    "paperless_billing",
    "payment_method",
    "monthly_charges",
    "total_charges",
]


def _reset_form():
    old_id = st.session_state["form_reset_id"]
    for field_key in FORM_FIELD_KEYS:
        st.session_state.pop(f"{field_key}_{old_id}", None)
    st.session_state["form_reset_id"] = old_id + 1
    st.session_state["nav_page"] = "Predict"


# =====================================================
# DARK NAVY & TEAL DESIGN SYSTEM
# =====================================================

st.markdown(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

:root {
    --bg-app: #070D18;
    --bg-panel: #0F192A;
    --bg-panel-soft: #0C1423;
    --border-subtle: #1C2B42;
    --border-hover: #2C4263;
    --border-input: #243652;
    --text-primary: #F1F5F9;
    --text-heading: #FFFFFF;
    --text-secondary: #94A3B8;
    --text-muted: #64748B;
    --text-placeholder: #6E829F;
    --teal-main: #14B8A6;
    --teal-light: #2DD4BF;
    --teal-soft: rgba(45, 212, 191, 0.11);
    --teal-border: rgba(45, 212, 191, 0.30);
    --coral-text: #FB7185;
    --coral-soft: rgba(251, 113, 133, 0.12);
    --coral-border: rgba(251, 113, 133, 0.36);
    --warn-bg: rgba(251, 191, 36, 0.10);
    --warn-border: rgba(251, 191, 36, 0.32);
    --warn-text: #FCD34D;
    --track-bg: #1A2840;
    --card-shadow: 0 16px 40px -24px rgba(0, 0, 0, 0.80);
    --btn-shadow: 0 10px 26px -8px rgba(20, 184, 166, 0.52);
}

html, body, .stApp, [class*="css"] {
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
}

.stApp {
    background-color: var(--bg-app);
    background-image:
        radial-gradient(circle at 86% 4%, rgba(20, 184, 166, 0.09) 0%, transparent 40%),
        radial-gradient(circle at 12% 94%, rgba(45, 212, 191, 0.05) 0%, transparent 38%);
    color: var(--text-primary);
}

.block-container {
    max-width: 1200px;
    padding-top: 1.5rem;
    padding-bottom: 3rem;
}

header[data-testid="stHeader"] {
    background: transparent !important;
}

/* Custom Scrollbar */
::-webkit-scrollbar {
    width: 8px;
    height: 8px;
}

::-webkit-scrollbar-track {
    background: var(--bg-app);
}

::-webkit-scrollbar-thumb {
    background: #23344F;
    border-radius: 999px;
}

::-webkit-scrollbar-thumb:hover {
    background: #334C73;
}

/* ===================================================
   LEFT SIDEBAR (EXPANDED & COLLAPSED)
   =================================================== */
section[data-testid="stSidebar"] {
    background: #08101C !important;
    border-right: 1px solid #162235 !important;
    box-shadow: none;
    min-width: 272px;
    max-width: 292px;
}

section[data-testid="stSidebar"] > div:first-child {
    position: relative;
    display: flex;
    flex-direction: column;
    min-height: 100vh;
    padding: 1.15rem 1.25rem 1.35rem 1.25rem;
}

/* Align Collapse Button on Same Row as Brand Header */
div[data-testid="stSidebarHeader"] {
    position: absolute !important;
    top: 1.25rem !important;
    right: 1rem !important;
    left: auto !important;
    width: auto !important;
    min-height: 0 !important;
    padding: 0 !important;
    margin: 0 !important;
    background: transparent !important;
    z-index: 10;
}

div[data-testid="stSidebarUserContent"] {
    padding-top: 0 !important;
    flex: 1 1 auto !important;
    display: flex !important;
    flex-direction: column !important;
}

div[data-testid="stSidebarUserContent"] > div:first-child {
    flex: 1 1 auto !important;
    display: flex !important;
    flex-direction: column !important;
}

div[data-testid="stSidebarUserContent"] div[data-testid="stVerticalBlock"] {
    flex: 1 1 auto !important;
    display: flex !important;
    flex-direction: column !important;
}

div[data-testid="stSidebarUserContent"] div[data-testid="stVerticalBlock"] > div:last-child {
    margin-top: auto !important;
}

/* Collapse Button (Expanded — Minimal Ghost Icon) */
button[data-testid="stSidebarCollapseButton"] {
    width: 30px !important;
    height: 30px !important;
    min-height: 30px !important;
    padding: 0 !important;
    border-radius: 7px !important;
    background: transparent !important;
    border: 1px solid transparent !important;
    color: #94A3B8 !important;
    display: inline-flex !important;
    align-items: center !important;
    justify-content: center !important;
    box-shadow: none !important;
    transition: background-color 0.16s ease, color 0.16s ease, border-color 0.16s ease !important;
}

button[data-testid="stSidebarCollapseButton"]:hover {
    background: rgba(255, 255, 255, 0.06) !important;
    border-color: rgba(148, 163, 184, 0.18) !important;
    color: var(--teal-light) !important;
}

button[data-testid="stSidebarCollapseButton"] svg {
    width: 17px !important;
    height: 17px !important;
    color: currentColor !important;
    fill: currentColor !important;
}

/* Expand Button (Collapsed) */
button[data-testid="collapsedControl"],
div[data-testid="stSidebarCollapsedControl"] button {
    width: 36px !important;
    height: 36px !important;
    min-height: 36px !important;
    padding: 0 !important;
    border-radius: 10px !important;
    background: rgba(15, 25, 42, 0.72) !important;
    border: 1px solid var(--border-subtle) !important;
    color: var(--text-secondary) !important;
    display: inline-flex !important;
    align-items: center !important;
    justify-content: center !important;
    box-shadow: none !important;
    transition: border-color 0.16s ease, background-color 0.16s ease, color 0.16s ease, transform 0.14s ease !important;
}

button[data-testid="collapsedControl"]:hover,
div[data-testid="stSidebarCollapsedControl"] button:hover {
    background: var(--teal-soft) !important;
    border-color: var(--teal-border) !important;
    color: var(--teal-light) !important;
    transform: translateY(-1px);
}

button[data-testid="collapsedControl"] svg,
div[data-testid="stSidebarCollapsedControl"] button svg {
    width: 18px !important;
    height: 18px !important;
    color: currentColor !important;
    fill: currentColor !important;
}

div[data-testid="stSidebarCollapsedControl"] {
    top: 0.9rem !important;
    left: 0.9rem !important;
}

/* Sidebar Brand Row (No Box) */
.sb-brand-row {
    display: flex;
    align-items: center;
    gap: 13px;
    padding: 2px 36px 20px 0;
}

.brand-icon {
    width: 44px;
    height: 44px;
    border-radius: 12px;
    background: linear-gradient(135deg, #5EEAD4 0%, #14B8A6 48%, #0D9488 100%);
    display: flex;
    align-items: center;
    justify-content: center;
    box-shadow: 0 10px 22px -6px rgba(20, 184, 166, 0.60), inset 0 1px 0 rgba(255, 255, 255, 0.35);
    flex-shrink: 0;
}

.sb-brand-row .brand-icon {
    width: 42px;
    height: 42px;
    border-radius: 11px;
    background: linear-gradient(135deg, #2DD4BF 0%, #14B8A6 100%);
    box-shadow: none;
}

.brand-icon-sm {
    width: 34px;
    height: 34px;
    border-radius: 9px;
}

.sb-brand-text {
    display: flex;
    flex-direction: column;
    min-width: 0;
}

.sb-brand-name {
    color: var(--text-heading);
    font-size: 18.5px;
    font-weight: 700;
    letter-spacing: -0.01em;
    line-height: 1.15;
}

.sb-brand-tagline {
    color: #14B8A6;
    font-size: 10.5px;
    font-weight: 700;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    margin-top: 3px;
}

.sb-divider {
    height: 1px;
    background: rgba(148, 163, 184, 0.16);
    margin: 0 0 22px 0;
}

.sb-section-label {
    color: #6B7C93;
    font-size: 11px;
    font-weight: 600;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    padding: 0 2px 12px 2px;
}

/* Sidebar Navigation Links (Flat, No Enclosing Box) */
section[data-testid="stSidebar"] div[data-testid="stRadio"] > label {
    display: none;
}

section[data-testid="stSidebar"] div[data-testid="stRadio"] div[role="radiogroup"] {
    display: flex;
    flex-direction: column;
    gap: 8px;
    background: transparent;
    border: none;
    padding: 0;
}

section[data-testid="stSidebar"] div[data-testid="stRadio"] label[data-baseweb="radio"] {
    position: relative;
    width: 100%;
    box-sizing: border-box;
    margin: 0 !important;
    padding: 13px 34px 13px 16px !important;
    border-radius: 11px;
    cursor: pointer;
    border: 1px solid transparent;
    background: transparent;
    transition: background-color 0.16s ease, border-color 0.16s ease;
}

section[data-testid="stSidebar"] div[data-testid="stRadio"] label[data-baseweb="radio"] > div:first-child {
    display: none !important;
}

section[data-testid="stSidebar"] div[data-testid="stRadio"] label[data-baseweb="radio"] p {
    color: #CBD5E1 !important;
    font-size: 14.8px !important;
    font-weight: 500 !important;
    letter-spacing: -0.005em;
    line-height: 1.25 !important;
    margin: 0 !important;
    display: flex;
    align-items: center;
    gap: 10px;
}

section[data-testid="stSidebar"] div[data-testid="stRadio"] label[data-baseweb="radio"]:hover {
    background-color: rgba(255, 255, 255, 0.04);
}

section[data-testid="stSidebar"] div[data-testid="stRadio"] label[data-baseweb="radio"]:hover p {
    color: var(--text-heading) !important;
}

section[data-testid="stSidebar"] div[data-testid="stRadio"] label[data-baseweb="radio"]:has(input:checked) {
    background: linear-gradient(90deg, rgba(20, 184, 166, 0.24) 0%, rgba(16, 118, 108, 0.16) 100%);
    border: 1px solid rgba(45, 212, 191, 0.14);
}

section[data-testid="stSidebar"] div[data-testid="stRadio"] label[data-baseweb="radio"]:has(input:checked) p {
    color: #34D399 !important;
    font-weight: 600 !important;
}

section[data-testid="stSidebar"] div[data-testid="stRadio"] label[data-baseweb="radio"]:has(input:checked)::after {
    content: "";
    position: absolute;
    right: 16px;
    top: 50%;
    transform: translateY(-50%);
    width: 6.5px;
    height: 6.5px;
    border-radius: 999px;
    background-color: #2DD4BF;
    box-shadow: 0 0 8px rgba(45, 212, 191, 0.45);
}

/* Sidebar Bottom Footer (Flat, No Box) */
.sb-bottom-wrap {
    padding-top: 28px;
}

.sb-bottom-divider {
    height: 1px;
    background: rgba(148, 163, 184, 0.16);
    margin: 0 0 18px 0;
}

.sb-bottom-title {
    color: #8EA0B8;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    margin: 0 0 12px 0;
}

.sb-bottom-text {
    color: #8EA0B8;
    font-size: 12.6px;
    line-height: 1.5;
    margin: 0 0 10px 0;
}

.sb-bottom-meta {
    color: #5E7088;
    font-size: 12px;
    line-height: 1.4;
    margin: 0;
}

/* ===================================================
   ALL INPUT FIELDS — STRICTLY TRANSPARENT EVERYWHERE
   =================================================== */
div[data-testid="stWidgetLabel"] p,
div[data-testid="stForm"] label {
    color: var(--text-primary) !important;
    font-size: 13px !important;
    font-weight: 500 !important;
    letter-spacing: 0.005em;
}

/* ===================================================
   SELECT BOXES — EXACT SAME DESIGN AS NUMBER INPUTS
   =================================================== */
div[data-testid="stSelectbox"] > div,
div[data-testid="stSelectbox"] div[data-baseweb="select"] {
    background-color: transparent !important;
}

div[data-testid="stSelectbox"] div[data-baseweb="select"] > div,
div[data-baseweb="select"] > div {
    background-color: transparent !important;
    border: 1px solid var(--border-input) !important;
    border-radius: 10px !important;
    min-height: 44px !important;
    box-shadow: none !important;
    overflow: hidden;
    transition: border-color 0.16s ease, box-shadow 0.16s ease;
}

div[data-testid="stSelectbox"] div[data-baseweb="select"] > div:hover,
div[data-baseweb="select"] > div:hover {
    background-color: transparent !important;
    border-color: rgba(45, 212, 191, 0.50) !important;
}

div[data-testid="stSelectbox"] div[data-baseweb="select"] > div:focus-within,
div[data-testid="stSelectbox"] div[data-baseweb="select"] > div:active,
div[data-testid="stSelectbox"] div[data-baseweb="select"] > div[aria-expanded="true"],
div[data-testid="stSelectbox"] div[data-baseweb="select"]:has([aria-expanded="true"]) > div,
div[data-baseweb="select"] > div:focus-within,
div[data-baseweb="select"] > div:active,
div[data-baseweb="select"] > div[aria-expanded="true"] {
    background-color: transparent !important;
    border-color: var(--teal-light) !important;
    box-shadow: 0 0 0 3px rgba(45, 212, 191, 0.14) !important;
}

/* Strip nested fills/borders inside select box wrappers (matches number input) */
div[data-testid="stSelectbox"] div[data-baseweb="select"] > div div,
div[data-testid="stSelectbox"] div[data-baseweb="select"] > div input,
div[data-testid="stSelectbox"] div[data-baseweb="select"] > div button,
div[data-baseweb="select"] > div div,
div[data-baseweb="select"] > div input,
div[data-baseweb="select"] > div button {
    background-color: transparent !important;
    border: none !important;
    outline: none !important;
    box-shadow: none !important;
}

/* Match number input right-side control divider on the select box arrow zone */
div[data-testid="stSelectbox"] div[data-baseweb="select"] > div > div:last-child,
div[data-baseweb="select"] > div > div:last-child {
    border-left: 1px solid var(--border-subtle) !important;
    align-self: stretch !important;
    display: flex !important;
    align-items: center !important;
    padding: 0 10px !important;
    transition: background-color 0.14s ease !important;
}

div[data-testid="stSelectbox"] div[data-baseweb="select"] > div > div:last-child:hover,
div[data-baseweb="select"] > div > div:last-child:hover {
    background-color: rgba(45, 212, 191, 0.12) !important;
}

div[data-testid="stSelectbox"] div[data-baseweb="select"] div,
div[data-testid="stSelectbox"] div[data-baseweb="select"] span,
div[data-testid="stSelectbox"] div[data-baseweb="select"] input,
div[data-baseweb="select"] div,
div[data-baseweb="select"] span,
div[data-baseweb="select"] input {
    background-color: transparent !important;
    color: var(--text-primary) !important;
    -webkit-text-fill-color: var(--text-primary) !important;
    font-size: 14px !important;
}

div[data-testid="stSelectbox"] div[data-baseweb="select"] input,
div[data-baseweb="select"] input {
    min-height: 42px !important;
}

div[data-testid="stSelectbox"] div[data-baseweb="select"] input::placeholder,
div[data-baseweb="select"] input::placeholder {
    color: var(--text-placeholder) !important;
    -webkit-text-fill-color: var(--text-placeholder) !important;
    opacity: 1 !important;
}

div[data-testid="stSelectbox"] div[data-baseweb="select"] svg,
div[data-baseweb="select"] svg {
    color: var(--text-secondary) !important;
    fill: var(--text-secondary) !important;
    background-color: transparent !important;
    transition: color 0.14s ease, fill 0.14s ease;
}

div[data-testid="stSelectbox"] div[data-baseweb="select"]:hover svg,
div[data-testid="stSelectbox"] div[data-baseweb="select"]:focus-within svg,
div[data-baseweb="select"]:hover svg,
div[data-baseweb="select"]:focus-within svg {
    color: var(--teal-light) !important;
    fill: var(--teal-light) !important;
}

/* Opened Dropdown Menu Portal (BaseWeb + Streamlit Virtual Dropdown) */
div[data-baseweb="popover"],
div[data-baseweb="popover"] > div,
div[data-baseweb="popover"] ul[data-testid="stSelectboxVirtualDropdown"],
div[data-baseweb="menu"],
ul[role="listbox"],
ul[data-testid="stSelectboxVirtualDropdown"],
div[data-testid="stSelectboxVirtualDropdown"] {
    background: #0C1628 !important;
}

div[data-baseweb="popover"] > div {
    border: 1px solid var(--border-input) !important;
    border-radius: 12px !important;
    box-shadow: 0 20px 44px -16px rgba(0, 0, 0, 0.88), 0 0 0 1px rgba(45, 212, 191, 0.08) !important;
    padding: 5px !important;
    overflow: hidden !important;
}

/* Keep inner virtual list wrappers flush and dark navy (no grey strip) */
div[data-baseweb="popover"] > div > div,
div[data-baseweb="popover"] div[data-baseweb="menu"],
div[data-baseweb="popover"] ul[role="listbox"],
div[data-baseweb="popover"] div[data-testid="stSelectboxVirtualDropdown"],
div[data-baseweb="popover"] div[data-testid="stSelectboxVirtualDropdown"] > div {
    background: transparent !important;
    border: none !important;
    box-shadow: none !important;
}

/* Dropdown Scrollbar */
div[data-baseweb="popover"] ul[role="listbox"]::-webkit-scrollbar,
div[data-testid="stSelectboxVirtualDropdown"]::-webkit-scrollbar {
    width: 6px;
}

div[data-baseweb="popover"] ul[role="listbox"]::-webkit-scrollbar-track,
div[data-testid="stSelectboxVirtualDropdown"]::-webkit-scrollbar-track {
    background: #0B1424;
}

div[data-baseweb="popover"] ul[role="listbox"]::-webkit-scrollbar-thumb,
div[data-testid="stSelectboxVirtualDropdown"]::-webkit-scrollbar-thumb {
    background: #243652;
    border-radius: 999px;
}

div[data-baseweb="popover"] ul[role="listbox"]::-webkit-scrollbar-thumb:hover,
div[data-testid="stSelectboxVirtualDropdown"]::-webkit-scrollbar-thumb:hover {
    background: #335075;
}

/* Dropdown Options — Default State */
div[data-baseweb="popover"] li[role="option"],
div[data-baseweb="popover"] li[data-baseweb="menu-item"],
div[data-testid="stSelectboxVirtualDropdown"] li[role="option"],
ul[role="listbox"] li[role="option"] {
    background: transparent !important;
    color: #E2E8F0 !important;
    -webkit-text-fill-color: #E2E8F0 !important;
    font-size: 13.8px !important;
    font-weight: 450 !important;
    line-height: 1.4 !important;
    padding: 9px 13px !important;
    border-radius: 8px !important;
    margin: 2px 2px !important;
    cursor: pointer !important;
    border-left: 2px solid transparent !important;
    transition: background-color 0.12s ease, color 0.12s ease, border-color 0.12s ease !important;
}

div[data-baseweb="popover"] li[role="option"] *,
ul[role="listbox"] li[role="option"] * {
    color: inherit !important;
    -webkit-text-fill-color: inherit !important;
    background: transparent !important;
}

/* Dropdown Options — Hovered / Focused State */
div[data-baseweb="popover"] li[role="option"]:hover,
div[data-baseweb="popover"] li[role="option"]:focus,
div[data-baseweb="popover"] li[role="option"][data-highlighted="true"],
div[data-baseweb="popover"] li[data-baseweb="menu-item"]:hover,
div[data-testid="stSelectboxVirtualDropdown"] li[role="option"]:hover,
ul[role="listbox"] li[role="option"]:hover {
    background: rgba(45, 212, 191, 0.11) !important;
    color: #F8FAFC !important;
    -webkit-text-fill-color: #F8FAFC !important;
}

/* Dropdown Options — Selected State */
div[data-baseweb="popover"] li[role="option"][aria-selected="true"],
div[data-baseweb="popover"] li[data-baseweb="menu-item"][aria-selected="true"],
div[data-testid="stSelectboxVirtualDropdown"] li[role="option"][aria-selected="true"],
ul[role="listbox"] li[role="option"][aria-selected="true"] {
    background: rgba(45, 212, 191, 0.16) !important;
    color: #5EEAD4 !important;
    -webkit-text-fill-color: #5EEAD4 !important;
    font-weight: 600 !important;
    border-left: 2px solid #2DD4BF !important;
}

div[data-baseweb="popover"] li[role="option"][aria-selected="true"]:hover,
ul[role="listbox"] li[role="option"][aria-selected="true"]:hover {
    background: rgba(45, 212, 191, 0.22) !important;
    color: #99F6E4 !important;
    -webkit-text-fill-color: #99F6E4 !important;
}

/* Disabled / No-Results Option */
div[data-baseweb="popover"] li[role="option"][aria-disabled="true"],
ul[role="listbox"] li[role="option"][aria-disabled="true"] {
    background: transparent !important;
    color: var(--text-muted) !important;
    -webkit-text-fill-color: var(--text-muted) !important;
    cursor: default !important;
}

/* Number Inputs (Transparent, Single 1px Border) */
div[data-testid="stNumberInputContainer"],
div[data-testid="stNumberInput"] > div > div[data-baseweb="input"] {
    background-color: transparent !important;
    border: 1px solid var(--border-input) !important;
    border-radius: 10px !important;
    min-height: 44px !important;
    box-shadow: none !important;
    overflow: hidden;
    transition: border-color 0.16s ease, box-shadow 0.16s ease;
}

div[data-testid="stNumberInputContainer"]:hover,
div[data-testid="stNumberInput"] > div > div[data-baseweb="input"]:hover {
    border-color: rgba(45, 212, 191, 0.50) !important;
}

div[data-testid="stNumberInputContainer"]:focus-within,
div[data-testid="stNumberInput"] > div > div[data-baseweb="input"]:focus-within {
    border-color: var(--teal-light) !important;
    box-shadow: 0 0 0 3px rgba(45, 212, 191, 0.14) !important;
}

/* Strip nested fills/borders inside input wrappers */
div[data-testid="stNumberInputContainer"] div[data-baseweb="input"],
div[data-testid="stNumberInputContainer"] div[data-baseweb="base-input"],
div[data-baseweb="base-input"],
div[data-baseweb="input"] > div {
    background-color: transparent !important;
    border: none !important;
    box-shadow: none !important;
}

div[data-testid="stNumberInput"] > div {
    background-color: transparent !important;
}

/* Fallback single border for older Streamlit number_input DOM */
div[data-testid="stNumberInput"] > div > div:not([data-testid="stNumberInputContainer"]) {
    background-color: transparent !important;
}

div[data-baseweb="input"] input,
div[data-baseweb="base-input"] input {
    background-color: transparent !important;
    color: var(--text-primary) !important;
    font-size: 14px !important;
    min-height: 42px !important;
}

div[data-baseweb="input"] input::placeholder,
div[data-baseweb="base-input"] input::placeholder {
    color: var(--text-placeholder) !important;
    opacity: 1 !important;
}

/* Prevent browser autofill from painting solid light backgrounds */
input:-webkit-autofill,
input:-webkit-autofill:hover,
input:-webkit-autofill:focus {
    -webkit-text-fill-color: var(--text-primary) !important;
    -webkit-box-shadow: 0 0 0 1000px #0F192A inset !important;
    transition: background-color 5000s ease-in-out 0s;
}

/* Transparent Number Input Stepper Buttons */
button[data-testid="stNumberInputStepDown"],
button[data-testid="stNumberInputStepUp"] {
    background-color: transparent !important;
    border: none !important;
    border-left: 1px solid var(--border-subtle) !important;
    border-radius: 0 !important;
    color: var(--text-secondary) !important;
    min-height: 42px !important;
    transition: background-color 0.14s ease, color 0.14s ease;
}

button[data-testid="stNumberInputStepDown"]:hover,
button[data-testid="stNumberInputStepUp"]:hover {
    background-color: rgba(45, 212, 191, 0.12) !important;
    color: var(--teal-light) !important;
}

/* ===================================================
   TOP HEADER
   =================================================== */
.top-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding-bottom: 16px;
    margin-bottom: 26px;
    border-bottom: 1px solid var(--border-subtle);
    flex-wrap: wrap;
    gap: 12px;
}

.top-header-left {
    display: flex;
    align-items: center;
    gap: 11px;
}

.top-header-title {
    color: var(--text-heading);
    font-size: 18px;
    font-weight: 800;
    letter-spacing: 0.03em;
    line-height: 1;
}

.top-header-sep {
    color: #334155;
    font-size: 15px;
}

.top-header-page {
    color: var(--text-secondary);
    font-size: 13.5px;
    font-weight: 500;
}

.top-header-pill {
    color: var(--teal-light);
    background: var(--teal-soft);
    border: 1px solid var(--teal-border);
    border-radius: 999px;
    padding: 5px 12px;
    font-size: 11.5px;
    font-weight: 600;
    letter-spacing: 0.02em;
}

/* Typography */
.page-heading {
    color: var(--text-heading);
    font-size: 31px;
    font-weight: 800;
    letter-spacing: -0.025em;
    margin: 0 0 8px 0;
    line-height: 1.2;
}

.page-subheading {
    color: var(--text-secondary);
    font-size: 15px;
    margin: 0 0 24px 0;
    line-height: 1.6;
}

/* ===================================================
   OVERVIEW WELCOME HERO (STRICTLY WELCOME ONLY)
   =================================================== */
.welcome-hero {
    position: relative;
    overflow: hidden;
    background: linear-gradient(135deg, #101E36 0%, #0C1628 58%, #0C232A 100%);
    border: 1px solid rgba(45, 212, 191, 0.26);
    border-radius: 20px;
    padding: 40px 38px;
    margin-bottom: 22px;
    box-shadow: var(--card-shadow);
    display: grid;
    grid-template-columns: 1.45fr 0.85fr;
    gap: 28px;
    align-items: center;
}

.welcome-hero::before {
    content: "";
    position: absolute;
    top: -80px;
    right: -60px;
    width: 260px;
    height: 260px;
    border-radius: 999px;
    background: radial-gradient(circle, rgba(45, 212, 191, 0.18) 0%, transparent 70%);
    pointer-events: none;
}

.hero-badge {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    background: rgba(45, 212, 191, 0.12);
    border: 1px solid rgba(45, 212, 191, 0.30);
    color: var(--teal-light);
    font-size: 11.5px;
    font-weight: 700;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    padding: 6px 13px;
    border-radius: 999px;
    margin-bottom: 18px;
}

.hero-dot {
    width: 6px;
    height: 6px;
    border-radius: 999px;
    background-color: var(--teal-light);
}

.hero-heading {
    color: var(--text-heading);
    font-size: 40px;
    font-weight: 800;
    letter-spacing: -0.03em;
    line-height: 1.12;
    margin: 0 0 14px 0;
}

.hero-accent {
    background: linear-gradient(90deg, #2DD4BF 0%, #5EEAD4 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.hero-copy {
    color: #A6B6CC;
    font-size: 15.8px;
    line-height: 1.68;
    max-width: 560px;
    margin: 0;
}

.hero-visual {
    display: flex;
    align-items: center;
    justify-content: center;
    position: relative;
    z-index: 1;
}

.hero-emblem {
    width: 190px;
    height: 190px;
    border-radius: 28px;
    background: linear-gradient(145deg, rgba(20, 184, 166, 0.16) 0%, rgba(10, 18, 34, 0.85) 100%);
    border: 1px solid rgba(45, 212, 191, 0.30);
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    gap: 12px;
    box-shadow: 0 24px 50px -20px rgba(20, 184, 166, 0.38), inset 0 1px 0 rgba(255, 255, 255, 0.08);
}

.hero-emblem-ring {
    width: 78px;
    height: 78px;
    border-radius: 20px;
    background: linear-gradient(135deg, #2DD4BF 0%, #0D9488 100%);
    display: flex;
    align-items: center;
    justify-content: center;
    box-shadow: 0 12px 26px -6px rgba(20, 184, 166, 0.55);
}

.hero-emblem-label {
    color: #E2E8F0;
    font-size: 13px;
    font-weight: 700;
    letter-spacing: 0.06em;
    text-transform: uppercase;
}

/* Feature Highlight & About Cards */
.card-grid-3 {
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 16px;
    margin-bottom: 24px;
}

.card-grid-2 {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 16px;
    margin-bottom: 18px;
}

.feature-card {
    background-color: var(--bg-panel);
    border: 1px solid var(--border-subtle);
    border-radius: 16px;
    padding: 22px 22px 20px 22px;
    box-shadow: var(--card-shadow);
    transition: border-color 0.16s ease, transform 0.16s ease;
}

.feature-card:hover {
    border-color: rgba(45, 212, 191, 0.32);
    transform: translateY(-2px);
}

.icon-tile {
    width: 42px;
    height: 42px;
    border-radius: 11px;
    background: var(--teal-soft);
    border: 1px solid var(--teal-border);
    display: flex;
    align-items: center;
    justify-content: center;
    margin-bottom: 15px;
}

.feature-title {
    color: var(--text-heading);
    font-size: 16px;
    font-weight: 700;
    margin: 0 0 7px 0;
}

.feature-desc {
    color: var(--text-secondary);
    font-size: 13.8px;
    line-height: 1.6;
    margin: 0;
}

/* About Hero Banner */
.about-hero {
    background: linear-gradient(135deg, #101E36 0%, #0E192D 60%, #0C2128 100%);
    border: 1px solid rgba(45, 212, 191, 0.24);
    border-radius: 18px;
    padding: 28px 30px;
    margin-bottom: 18px;
    box-shadow: var(--card-shadow);
    display: flex;
    align-items: center;
    gap: 20px;
    flex-wrap: wrap;
}

.about-brand-tile {
    width: 58px;
    height: 58px;
    border-radius: 15px;
    background: linear-gradient(135deg, #2DD4BF 0%, #0D9488 100%);
    display: flex;
    align-items: center;
    justify-content: center;
    box-shadow: 0 12px 26px -8px rgba(20, 184, 166, 0.55);
    flex-shrink: 0;
}

.about-title {
    color: var(--text-heading);
    font-size: 24px;
    font-weight: 800;
    letter-spacing: -0.02em;
    margin: 0 0 6px 0;
}

.about-copy {
    color: #A6B6CC;
    font-size: 14.8px;
    line-height: 1.62;
    max-width: 720px;
    margin: 0;
}

.step-badge {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    width: 28px;
    height: 28px;
    border-radius: 8px;
    background: var(--teal-soft);
    border: 1px solid var(--teal-border);
    color: var(--teal-light);
    font-size: 12px;
    font-weight: 800;
    margin-bottom: 12px;
}

/* Panels & Result Cards */
.panel-card {
    background-color: var(--bg-panel);
    border: 1px solid var(--border-subtle);
    border-radius: 16px;
    padding: 24px 26px;
    margin-bottom: 18px;
    box-shadow: var(--card-shadow);
    transition: border-color 0.15s ease;
}

.panel-card:hover {
    border-color: var(--border-hover);
}

.panel-eyebrow {
    color: var(--text-muted);
    font-size: 11.5px;
    font-weight: 700;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    margin-bottom: 10px;
}

.panel-body {
    color: var(--text-secondary);
    font-size: 14px;
    line-height: 1.6;
    margin-top: 6px;
}

.result-card-churn {
    border-left: 4px solid var(--coral-text);
}

.result-card-stay {
    border-left: 4px solid var(--teal-main);
}

.result-grid {
    display: grid;
    grid-template-columns: 1.45fr 1fr;
    gap: 20px;
    align-items: center;
}

.result-headline {
    font-size: 21px;
    font-weight: 750;
    line-height: 1.35;
    margin: 10px 0 4px 0;
}

.prob-hero {
    font-size: 42px;
    font-weight: 800;
    letter-spacing: -0.02em;
    line-height: 1.1;
    margin-top: 4px;
}

.prob-churn {
    color: var(--coral-text);
}

.prob-stay {
    color: var(--teal-light);
}

.status-pill {
    display: inline-flex;
    align-items: center;
    gap: 6px;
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
    color: var(--coral-text);
}

.pill-stay {
    background-color: var(--teal-soft);
    border: 1px solid var(--teal-border);
    color: var(--teal-light);
}

.bar-track {
    width: 100%;
    height: 10px;
    border-radius: 999px;
    background-color: var(--track-bg);
    overflow: hidden;
    margin-top: 12px;
}

.bar-fill-teal {
    height: 100%;
    border-radius: 999px;
    background: linear-gradient(90deg, #0D9488 0%, #2DD4BF 100%);
}

.bar-fill-coral {
    height: 100%;
    border-radius: 999px;
    background: linear-gradient(90deg, #E11D48 0%, #FB7185 100%);
}

.summary-grid {
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    gap: 12px;
    margin-top: 12px;
}

.summary-tile {
    background-color: var(--bg-panel-soft);
    border: 1px solid var(--border-subtle);
    border-radius: 11px;
    padding: 13px 15px;
}

.summary-label {
    color: var(--text-muted);
    font-size: 11px;
    font-weight: 600;
    letter-spacing: 0.06em;
    text-transform: uppercase;
}

.summary-value {
    color: var(--text-heading);
    font-size: 15px;
    font-weight: 700;
    margin-top: 5px;
}

.warn-banner {
    background-color: var(--warn-bg);
    border: 1px solid var(--warn-border);
    color: var(--warn-text);
    border-radius: 12px;
    padding: 13px 16px;
    font-size: 13.5px;
    font-weight: 500;
    margin-top: 14px;
    line-height: 1.5;
}

/* Streamlit Bordered Containers -> Form Cards */
div[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: var(--bg-panel);
    border: 1px solid var(--border-subtle);
    border-radius: 16px;
    padding: 20px 22px 16px 22px;
    box-shadow: var(--card-shadow);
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
    color: var(--text-heading);
    font-size: 16.5px;
    font-weight: 700;
    letter-spacing: -0.01em;
    margin: 0;
}

.section-description {
    color: var(--text-secondary);
    font-size: 13px;
    margin-top: 3px;
}

.section-pill {
    color: var(--teal-light);
    background: var(--teal-soft);
    border: 1px solid var(--teal-border);
    font-size: 11px;
    font-weight: 600;
    padding: 4px 10px;
    border-radius: 999px;
    white-space: nowrap;
}

/* Primary Buttons */
div.stButton > button,
div[data-testid="stFormSubmitButton"] > button {
    background: linear-gradient(135deg, #2DD4BF 0%, #14B8A6 55%, #0D9488 100%) !important;
    color: #042F2E !important;
    border: 1px solid rgba(94, 234, 212, 0.42) !important;
    border-radius: 12px !important;
    min-height: 50px !important;
    font-size: 14.8px !important;
    font-weight: 750 !important;
    letter-spacing: 0.01em !important;
    box-shadow: var(--btn-shadow) !important;
    transition: transform 0.15s ease, filter 0.15s ease !important;
}

div.stButton > button:hover,
div[data-testid="stFormSubmitButton"] > button:hover {
    filter: brightness(1.06);
    transform: translateY(-1px);
}

hr {
    border-color: var(--border-subtle) !important;
}

/* Minimal Footer */
.footer {
    text-align: center;
    color: var(--text-muted);
    font-size: 12.5px;
    padding-top: 24px;
    padding-bottom: 8px;
    margin-top: 30px;
    border-top: 1px solid var(--border-subtle);
}

@media (max-width: 960px) {
    .welcome-hero {
        grid-template-columns: 1fr;
        padding: 30px 24px;
    }
    .hero-heading {
        font-size: 31px;
    }
    .hero-visual {
        justify-content: flex-start;
    }
    .hero-emblem {
        width: 140px;
        height: 140px;
        border-radius: 22px;
    }
    .card-grid-3 {
        grid-template-columns: 1fr;
    }
    .card-grid-2 {
        grid-template-columns: 1fr;
    }
    .result-grid {
        grid-template-columns: 1fr;
    }
    .summary-grid {
        grid-template-columns: repeat(2, minmax(0, 1fr));
    }
}

@media (max-width: 560px) {
    .summary-grid {
        grid-template-columns: 1fr;
    }
}
</style>
    """,
    unsafe_allow_html=True,
)

# =====================================================
# LOAD TRAINED MODEL (EXACT ORIGINAL LOGIC)
# =====================================================

@st.cache_resource
def load_model():
    model = joblib.load("customer_churn_model.pkl")
    feature_columns = joblib.load("feature_columns.pkl")
    return model, feature_columns


model, feature_columns = load_model()

# =====================================================
# SHARED INLINE SVG ICONS
# =====================================================

BRAND_ICON_SVG = (
    '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" '
    'stroke="#042F2E" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">'
    '<path d="M3 17l5-5 4 4 9-9"></path>'
    '<path d="M16 7h5v5"></path>'
    "</svg>"
)

HERO_ICON_SVG = (
    '<svg width="38" height="38" viewBox="0 0 24 24" fill="none" '
    'stroke="#042F2E" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">'
    '<path d="M3 17l5-5 4 4 9-9"></path>'
    '<path d="M16 7h5v5"></path>'
    "</svg>"
)

USER_ICON_SVG = (
    '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" '
    'stroke="#2DD4BF" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
    '<path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"></path>'
    '<circle cx="12" cy="7" r="4"></circle>'
    "</svg>"
)

PULSE_ICON_SVG = (
    '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" '
    'stroke="#2DD4BF" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
    '<polyline points="22 12 18 12 15 21 9 3 6 12 2 12"></polyline>'
    "</svg>"
)

SHIELD_ICON_SVG = (
    '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" '
    'stroke="#2DD4BF" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
    '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path>'
    '<path d="M9 12l2 2 4-4"></path>'
    "</svg>"
)

COMPASS_ICON_SVG = (
    '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" '
    'stroke="#2DD4BF" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
    '<circle cx="12" cy="12" r="10"></circle>'
    '<polygon points="16.24 7.76 14.12 14.12 7.76 16.24 9.88 9.88 16.24 7.76"></polygon>'
    "</svg>"
)

# =====================================================
# LEFT SIDEBAR (3 PAGES ONLY)
# =====================================================

NAV_LABELS = {
    "Overview": "⌂   Overview",
    "Predict": "◈   Predict",
    "About": "ⓘ   About",
}

with st.sidebar:
    st.markdown(
        f'<div class="sb-brand-row">'
        f'<div class="brand-icon">{BRAND_ICON_SVG}</div>'
        f'<div class="sb-brand-text">'
        f'<div class="sb-brand-name">ChurnIQ</div>'
        f'<div class="sb-brand-tagline">Customer Insights</div>'
        f'</div>'
        f'</div>'
        f'<div class="sb-divider"></div>'
        f'<div class="sb-section-label">Main Menu</div>',
        unsafe_allow_html=True,
    )

    selected_page = st.radio(
        "MENU",
        ["Overview", "Predict", "About"],
        format_func=lambda page: NAV_LABELS[page],
        key="nav_page",
        label_visibility="collapsed",
    )

    st.markdown(
        '<div class="sb-bottom-wrap">'
        '<div class="sb-bottom-divider"></div>'
        '<div class="sb-bottom-title">About ChurnIQ</div>'
        '<p class="sb-bottom-text">'
        'Smarter customer insights. Simpler churn predictions.'
        '</p>'
        '<p class="sb-bottom-meta">Customer Intelligence Platform</p>'
        '</div>',
        unsafe_allow_html=True,
    )

# =====================================================
# APPLICATION HEADER
# =====================================================

st.markdown(
    f'<div class="top-header">'
    f'<div class="top-header-left">'
    f'<div class="brand-icon brand-icon-sm">{BRAND_ICON_SVG}</div>'
    f'<span class="top-header-title">ChurnIQ</span>'
    f'<span class="top-header-sep">/</span>'
    f'<span class="top-header-page">{selected_page}</span>'
    f'</div>'
    f'<div class="top-header-pill">Customer Churn Prediction</div>'
    f'</div>',
    unsafe_allow_html=True,
)

# =====================================================
# PAGE 1: OVERVIEW (WELCOME PAGE ONLY)
# =====================================================

if selected_page == "Overview":

    st.markdown(
        f'<div class="welcome-hero">'
        f'<div style="position:relative;z-index:1;">'
        f'<div class="hero-badge"><span class="hero-dot"></span>Customer Insights Workspace</div>'
        f'<h1 class="hero-heading">Welcome to <span class="hero-accent">ChurnIQ</span></h1>'
        f'<p class="hero-copy">'
        f'Understand customer retention with clarity. ChurnIQ helps you explore customer profiles '
        f'and predict customer churn in a clean, straightforward workspace.'
        f'</p>'
        f'</div>'
        f'<div class="hero-visual">'
        f'<div class="hero-emblem">'
        f'<div class="hero-emblem-ring">{HERO_ICON_SVG}</div>'
        f'<div class="hero-emblem-label">ChurnIQ</div>'
        f'</div>'
        f'</div>'
        f'</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        f'<div class="card-grid-3">'
        f'<div class="feature-card">'
        f'<div class="icon-tile">{USER_ICON_SVG}</div>'
        f'<div class="feature-title">Simple Customer Entry</div>'
        f'<p class="feature-desc">Fill in profile, service, and billing information through a clean, organized layout.</p>'
        f'</div>'
        f'<div class="feature-card">'
        f'<div class="icon-tile">{PULSE_ICON_SVG}</div>'
        f'<div class="feature-title">Instant Churn Guidance</div>'
        f'<p class="feature-desc">Receive a clear indication of whether a customer is likely to stay or leave.</p>'
        f'</div>'
        f'<div class="feature-card">'
        f'<div class="icon-tile">{SHIELD_ICON_SVG}</div>'
        f'<div class="feature-title">Built for Action</div>'
        f'<p class="feature-desc">Support timely retention conversations with an easy-to-read outcome.</p>'
        f'</div>'
        f'</div>',
        unsafe_allow_html=True,
    )

    def _go_to_predict():
        st.session_state["nav_page"] = "Predict"

    col_cta, _ = st.columns([1.05, 2.15])
    with col_cta:
        st.button(
            "Start Prediction →",
            use_container_width=True,
            on_click=_go_to_predict,
        )

# =====================================================
# PAGE 2: PREDICT (ORIGINAL 19 INPUTS & LOGIC PRESERVED)
# =====================================================

elif selected_page == "Predict":

    reset_id = st.session_state["form_reset_id"]

    st.markdown(
        '<div class="page-heading">Customer Risk Assessment</div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        '<div class="page-subheading">'
        'Complete the customer details below and submit to view the prediction.'
        '</div>',
        unsafe_allow_html=True,
    )

    with st.form(f"customer_form_{reset_id}"):

        # SECTION 1: CUSTOMER PROFILE

        with st.container(border=True):

            st.markdown(
                '<div class="section-header-row">'
                '<div>'
                '<div class="section-heading">Customer Profile</div>'
                '<div class="section-description">Personal details and primary service usage.</div>'
                '</div>'
                '<div class="section-pill">01 &middot; Profile</div>'
                '</div>',
                unsafe_allow_html=True,
            )

            col1, col2, col3 = st.columns(3)

            with col1:
                gender = st.selectbox(
                    "Gender",
                    ["Female", "Male"],
                    index=None,
                    placeholder="Select gender",
                    key=f"gender_{reset_id}",
                )

                senior_citizen = st.selectbox(
                    "Senior Citizen",
                    [0, 1],
                    format_func=lambda x: "Yes" if x == 1 else "No",
                    index=None,
                    placeholder="Select status",
                    key=f"senior_citizen_{reset_id}",
                )

                partner = st.selectbox(
                    "Partner",
                    ["Yes", "No"],
                    index=None,
                    placeholder="Select option",
                    key=f"partner_{reset_id}",
                )

            with col2:
                dependents = st.selectbox(
                    "Dependents",
                    ["Yes", "No"],
                    index=None,
                    placeholder="Select option",
                    key=f"dependents_{reset_id}",
                )

                tenure = st.number_input(
                    "Tenure (Months)",
                    min_value=0,
                    max_value=100,
                    value=0,
                    key=f"tenure_{reset_id}",
                )

                phone_service = st.selectbox(
                    "Phone Service",
                    ["Yes", "No"],
                    index=None,
                    placeholder="Select option",
                    key=f"phone_service_{reset_id}",
                )

            with col3:
                multiple_lines = st.selectbox(
                    "Multiple Lines",
                    ["No", "Yes", "No phone service"],
                    index=None,
                    placeholder="Select line option",
                    key=f"multiple_lines_{reset_id}",
                )

                internet_service = st.selectbox(
                    "Internet Service",
                    ["DSL", "Fiber optic", "No"],
                    index=None,
                    placeholder="Select internet type",
                    key=f"internet_service_{reset_id}",
                )

        st.write("")

        # SECTION 2: ADDITIONAL SERVICES

        with st.container(border=True):

            st.markdown(
                '<div class="section-header-row">'
                '<div>'
                '<div class="section-heading">Additional Services</div>'
                '<div class="section-description">Select the add-on services subscribed to by the customer.</div>'
                '</div>'
                '<div class="section-pill">02 &middot; Services</div>'
                '</div>',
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
                    index=None,
                    placeholder="Select service status",
                    key=f"online_security_{reset_id}",
                )

                online_backup = st.selectbox(
                    "Online Backup",
                    service_options,
                    index=None,
                    placeholder="Select service status",
                    key=f"online_backup_{reset_id}",
                )

            with col2:
                device_protection = st.selectbox(
                    "Device Protection",
                    service_options,
                    index=None,
                    placeholder="Select service status",
                    key=f"device_protection_{reset_id}",
                )

                tech_support = st.selectbox(
                    "Tech Support",
                    service_options,
                    index=None,
                    placeholder="Select service status",
                    key=f"tech_support_{reset_id}",
                )

            with col3:
                streaming_tv = st.selectbox(
                    "Streaming TV",
                    service_options,
                    index=None,
                    placeholder="Select service status",
                    key=f"streaming_tv_{reset_id}",
                )

                streaming_movies = st.selectbox(
                    "Streaming Movies",
                    service_options,
                    index=None,
                    placeholder="Select service status",
                    key=f"streaming_movies_{reset_id}",
                )

        st.write("")

        # SECTION 3: BILLING AND CONTRACT

        with st.container(border=True):

            st.markdown(
                '<div class="section-header-row">'
                '<div>'
                '<div class="section-heading">Billing &amp; Contract</div>'
                '<div class="section-description">Provide the customer\'s contract and billing details.</div>'
                '</div>'
                '<div class="section-pill">03 &middot; Billing</div>'
                '</div>',
                unsafe_allow_html=True,
            )

            col1, col2, col3 = st.columns(3)

            with col1:
                contract = st.selectbox(
                    "Contract",
                    ["Month-to-month", "One year", "Two year"],
                    index=None,
                    placeholder="Select contract term",
                    key=f"contract_{reset_id}",
                )

                paperless_billing = st.selectbox(
                    "Paperless Billing",
                    ["Yes", "No"],
                    index=None,
                    placeholder="Select billing option",
                    key=f"paperless_billing_{reset_id}",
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
                    index=None,
                    placeholder="Select payment method",
                    key=f"payment_method_{reset_id}",
                )

                monthly_charges = st.number_input(
                    "Monthly Charges ($)",
                    min_value=0.0,
                    value=0.0,
                    step=1.0,
                    key=f"monthly_charges_{reset_id}",
                )

            with col3:
                total_charges = st.number_input(
                    "Total Charges ($)",
                    min_value=0.0,
                    value=0.0,
                    step=1.0,
                    key=f"total_charges_{reset_id}",
                )

        st.write("")

        submitted = st.form_submit_button(
            "Predict Customer Churn",
            use_container_width=True,
        )

    # =================================================
    # PREDICTION LOGIC (EXACT ORIGINAL — UNCHANGED)
    # =================================================

    if submitted:

        required_selections = {
            "Gender": gender,
            "Senior Citizen": senior_citizen,
            "Partner": partner,
            "Dependents": dependents,
            "Phone Service": phone_service,
            "Multiple Lines": multiple_lines,
            "Internet Service": internet_service,
            "Online Security": online_security,
            "Online Backup": online_backup,
            "Device Protection": device_protection,
            "Tech Support": tech_support,
            "Streaming TV": streaming_tv,
            "Streaming Movies": streaming_movies,
            "Contract": contract,
            "Paperless Billing": paperless_billing,
            "Payment Method": payment_method,
        }
        missing_fields = [
            label for label, value in required_selections.items() if value is None
        ]

        if missing_fields:
            st.markdown(
                f'<div class="warn-banner">'
                f'Please select an option for all required fields before predicting: '
                f'{", ".join(missing_fields)}.'
                f'</div>',
                unsafe_allow_html=True,
            )

        else:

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

                is_churn = prediction == "Yes"
                card_cls = "result-card-churn" if is_churn else "result-card-stay"
                pill_cls = "pill-churn" if is_churn else "pill-stay"
                pill_text = "Churn Risk" if is_churn else "Likely to Stay"
                headline_text = (
                    "⚠️ This customer is likely to churn."
                    if is_churn
                    else "✅ This customer is likely to stay."
                )
                sub_text = (
                    "This profile indicates a higher likelihood of leaving."
                    if is_churn
                    else "This profile indicates a stronger likelihood of staying."
                )
                headline_color = "var(--coral-text)" if is_churn else "var(--teal-light)"
                prob_cls = "prob-churn" if is_churn else "prob-stay"
                bar_cls = "bar-fill-coral" if is_churn else "bar-fill-teal"
                bar_width = max(0.0, min(100.0, float(probability_percentage)))

                st.markdown(
                    f'<div class="panel-card {card_cls}">'
                    f'<div class="result-grid">'
                    f'<div>'
                    f'<div class="panel-eyebrow">Customer Status</div>'
                    f'<span class="status-pill {pill_cls}">{pill_text}</span>'
                    f'<div class="result-headline" style="color:{headline_color};">{headline_text}</div>'
                    f'<div class="panel-body" style="margin-top:4px;">{sub_text}</div>'
                    f'</div>'
                    f'<div>'
                    f'<div class="panel-eyebrow">Churn Probability</div>'
                    f'<div class="prob-hero {prob_cls}">{probability_percentage:.2f}%</div>'
                    f'<div class="bar-track"><div class="{bar_cls}" style="width:{bar_width:.1f}%;"></div></div>'
                    f'</div>'
                    f'</div>'
                    f'</div>',
                    unsafe_allow_html=True,
                )

                st.markdown(
                    f'<div class="panel-card">'
                    f'<div class="panel-eyebrow">Summary</div>'
                    f'<div class="summary-grid">'
                    f'<div class="summary-tile">'
                    f'<div class="summary-label">Contract</div>'
                    f'<div class="summary-value">{contract}</div>'
                    f'</div>'
                    f'<div class="summary-tile">'
                    f'<div class="summary-label">Tenure</div>'
                    f'<div class="summary-value">{tenure} Months</div>'
                    f'</div>'
                    f'<div class="summary-tile">'
                    f'<div class="summary-label">Monthly Charges</div>'
                    f'<div class="summary-value">${monthly_charges:,.2f}</div>'
                    f'</div>'
                    f'<div class="summary-tile">'
                    f'<div class="summary-label">Total Charges</div>'
                    f'<div class="summary-value">${total_charges:,.2f}</div>'
                    f'</div>'
                    f'</div>'
                    f'</div>',
                    unsafe_allow_html=True,
                )

            else:

                is_churn = prediction == "Yes"
                card_cls = "result-card-churn" if is_churn else "result-card-stay"
                pill_cls = "pill-churn" if is_churn else "pill-stay"
                pill_text = "Churn Risk" if is_churn else "Likely to Stay"
                headline_text = (
                    "⚠️ This customer is likely to churn."
                    if is_churn
                    else "✅ This customer is likely to stay."
                )
                headline_color = "var(--coral-text)" if is_churn else "var(--teal-light)"

                st.markdown(
                    f'<div class="panel-card {card_cls}">'
                    f'<div class="panel-eyebrow">Customer Status</div>'
                    f'<span class="status-pill {pill_cls}">{pill_text}</span>'
                    f'<div class="result-headline" style="color:{headline_color};">{headline_text}</div>'
                    f'</div>',
                    unsafe_allow_html=True,
                )

            st.write("")
            col_reset, _ = st.columns([1.05, 2.15])
            with col_reset:
                st.button(
                    "Reset to Default",
                    key=f"reset_after_predict_{reset_id}",
                    use_container_width=True,
                    on_click=_reset_form,
                )

# =====================================================
# PAGE 3: ABOUT (USER-FRIENDLY & CONCISE ONLY)
# =====================================================

elif selected_page == "About":

    st.markdown(
        '<div class="page-heading">About ChurnIQ</div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        '<div class="page-subheading">'
        'A simple, modern workspace for understanding whether customers are likely to stay or leave.'
        '</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        f'<div class="about-hero">'
        f'<div class="about-brand-tile">{HERO_ICON_SVG}</div>'
        f'<div>'
        f'<h2 class="about-title">ChurnIQ</h2>'
        f'<p class="about-copy">'
        f'ChurnIQ helps teams identify potential customer churn early by turning everyday profile, '
        f'service, and billing details into a clear, readable prediction.'
        f'</p>'
        f'</div>'
        f'</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        f'<div class="card-grid-2">'
        f'<div class="feature-card">'
        f'<div class="icon-tile">{COMPASS_ICON_SVG}</div>'
        f'<div class="feature-title">Our Purpose</div>'
        f'<p class="feature-desc">'
        f'To make customer retention decisions easier and faster by giving you a calm, focused place '
        f'to review customer details and recognize churn risk.'
        f'</p>'
        f'</div>'
        f'<div class="feature-card">'
        f'<div class="icon-tile">{SHIELD_ICON_SVG}</div>'
        f'<div class="feature-title">Simple to Use</div>'
        f'<p class="feature-desc">'
        f'Every field is grouped into clear sections with straightforward choices, so anyone can '
        f'complete an assessment in moments.'
        f'</p>'
        f'</div>'
        f'</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        '<div class="card-grid-3">'
        '<div class="feature-card">'
        '<div class="step-badge">1</div>'
        '<div class="feature-title">Open Predict</div>'
        '<p class="feature-desc">Select Predict from the sidebar menu to open the customer form.</p>'
        '</div>'
        '<div class="feature-card">'
        '<div class="step-badge">2</div>'
        '<div class="feature-title">Enter Details</div>'
        '<p class="feature-desc">Choose an option for each field and enter the customer\'s tenure and charges.</p>'
        '</div>'
        '<div class="feature-card">'
        '<div class="step-badge">3</div>'
        '<div class="feature-title">View Outcome</div>'
        '<p class="feature-desc">Click Predict Customer Churn to immediately see the result on screen.</p>'
        '</div>'
        '</div>',
        unsafe_allow_html=True,
    )

# =====================================================
# FOOTER
# =====================================================

st.markdown(
    '<div class="footer">ChurnIQ &middot; Customer Churn Prediction</div>',
    unsafe_allow_html=True,
)
