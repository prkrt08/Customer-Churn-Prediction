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
# SESSION STATE DEFAULTS
# =====================================================

if "nav_page" not in st.session_state:
    st.session_state["nav_page"] = "Overview"

if "last_result" not in st.session_state:
    st.session_state["last_result"] = None

if "theme_mode" not in st.session_state:
    st.session_state["theme_mode"] = None

# =====================================================
# THEME TOKENS (DARK / LIGHT / SYSTEM DEFAULT = DARK)
# =====================================================

DARK_THEME = {
    "bg_app": "#080E1A",
    "bg_glow": "radial-gradient(circle at 82% 8%, rgba(20, 184, 166, 0.08) 0%, transparent 42%)",
    "bg_sidebar": "#0B1220",
    "bg_panel": "#101A2B",
    "bg_panel_soft": "#0D1524",
    "bg_popover": "#101A2B",
    "border_subtle": "#1E2D45",
    "border_hover": "#2E4466",
    "border_input": "#253652",
    "text_primary": "#F1F5F9",
    "text_heading": "#FFFFFF",
    "text_secondary": "#94A3B8",
    "text_muted": "#64748B",
    "text_placeholder": "#6E819D",
    "teal_main": "#14B8A6",
    "teal_accent": "#2DD4BF",
    "teal_soft": "rgba(45, 212, 191, 0.12)",
    "teal_border": "rgba(45, 212, 191, 0.34)",
    "teal_text": "#2DD4BF",
    "coral_soft": "rgba(251, 113, 133, 0.12)",
    "coral_border": "rgba(251, 113, 133, 0.36)",
    "coral_text": "#FB7185",
    "warn_bg": "rgba(251, 191, 36, 0.10)",
    "warn_border": "rgba(251, 191, 36, 0.32)",
    "warn_text": "#FCD34D",
    "hover_overlay": "rgba(255, 255, 255, 0.045)",
    "option_hover": "rgba(45, 212, 191, 0.14)",
    "track_bg": "#1B2940",
    "btn_text": "#042F2E",
    "btn_shadow": "0 10px 24px -8px rgba(20, 184, 166, 0.50)",
    "card_shadow": "0 12px 32px -20px rgba(0, 0, 0, 0.72)",
    "scroll_track": "#080E1A",
    "scroll_thumb": "#243550",
    "scroll_thumb_hover": "#334E73",
    "stepper_bg": "#131F33",
    "stepper_hover": "#1C2D47",
}

LIGHT_THEME = {
    "bg_app": "#F4F7FB",
    "bg_glow": "radial-gradient(circle at 82% 8%, rgba(13, 148, 136, 0.06) 0%, transparent 44%)",
    "bg_sidebar": "#FFFFFF",
    "bg_panel": "#FFFFFF",
    "bg_panel_soft": "#F8FAFC",
    "bg_popover": "#FFFFFF",
    "border_subtle": "#E2E8F0",
    "border_hover": "#CBD5E1",
    "border_input": "#CBD5E1",
    "text_primary": "#0F172A",
    "text_heading": "#0A1220",
    "text_secondary": "#475569",
    "text_muted": "#64748B",
    "text_placeholder": "#64748B",
    "teal_main": "#0D9488",
    "teal_accent": "#0F766E",
    "teal_soft": "rgba(13, 148, 136, 0.10)",
    "teal_border": "rgba(13, 148, 136, 0.30)",
    "teal_text": "#0F766E",
    "coral_soft": "rgba(225, 29, 72, 0.08)",
    "coral_border": "rgba(225, 29, 72, 0.28)",
    "coral_text": "#BE123C",
    "warn_bg": "rgba(217, 119, 6, 0.08)",
    "warn_border": "rgba(217, 119, 6, 0.30)",
    "warn_text": "#B45309",
    "hover_overlay": "rgba(15, 23, 42, 0.04)",
    "option_hover": "rgba(13, 148, 136, 0.11)",
    "track_bg": "#E2E8F0",
    "btn_text": "#FFFFFF",
    "btn_shadow": "0 10px 22px -8px rgba(13, 148, 136, 0.42)",
    "card_shadow": "0 8px 26px -18px rgba(15, 23, 42, 0.18)",
    "scroll_track": "#F4F7FB",
    "scroll_thumb": "#CBD5E1",
    "scroll_thumb_hover": "#94A3B8",
    "stepper_bg": "#F1F5F9",
    "stepper_hover": "#E2E8F0",
}

active_theme_choice = st.session_state.get("theme_mode")
# System Default intentionally behaves identically to Dark Mode.
tokens = LIGHT_THEME if active_theme_choice == "Light Mode" else DARK_THEME

css_vars = "\n".join(
    f"    --{key.replace('_', '-')}: {value};"
    for key, value in tokens.items()
)

st.markdown(
    f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

:root {{
{css_vars}
}}

html, body, .stApp, [class*="css"] {{
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
}}

.stApp {{
    background-color: var(--bg-app);
    background-image: var(--bg-glow);
    color: var(--text-primary);
}}

.block-container {{
    max-width: 1220px;
    padding-top: 1.5rem;
    padding-bottom: 3rem;
}}

header[data-testid="stHeader"] {{
    background: transparent !important;
}}

/* Scrollbar */
::-webkit-scrollbar {{
    width: 8px;
    height: 8px;
}}

::-webkit-scrollbar-track {{
    background: var(--scroll-track);
}}

::-webkit-scrollbar-thumb {{
    background: var(--scroll-thumb);
    border-radius: 999px;
}}

::-webkit-scrollbar-thumb:hover {{
    background: var(--scroll-thumb-hover);
}}

/* Sidebar */
section[data-testid="stSidebar"] {{
    background-color: var(--bg-sidebar) !important;
    border-right: 1px solid var(--border-subtle) !important;
    min-width: 256px;
    max-width: 274px;
}}

section[data-testid="stSidebar"] > div:first-child {{
    padding: 1.4rem 1rem 1.5rem 1rem;
}}

button[data-testid="stSidebarCollapseButton"],
button[data-testid="collapsedControl"] {{
    color: var(--text-secondary) !important;
}}

.brand-bar {{
    display: flex;
    align-items: center;
    gap: 12px;
    padding: 2px 4px 18px 4px;
    border-bottom: 1px solid var(--border-subtle);
    margin-bottom: 18px;
}}

.brand-icon {{
    width: 38px;
    height: 38px;
    border-radius: 10px;
    background: linear-gradient(135deg, #14B8A6 0%, #0D9488 100%);
    display: flex;
    align-items: center;
    justify-content: center;
    box-shadow: 0 6px 16px -4px rgba(13, 148, 136, 0.40);
    flex-shrink: 0;
}}

.brand-wordmark {{
    color: var(--text-heading);
    font-size: 18.5px;
    font-weight: 800;
    letter-spacing: 0.04em;
    line-height: 1.1;
}}

/* Sidebar Navigation */
section[data-testid="stSidebar"] div[data-testid="stRadio"] > label {{
    display: none;
}}

section[data-testid="stSidebar"] div[data-testid="stRadio"] div[role="radiogroup"] {{
    display: flex;
    flex-direction: column;
    gap: 4px;
    background-color: var(--bg-panel);
    border: 1px solid var(--border-subtle);
    border-radius: 14px;
    padding: 12px 10px;
    box-shadow: var(--card-shadow);
}}

section[data-testid="stSidebar"] div[data-testid="stRadio"] div[role="radiogroup"]::before {{
    content: "MENU";
    display: block;
    color: var(--text-muted);
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 0.09em;
    padding: 3px 12px 8px 12px;
}}

section[data-testid="stSidebar"] div[data-testid="stRadio"] label[data-baseweb="radio"] {{
    margin: 0 !important;
    padding: 10px 12px !important;
    border-radius: 10px;
    cursor: pointer;
    border: 1px solid transparent;
    border-left: 3px solid transparent;
    transition: background-color 0.15s ease, border-color 0.15s ease;
}}

section[data-testid="stSidebar"] div[data-testid="stRadio"] label[data-baseweb="radio"] > div:first-child {{
    display: none !important;
}}

section[data-testid="stSidebar"] div[data-testid="stRadio"] label[data-baseweb="radio"] p {{
    color: var(--text-secondary) !important;
    font-size: 14px !important;
    font-weight: 500 !important;
    margin: 0 !important;
}}

section[data-testid="stSidebar"] div[data-testid="stRadio"] label[data-baseweb="radio"]:hover {{
    background-color: var(--hover-overlay);
}}

section[data-testid="stSidebar"] div[data-testid="stRadio"] label[data-baseweb="radio"]:hover p {{
    color: var(--text-primary) !important;
}}

section[data-testid="stSidebar"] div[data-testid="stRadio"] label[data-baseweb="radio"]:has(input:checked) {{
    background-color: var(--teal-soft);
    border-color: var(--teal-border);
    border-left: 3px solid var(--teal-main);
}}

section[data-testid="stSidebar"] div[data-testid="stRadio"] label[data-baseweb="radio"]:has(input:checked) p {{
    color: var(--teal-text) !important;
    font-weight: 600 !important;
}}

.sb-theme-label {{
    color: var(--text-muted);
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 0.09em;
    text-transform: uppercase;
    margin: 22px 0 8px 4px;
}}

/* Global Widget Labels */
div[data-testid="stWidgetLabel"] p,
section[data-testid="stSidebar"] label,
div[data-testid="stForm"] label {{
    color: var(--text-primary) !important;
    font-size: 13px !important;
    font-weight: 500 !important;
}}

/* ===================================================
   ALL SELECT BOXES — TRANSPARENT IN EVERY THEME/PAGE
   =================================================== */
div[data-baseweb="select"] > div {{
    background-color: transparent !important;
    border: 1px solid var(--border-input) !important;
    border-radius: 10px !important;
    min-height: 44px !important;
    box-shadow: none !important;
    transition: border-color 0.15s ease, box-shadow 0.15s ease;
}}

div[data-baseweb="select"] > div:hover {{
    border-color: var(--border-hover) !important;
}}

div[data-baseweb="select"] > div:focus-within {{
    border-color: var(--teal-main) !important;
    box-shadow: 0 0 0 2px var(--teal-soft) !important;
}}

div[data-baseweb="select"] > div > div,
div[data-baseweb="select"] input {{
    background-color: transparent !important;
    color: var(--text-primary) !important;
}}

div[data-baseweb="select"] div,
div[data-baseweb="select"] span {{
    color: var(--text-primary) !important;
}}

div[data-baseweb="select"] input::placeholder {{
    color: var(--text-placeholder) !important;
    opacity: 1 !important;
}}

div[data-baseweb="select"] svg {{
    color: var(--text-secondary) !important;
    fill: var(--text-secondary) !important;
}}

/* Dropdown Popover Menus */
div[data-baseweb="popover"] > div,
div[data-baseweb="popover"] ul[role="listbox"] {{
    background-color: var(--bg-popover) !important;
    border: 1px solid var(--border-input) !important;
    border-radius: 10px !important;
    box-shadow: var(--card-shadow) !important;
}}

div[data-baseweb="popover"] li[role="option"] {{
    color: var(--text-primary) !important;
    background-color: transparent !important;
    font-size: 13.5px !important;
    padding: 9px 12px !important;
}}

div[data-baseweb="popover"] li[role="option"]:hover,
div[data-baseweb="popover"] li[aria-selected="true"] {{
    background-color: var(--option-hover) !important;
    color: var(--teal-text) !important;
}}

/* Number Inputs & Other Controls */
div[data-baseweb="input"] > div {{
    background-color: transparent !important;
    border: 1px solid var(--border-input) !important;
    border-radius: 10px !important;
    min-height: 44px !important;
    color: var(--text-primary) !important;
    transition: border-color 0.15s ease, box-shadow 0.15s ease;
}}

div[data-baseweb="input"] > div:hover {{
    border-color: var(--border-hover) !important;
}}

div[data-baseweb="input"] > div:focus-within {{
    border-color: var(--teal-main) !important;
    box-shadow: 0 0 0 2px var(--teal-soft) !important;
}}

div[data-baseweb="input"] input {{
    background-color: transparent !important;
    color: var(--text-primary) !important;
}}

button[data-testid="stNumberInputStepDown"],
button[data-testid="stNumberInputStepUp"] {{
    background-color: var(--stepper-bg) !important;
    border-color: var(--border-input) !important;
    color: var(--text-primary) !important;
}}

button[data-testid="stNumberInputStepDown"]:hover,
button[data-testid="stNumberInputStepUp"]:hover {{
    background-color: var(--stepper-hover) !important;
    color: var(--teal-text) !important;
}}

/* Main Top Brand Header */
.top-header {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding-bottom: 16px;
    margin-bottom: 24px;
    border-bottom: 1px solid var(--border-subtle);
    flex-wrap: wrap;
    gap: 12px;
}}

.top-header-left {{
    display: flex;
    align-items: center;
    gap: 12px;
}}

.top-header-title {{
    color: var(--text-heading);
    font-size: 19px;
    font-weight: 800;
    letter-spacing: 0.04em;
    line-height: 1;
}}

.top-header-tag {{
    color: var(--teal-text);
    background: var(--teal-soft);
    border: 1px solid var(--teal-border);
    border-radius: 999px;
    padding: 5px 12px;
    font-size: 11.5px;
    font-weight: 600;
    letter-spacing: 0.02em;
}}

/* Headings */
.page-heading {{
    color: var(--text-heading);
    font-size: 30px;
    font-weight: 800;
    letter-spacing: -0.025em;
    margin: 0 0 8px 0;
    line-height: 1.2;
}}

.page-subheading {{
    color: var(--text-secondary);
    font-size: 14.8px;
    margin: 0 0 22px 0;
    line-height: 1.55;
}}

/* Cards & Panels */
.panel-card {{
    background-color: var(--bg-panel);
    border: 1px solid var(--border-subtle);
    border-radius: 16px;
    padding: 24px 26px;
    margin-bottom: 18px;
    box-shadow: var(--card-shadow);
    transition: border-color 0.15s ease;
}}

.panel-card:hover {{
    border-color: var(--border-hover);
}}

.panel-eyebrow {{
    color: var(--text-muted);
    font-size: 11.5px;
    font-weight: 700;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    margin-bottom: 10px;
}}

.panel-title {{
    color: var(--text-heading);
    font-size: 18px;
    font-weight: 700;
    margin: 0;
    line-height: 1.3;
}}

.panel-body {{
    color: var(--text-secondary);
    font-size: 14.2px;
    line-height: 1.65;
    margin-top: 8px;
}}

.prob-hero {{
    font-size: 42px;
    font-weight: 800;
    letter-spacing: -0.02em;
    line-height: 1.1;
    margin-top: 4px;
}}

.prob-churn {{
    color: var(--coral-text);
}}

.prob-stay {{
    color: var(--teal-text);
}}

.empty-dash {{
    font-size: 30px;
    font-weight: 700;
    color: var(--text-muted);
    line-height: 1;
}}

.status-pill {{
    display: inline-flex;
    align-items: center;
    gap: 6px;
    padding: 5px 12px;
    border-radius: 999px;
    font-size: 11.5px;
    font-weight: 700;
    letter-spacing: 0.05em;
    text-transform: uppercase;
}}

.pill-churn {{
    background-color: var(--coral-soft);
    border: 1px solid var(--coral-border);
    color: var(--coral-text);
}}

.pill-stay {{
    background-color: var(--teal-soft);
    border: 1px solid var(--teal-border);
    color: var(--teal-text);
}}

.result-card-churn {{
    border-left: 4px solid var(--coral-text);
}}

.result-card-stay {{
    border-left: 4px solid var(--teal-main);
}}

.result-headline {{
    font-size: 21px;
    font-weight: 750;
    line-height: 1.35;
    margin: 10px 0 4px 0;
}}

.result-grid {{
    display: grid;
    grid-template-columns: 1.45fr 1fr;
    gap: 20px;
    align-items: center;
}}

.bar-track {{
    width: 100%;
    height: 10px;
    border-radius: 999px;
    background-color: var(--track-bg);
    overflow: hidden;
    margin-top: 12px;
}}

.bar-fill-teal {{
    height: 100%;
    border-radius: 999px;
    background: linear-gradient(90deg, #0D9488 0%, #2DD4BF 100%);
}}

.bar-fill-coral {{
    height: 100%;
    border-radius: 999px;
    background: linear-gradient(90deg, #E11D48 0%, #FB7185 100%);
}}

.warn-banner {{
    background-color: var(--warn-bg);
    border: 1px solid var(--warn-border);
    color: var(--warn-text);
    border-radius: 12px;
    padding: 13px 16px;
    font-size: 13.5px;
    font-weight: 500;
    margin-top: 14px;
    line-height: 1.5;
}}

/* Streamlit Bordered Containers -> Form Cards */
div[data-testid="stVerticalBlockBorderWrapper"] {{
    background-color: var(--bg-panel);
    border: 1px solid var(--border-subtle);
    border-radius: 16px;
    padding: 20px 22px 16px 22px;
    box-shadow: var(--card-shadow);
    transition: border-color 0.15s ease;
}}

div[data-testid="stVerticalBlockBorderWrapper"]:hover {{
    border-color: var(--border-hover);
}}

div[data-testid="stForm"] {{
    background: transparent !important;
    border: none !important;
    padding: 0 !important;
}}

.section-header-row {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding-bottom: 12px;
    margin-bottom: 16px;
    border-bottom: 1px solid var(--border-subtle);
    flex-wrap: wrap;
    gap: 8px;
}}

.section-heading {{
    color: var(--text-heading);
    font-size: 16.5px;
    font-weight: 700;
    letter-spacing: -0.01em;
    margin: 0;
}}

.section-description {{
    color: var(--text-secondary);
    font-size: 13px;
    margin-top: 3px;
}}

.section-pill {{
    color: var(--teal-text);
    background: var(--teal-soft);
    border: 1px solid var(--teal-border);
    font-size: 11px;
    font-weight: 600;
    padding: 4px 10px;
    border-radius: 999px;
    white-space: nowrap;
}}

/* Primary Buttons */
div.stButton > button,
div[data-testid="stFormSubmitButton"] > button {{
    background: linear-gradient(135deg, #14B8A6 0%, #0D9488 100%) !important;
    color: var(--btn-text) !important;
    border: 1px solid rgba(45, 212, 191, 0.35) !important;
    border-radius: 11px !important;
    min-height: 48px !important;
    font-size: 14.5px !important;
    font-weight: 700 !important;
    letter-spacing: 0.01em !important;
    box-shadow: var(--btn-shadow) !important;
    transition: transform 0.15s ease, filter 0.15s ease !important;
}}

div.stButton > button:hover,
div[data-testid="stFormSubmitButton"] > button:hover {{
    filter: brightness(1.06);
    transform: translateY(-1px);
}}

/* Summary Grid inside Result */
.summary-grid {{
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    gap: 12px;
    margin-top: 14px;
}}

.summary-tile {{
    background-color: var(--bg-panel-soft);
    border: 1px solid var(--border-subtle);
    border-radius: 11px;
    padding: 13px 15px;
}}

.summary-label {{
    color: var(--text-muted);
    font-size: 11px;
    font-weight: 600;
    letter-spacing: 0.06em;
    text-transform: uppercase;
}}

.summary-value {{
    color: var(--text-heading);
    font-size: 15px;
    font-weight: 700;
    margin-top: 5px;
}}

/* Streamlit Divider */
hr {{
    border-color: var(--border-subtle) !important;
}}

/* Minimal Footer */
.footer {{
    text-align: center;
    color: var(--text-muted);
    font-size: 12.5px;
    padding-top: 24px;
    padding-bottom: 8px;
    margin-top: 28px;
    border-top: 1px solid var(--border-subtle);
}}

@media (max-width: 900px) {{
    .result-grid {{
        grid-template-columns: 1fr;
    }}
    .summary-grid {{
        grid-template-columns: repeat(2, minmax(0, 1fr));
    }}
    .page-heading {{
        font-size: 25px;
    }}
    .prob-hero {{
        font-size: 36px;
    }}
}}

@media (max-width: 560px) {{
    .summary-grid {{
        grid-template-columns: 1fr;
    }}
}}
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
# SHARED BRAND ICON SVG
# =====================================================

BRAND_ICON_SVG = (
    '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" '
    'stroke="#FFFFFF" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">'
    '<path d="M3 17l5-5 4 4 9-9"></path>'
    '<path d="M16 7h5v5"></path>'
    "</svg>"
)

# =====================================================
# NAVIGATION SIDEBAR
# =====================================================

NAV_LABELS = {
    "Overview": "⌂  Overview",
    "Predict": "◈  Predict",
    "About": "ⓘ  About",
}

with st.sidebar:
    st.markdown(
        f'<div class="brand-bar">'
        f'<div class="brand-icon">{BRAND_ICON_SVG}</div>'
        f'<div class="brand-wordmark">ChurnIQ</div>'
        f'</div>',
        unsafe_allow_html=True,
    )

    selected_page = st.radio(
        "MENU",
        ["Overview", "Predict", "About"],
        format_func=lambda page: NAV_LABELS[page],
        key="nav_page",
        label_visibility="collapsed",
    )

    st.markdown('<div class="sb-theme-label">Appearance</div>', unsafe_allow_html=True)
    st.selectbox(
        "Appearance",
        ["Dark Mode", "Light Mode", "System Default"],
        index=None,
        placeholder="Select theme...",
        key="theme_mode",
        label_visibility="collapsed",
    )

# =====================================================
# APPLICATION HEADER
# =====================================================

st.markdown(
    f'<div class="top-header">'
    f'<div class="top-header-left">'
    f'<div class="brand-icon">{BRAND_ICON_SVG}</div>'
    f'<div class="top-header-title">ChurnIQ</div>'
    f'</div>'
    f'<div class="top-header-tag">Customer Churn Prediction</div>'
    f'</div>',
    unsafe_allow_html=True,
)

# =====================================================
# PAGE 1: OVERVIEW
# =====================================================

if selected_page == "Overview":

    st.markdown(
        '<div class="page-heading">Welcome to ChurnIQ</div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        '<div class="page-subheading">'
        'Gain clear customer retention insights. Enter customer details on the Predict page to see whether a customer is likely to stay or leave.'
        '</div>',
        unsafe_allow_html=True,
    )

    last_result = st.session_state["last_result"]

    if last_result is not None:
        is_churn = last_result["prediction"] == "Yes"
        card_cls = "result-card-churn" if is_churn else "result-card-stay"
        pill_cls = "pill-churn" if is_churn else "pill-stay"
        pill_text = "⚠️ Likely to Churn" if is_churn else "✅ Likely to Stay"
        headline_text = (
            "This customer is likely to churn."
            if is_churn
            else "This customer is likely to stay."
        )
        headline_color = "var(--coral-text)" if is_churn else "var(--teal-text)"

        if last_result["probability_percentage"] is not None:
            prob_display = f'{last_result["probability_percentage"]:.2f}%'
            prob_cls = "prob-churn" if is_churn else "prob-stay"
            bar_cls = "bar-fill-coral" if is_churn else "bar-fill-teal"
            width = max(0.0, min(100.0, float(last_result["probability_percentage"])))
            right_html = (
                f'<div>'
                f'<div class="panel-eyebrow">Churn Probability</div>'
                f'<div class="prob-hero {prob_cls}">{prob_display}</div>'
                f'<div class="bar-track"><div class="{bar_cls}" style="width:{width:.1f}%;"></div></div>'
                f'</div>'
            )
        else:
            right_html = ""

        st.markdown(
            f'<div class="panel-card {card_cls}">'
            f'<div class="result-grid">'
            f'<div>'
            f'<div class="panel-eyebrow">Latest Prediction</div>'
            f'<span class="status-pill {pill_cls}">{pill_text}</span>'
            f'<div class="result-headline" style="color:{headline_color};">{headline_text}</div>'
            f'</div>'
            f'{right_html}'
            f'</div>'
            f'</div>',
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            '<div class="panel-card">'
            '<div class="panel-eyebrow">Latest Prediction</div>'
            '<div class="empty-dash">&mdash;</div>'
            '<div class="panel-body">'
            'No prediction has been run yet. Open the Predict page to submit customer details and view the latest result here.'
            '</div>'
            '</div>',
            unsafe_allow_html=True,
        )

    def _go_to_predict():
        st.session_state["nav_page"] = "Predict"

    col_cta, _ = st.columns([1, 2.2])
    with col_cta:
        st.button(
            "Go to Predict →",
            use_container_width=True,
            on_click=_go_to_predict,
        )

# =====================================================
# PAGE 2: PREDICT (ORIGINAL 19 INPUTS & LOGIC PRESERVED)
# =====================================================

elif selected_page == "Predict":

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

    with st.form("customer_form"):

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
                )

                senior_citizen = st.selectbox(
                    "Senior Citizen",
                    [0, 1],
                    format_func=lambda x: "Yes" if x == 1 else "No",
                    index=None,
                    placeholder="Select status",
                )

                partner = st.selectbox(
                    "Partner",
                    ["Yes", "No"],
                    index=None,
                    placeholder="Select option",
                )

            with col2:
                dependents = st.selectbox(
                    "Dependents",
                    ["Yes", "No"],
                    index=None,
                    placeholder="Select option",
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
                    index=None,
                    placeholder="Select option",
                )

            with col3:
                multiple_lines = st.selectbox(
                    "Multiple Lines",
                    ["No", "Yes", "No phone service"],
                    index=None,
                    placeholder="Select line option",
                )

                internet_service = st.selectbox(
                    "Internet Service",
                    ["DSL", "Fiber optic", "No"],
                    index=None,
                    placeholder="Select internet type",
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
                )

                online_backup = st.selectbox(
                    "Online Backup",
                    service_options,
                    index=None,
                    placeholder="Select service status",
                )

            with col2:
                device_protection = st.selectbox(
                    "Device Protection",
                    service_options,
                    index=None,
                    placeholder="Select service status",
                )

                tech_support = st.selectbox(
                    "Tech Support",
                    service_options,
                    index=None,
                    placeholder="Select service status",
                )

            with col3:
                streaming_tv = st.selectbox(
                    "Streaming TV",
                    service_options,
                    index=None,
                    placeholder="Select service status",
                )

                streaming_movies = st.selectbox(
                    "Streaming Movies",
                    service_options,
                    index=None,
                    placeholder="Select service status",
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
                )

                paperless_billing = st.selectbox(
                    "Paperless Billing",
                    ["Yes", "No"],
                    index=None,
                    placeholder="Select billing option",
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

                st.session_state["last_result"] = {
                    "prediction": prediction,
                    "churn_probability": float(churn_probability),
                    "probability_percentage": float(probability_percentage),
                }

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
                headline_color = "var(--coral-text)" if is_churn else "var(--teal-text)"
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

                st.session_state["last_result"] = {
                    "prediction": prediction,
                    "churn_probability": None,
                    "probability_percentage": None,
                }

                is_churn = prediction == "Yes"
                card_cls = "result-card-churn" if is_churn else "result-card-stay"
                pill_cls = "pill-churn" if is_churn else "pill-stay"
                pill_text = "Churn Risk" if is_churn else "Likely to Stay"
                headline_text = (
                    "⚠️ This customer is likely to churn."
                    if is_churn
                    else "✅ This customer is likely to stay."
                )
                headline_color = "var(--coral-text)" if is_churn else "var(--teal-text)"

                st.markdown(
                    f'<div class="panel-card {card_cls}">'
                    f'<div class="panel-eyebrow">Customer Status</div>'
                    f'<span class="status-pill {pill_cls}">{pill_text}</span>'
                    f'<div class="result-headline" style="color:{headline_color};">{headline_text}</div>'
                    f'</div>',
                    unsafe_allow_html=True,
                )

# =====================================================
# PAGE 3: ABOUT (MINIMAL, USER-FACING ONLY)
# =====================================================

elif selected_page == "About":

    st.markdown(
        '<div class="page-heading">About ChurnIQ</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        '<div class="panel-card">'
        '<div class="panel-eyebrow">Application</div>'
        '<div class="panel-title">ChurnIQ</div>'
        '<div class="panel-body">'
        'ChurnIQ helps you evaluate whether a customer is likely to stay or leave by turning everyday profile, service, and billing information into a clear, easy-to-read prediction.'
        '</div>'
        '</div>'
        '<div class="panel-card">'
        '<div class="panel-eyebrow">How to Use</div>'
        '<div class="panel-body" style="margin-top:0;">'
        'Open the Predict page from the sidebar, select an option for each field, adjust the billing amounts and tenure as needed, and click Predict Customer Churn. Your latest result will also appear on the Overview page.'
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
