import streamlit as st
import pandas as pd
import joblib

# =====================================================
# PAGE CONFIGURATIONimport streamlit as st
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
# THEME PALETTES (DARK / SYSTEM DEFAULT & LIGHT)
# =====================================================

DARK_THEME = {
    "color_scheme": "dark",
    "bg_canvas": "#0B0F14",
    "glow_1": "rgba(20, 184, 166, 0.09)",
    "glow_2": "rgba(13, 148, 136, 0.06)",
    "bg_sidebar": "#0E131A",
    "bg_card": "#141A23",
    "bg_input": "#0F141C",
    "bg_input_hover": "#121822",
    "bg_step_btn": "#161D28",
    "bg_step_btn_hover": "#1F2A38",
    "bg_popover": "#161D27",
    "bg_popover_hover": "#202B3A",
    "border_subtle": "#232D3B",
    "border_strong": "#324054",
    "border_hover": "#4A5D78",
    "divider": "#1F2937",
    "text_primary": "#F8FAFC",
    "text_secondary": "#CBD5E1",
    "text_muted": "#8B9BB0",
    "label_subtle": "#64748B",
    "title_color": "#FFFFFF",
    "title_shadow": "0 2px 20px rgba(20, 184, 166, 0.16)",
    "hero_grad_start": "rgba(20, 184, 166, 0.10)",
    "hero_shadow": "0 14px 36px rgba(0, 0, 0, 0.35)",
    "card_shadow": "0 10px 28px rgba(0, 0, 0, 0.28)",
    "popover_shadow": "0 18px 40px rgba(0, 0, 0, 0.60)",
    "teal": "#14B8A6",
    "teal_bright": "#2DD4BF",
    "teal_soft": "rgba(20, 184, 166, 0.14)",
    "teal_border": "rgba(45, 212, 191, 0.32)",
    "teal_focus_ring": "rgba(20, 184, 166, 0.22)",
    "teal_glow": "rgba(45, 212, 191, 0.45)",
    "btn_grad": "linear-gradient(135deg, #0D9488 0%, #0F766E 100%)",
    "btn_grad_hover": "linear-gradient(135deg, #14B8A6 0%, #0D9488 100%)",
    "btn_shadow": "0 10px 24px rgba(13, 148, 136, 0.28)",
    "btn_shadow_hover": "0 14px 28px rgba(20, 184, 166, 0.35)",
    "scrollbar_track": "#0B0F14",
    "scrollbar_thumb": "#273242",
    "scrollbar_thumb_hover": "#38475C",
    "progress_track": "#1F2937",
    "idle_ring": "#263242",
    "idle_num": "#64748B",
    "risk_fg": "#FCA5A5",
    "risk_accent": "#EF4444",
    "risk_bg": "rgba(239, 68, 68, 0.12)",
    "risk_track": "rgba(239, 68, 68, 0.18)",
    "risk_border": "rgba(248, 113, 113, 0.36)",
    "safe_fg": "#6EE7B7",
    "safe_accent": "#10B981",
    "safe_bg": "rgba(16, 185, 129, 0.12)",
    "safe_track": "rgba(16, 185, 129, 0.18)",
    "safe_border": "rgba(52, 211, 153, 0.36)",
    "selected_option_bg": "rgba(20, 184, 166, 0.18)",
}

LIGHT_THEME = {
    "color_scheme": "light",
    "bg_canvas": "#F4F6F9",
    "glow_1": "rgba(20, 184, 166, 0.07)",
    "glow_2": "rgba(13, 148, 136, 0.04)",
    "bg_sidebar": "#EDF1F5",
    "bg_card": "#FFFFFF",
    "bg_input": "#F8FAFC",
    "bg_input_hover": "#FFFFFF",
    "bg_step_btn": "#F1F5F9",
    "bg_step_btn_hover": "#E2E8F0",
    "bg_popover": "#FFFFFF",
    "bg_popover_hover": "#F1F5F9",
    "border_subtle": "#E2E8F0",
    "border_strong": "#CBD5E1",
    "border_hover": "#94A3B8",
    "divider": "#E2E8F0",
    "text_primary": "#0F172A",
    "text_secondary": "#334155",
    "text_muted": "#64748B",
    "label_subtle": "#64748B",
    "title_color": "#0F172A",
    "title_shadow": "none",
    "hero_grad_start": "rgba(20, 184, 166, 0.08)",
    "hero_shadow": "0 8px 26px rgba(15, 23, 42, 0.06)",
    "card_shadow": "0 4px 16px rgba(15, 23, 42, 0.05)",
    "popover_shadow": "0 14px 32px rgba(15, 23, 42, 0.12)",
    "teal": "#0D9488",
    "teal_bright": "#0F766E",
    "teal_soft": "rgba(13, 148, 136, 0.10)",
    "teal_border": "rgba(13, 148, 136, 0.28)",
    "teal_focus_ring": "rgba(13, 148, 136, 0.18)",
    "teal_glow": "rgba(13, 148, 136, 0.28)",
    "btn_grad": "linear-gradient(135deg, #0D9488 0%, #0F766E 100%)",
    "btn_grad_hover": "linear-gradient(135deg, #0F766E 0%, #115E59 100%)",
    "btn_shadow": "0 8px 20px rgba(13, 148, 136, 0.22)",
    "btn_shadow_hover": "0 12px 24px rgba(13, 148, 136, 0.30)",
    "scrollbar_track": "#EDF1F5",
    "scrollbar_thumb": "#CBD5E1",
    "scrollbar_thumb_hover": "#94A3B8",
    "progress_track": "#E2E8F0",
    "idle_ring": "#CBD5E1",
    "idle_num": "#94A3B8",
    "risk_fg": "#B91C1C",
    "risk_accent": "#DC2626",
    "risk_bg": "#FEF2F2",
    "risk_track": "#FEE2E2",
    "risk_border": "#FECACA",
    "safe_fg": "#047857",
    "safe_accent": "#059669",
    "safe_bg": "#ECFDF5",
    "safe_track": "#D1FAE5",
    "safe_border": "#A7F3D0",
    "selected_option_bg": "rgba(13, 148, 136, 0.12)",
}

# Read active theme before injecting styles (System Default follows Dark Mode)
THEME_OPTIONS = ["Light Mode", "Dark Mode", "System Default"]

if "theme_mode" not in st.session_state:
    try:
        saved_theme = st.query_params.get("theme")
    except Exception:
        saved_theme = None
    st.session_state["theme_mode"] = (
        saved_theme if saved_theme in THEME_OPTIONS else "System Default"
    )

theme_mode = st.session_state["theme_mode"]

# Keep the selected theme in the URL so it survives a browser refresh
try:
    if st.query_params.get("theme") != theme_mode:
        st.query_params["theme"] = theme_mode
except Exception:
    pass

# System Default intentionally renders exactly like Dark Mode
is_dark = theme_mode in ("Dark Mode", "System Default")
t = DARK_THEME if is_dark else LIGHT_THEME

# =====================================================
# CUSTOM DYNAMIC THEME CSS
# =====================================================

st.markdown(
    f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@500;600;700&display=swap');

:root {{
    color-scheme: {t["color_scheme"]};
    --bg-canvas: {t["bg_canvas"]};
    --bg-sidebar: {t["bg_sidebar"]};
    --bg-card: {t["bg_card"]};
    --bg-input: {t["bg_input"]};
    --bg-input-hover: {t["bg_input_hover"]};
    --bg-step-btn: {t["bg_step_btn"]};
    --bg-step-btn-hover: {t["bg_step_btn_hover"]};
    --bg-popover: {t["bg_popover"]};
    --bg-popover-hover: {t["bg_popover_hover"]};
    --border-subtle: {t["border_subtle"]};
    --border-strong: {t["border_strong"]};
    --border-hover: {t["border_hover"]};
    --divider: {t["divider"]};
    --text-primary: {t["text_primary"]};
    --text-secondary: {t["text_secondary"]};
    --text-muted: {t["text_muted"]};
    --label-subtle: {t["label_subtle"]};
    --teal: {t["teal"]};
    --teal-bright: {t["teal_bright"]};
    --teal-soft: {t["teal_soft"]};
    --teal-border: {t["teal_border"]};
    --teal-focus-ring: {t["teal_focus_ring"]};
    --teal-glow: {t["teal_glow"]};
    --risk-fg: {t["risk_fg"]};
    --risk-accent: {t["risk_accent"]};
    --risk-bg: {t["risk_bg"]};
    --risk-border: {t["risk_border"]};
    --safe-fg: {t["safe_fg"]};
    --safe-accent: {t["safe_accent"]};
    --safe-bg: {t["safe_bg"]};
    --safe-border: {t["safe_border"]};
}}

/* ---------- GLOBAL CANVAS ---------- */
html, body, [class*="css"], .stApp {{
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif !important;
    color-scheme: {t["color_scheme"]} !important;
}}

html, body, .stApp,
[data-testid="stAppViewContainer"],
[data-testid="stAppViewContainer"] > .main,
[data-testid="stMain"],
[data-testid="stMainBlockContainer"] {{
    background-color: var(--bg-canvas) !important;
    color: var(--text-primary) !important;
}}

.stApp {{
    background:
        radial-gradient(circle at 12% 0%, {t["glow_1"]}, transparent 36%),
        radial-gradient(circle at 88% 4%, {t["glow_2"]}, transparent 32%),
        var(--bg-canvas) !important;
}}

.block-container {{
    max-width: 1480px;
    padding-top: 1.5rem;
    padding-bottom: 2.5rem;
    padding-left: 2rem;
    padding-right: 2rem;
}}

/* Top header toolbar & sidebar toggle */
header[data-testid="stHeader"] {{
    background-color: transparent !important;
}}

header[data-testid="stHeader"] button,
[data-testid="collapsedControl"],
[data-testid="collapsedControl"] button,
[data-testid="stSidebarCollapseButton"] button {{
    color: var(--text-secondary) !important;
    background-color: transparent !important;
}}

[data-testid="stToolbar"] {{
    color: var(--text-muted) !important;
}}

/* Scrollbars */
::-webkit-scrollbar {{
    width: 8px;
    height: 8px;
}}

::-webkit-scrollbar-track {{
    background: {t["scrollbar_track"]};
}}

::-webkit-scrollbar-thumb {{
    background: {t["scrollbar_thumb"]};
    border-radius: 999px;
}}

::-webkit-scrollbar-thumb:hover {{
    background: {t["scrollbar_thumb_hover"]};
}}

/* ---------- SIDEBAR ---------- */
section[data-testid="stSidebar"],
section[data-testid="stSidebar"] > div,
[data-testid="stSidebarContent"] {{
    background-color: var(--bg-sidebar) !important;
    color: var(--text-secondary) !important;
}}

section[data-testid="stSidebar"] {{
    border-right: 1px solid var(--border-subtle) !important;
}}

section[data-testid="stSidebar"] > div {{
    padding-top: 1.5rem;
    padding-left: 1.15rem;
    padding-right: 1.15rem;
}}

section[data-testid="stSidebar"] .stMarkdown p,
section[data-testid="stSidebar"] .stMarkdown div,
section[data-testid="stSidebar"] label {{
    color: var(--text-secondary);
}}

.sb-brand {{
    display: flex;
    align-items: center;
    gap: 12px;
    padding-bottom: 1.25rem;
    margin-bottom: 1.15rem;
    border-bottom: 1px solid var(--border-subtle);
}}

.sb-logo {{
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
}}

.sb-title {{
    font-size: 18px;
    font-weight: 800;
    color: var(--text-primary) !important;
    letter-spacing: -0.02em;
    line-height: 1.15;
}}

.sb-subtitle {{
    font-size: 11px;
    color: var(--teal-bright) !important;
    font-weight: 600;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    margin-top: 2px;
}}

.sb-label {{
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    color: var(--label-subtle) !important;
    margin: 1.15rem 0 0.5rem 0;
}}

.sb-card {{
    background: var(--bg-card);
    border: 1px solid var(--border-subtle);
    border-radius: 12px;
    padding: 13px 14px;
    margin-bottom: 10px;
    box-shadow: {t["card_shadow"]};
}}

.sb-status-row {{
    display: flex;
    align-items: center;
    gap: 9px;
    font-size: 12.5px;
    font-weight: 600;
    color: var(--text-primary) !important;
}}

.sb-dot {{
    width: 8px;
    height: 8px;
    border-radius: 999px;
    background: var(--teal);
    box-shadow: 0 0 0 4px var(--teal-soft);
    flex-shrink: 0;
}}

.sb-muted {{
    font-size: 12px;
    color: var(--text-muted) !important;
    margin-top: 6px;
    line-height: 1.5;
}}

.sb-step {{
    display: flex;
    align-items: flex-start;
    gap: 10px;
    padding: 9px 0;
    border-bottom: 1px solid var(--divider);
}}

.sb-step:last-child {{
    border-bottom: none;
    padding-bottom: 0;
}}

.sb-step-num {{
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
}}

.sb-step-title {{
    font-size: 12.5px;
    font-weight: 600;
    color: var(--text-primary) !important;
    line-height: 1.25;
}}

.sb-step-meta {{
    font-size: 11px;
    color: var(--text-muted) !important;
    margin-top: 2px;
}}

/* ---------- HERO HEADER ---------- */
.hero-shell {{
    background:
        linear-gradient(135deg, {t["hero_grad_start"]} 0%, transparent 44%),
        var(--bg-card);
    border: 1px solid var(--border-subtle);
    border-left: 4px solid var(--teal);
    border-radius: 18px;
    padding: 28px 32px;
    margin-bottom: 24px;
    box-shadow: {t["hero_shadow"]};
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 24px;
    flex-wrap: wrap;
}}

.hero-title-group {{
    display: flex;
    flex-direction: column;
    align-items: flex-start;
}}

.hero-title {{
    color: {t["title_color"]} !important;
    font-size: 36px !important;
    font-weight: 800 !important;
    letter-spacing: -0.035em !important;
    line-height: 1.12 !important;
    margin: 0 !important;
    padding: 0 !important;
    text-shadow: {t["title_shadow"]};
}}

.hero-accent-line {{
    width: 68px;
    height: 3.5px;
    border-radius: 999px;
    background: linear-gradient(90deg, #2DD4BF 0%, #0D9488 100%);
    margin-top: 12px;
    margin-bottom: 12px;
    box-shadow: 0 0 14px var(--teal-glow);
}}

.hero-subtitle {{
    color: var(--text-secondary);
    font-size: 14.5px;
    font-weight: 400;
    line-height: 1.5;
    max-width: 620px;
}}

.hero-stats {{
    display: flex;
    gap: 10px;
    flex-wrap: wrap;
}}

.hero-stat-pill {{
    background: var(--bg-input);
    border: 1px solid var(--border-subtle);
    border-radius: 12px;
    padding: 11px 16px;
    min-width: 116px;
}}

.hero-stat-label {{
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 0.09em;
    text-transform: uppercase;
    color: var(--label-subtle);
}}

.hero-stat-value {{
    font-family: 'JetBrains Mono', monospace;
    font-size: 15px;
    font-weight: 700;
    color: var(--teal-bright);
    margin-top: 3px;
}}

/* ---------- FORM WRAPPER & CARDS ---------- */
div[data-testid="stForm"] {{
    border: none !important;
    padding: 0 !important;
    background: transparent !important;
}}

div[data-testid="stVerticalBlockBorderWrapper"] {{
    background-color: var(--bg-card) !important;
    border: 1px solid var(--border-subtle) !important;
    border-radius: 16px !important;
    padding: 20px 22px !important;
    box-shadow: {t["card_shadow"]} !important;
}}

.workspace-bar {{
    display: flex;
    align-items: baseline;
    justify-content: space-between;
    margin-bottom: 12px;
    padding-bottom: 4px;
}}

.workspace-title {{
    color: var(--text-primary);
    font-size: 16.5px;
    font-weight: 700;
    letter-spacing: -0.02em;
}}

.workspace-sub {{
    color: var(--text-muted);
    font-size: 12.5px;
    font-weight: 500;
}}

.card-header {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding-bottom: 13px;
    margin-bottom: 15px;
    border-bottom: 1px solid var(--divider);
}}

.card-header-left {{
    display: flex;
    align-items: center;
    gap: 11px;
}}

.step-badge {{
    font-family: 'JetBrains Mono', monospace;
    font-size: 11px;
    font-weight: 700;
    color: var(--teal-bright);
    background: var(--teal-soft);
    border: 1px solid var(--teal-border);
    border-radius: 8px;
    padding: 4px 8px;
    flex-shrink: 0;
}}

.section-heading {{
    color: var(--text-primary);
    font-size: 15.5px;
    font-weight: 700;
    letter-spacing: -0.01em;
    line-height: 1.2;
}}

.section-description {{
    color: var(--text-muted);
    font-size: 12px;
    margin-top: 2px;
}}

.section-chip {{
    font-family: 'JetBrains Mono', monospace;
    font-size: 10.5px;
    font-weight: 600;
    color: var(--text-secondary);
    background: var(--bg-input);
    border: 1px solid var(--border-subtle);
    border-radius: 999px;
    padding: 3px 9px;
    white-space: nowrap;
}}

/* ---------- ALL INPUT CONTROLS ---------- */
div[data-testid="stWidgetLabel"],
div[data-testid="stWidgetLabel"] label,
div[data-testid="stWidgetLabel"] p {{
    color: var(--text-secondary) !important;
    font-size: 12.5px !important;
    font-weight: 600 !important;
    letter-spacing: 0.005em;
}}

div[data-baseweb="select"],
div[data-baseweb="select"] > div,
div[data-baseweb="input"],
div[data-baseweb="input"] > div,
div[data-baseweb="base-input"],
div[data-testid="stNumberInputContainer"] {{
    background-color: var(--bg-input) !important;
    border-color: var(--border-strong) !important;
    color: var(--text-primary) !important;
}}

div[data-baseweb="select"] > div,
div[data-baseweb="input"] > div,
div[data-testid="stNumberInputContainer"] {{
    border-width: 1px !important;
    border-style: solid !important;
    border-radius: 9px !important;
    transition: border-color 0.15s ease, box-shadow 0.15s ease, background-color 0.15s ease;
}}

div[data-baseweb="input"] input,
div[data-baseweb="base-input"] input,
div[data-baseweb="select"] input,
div[data-testid="stNumberInput"] input,
div[data-testid="stTextInput"] input {{
    background-color: transparent !important;
    color: var(--text-primary) !important;
    -webkit-text-fill-color: var(--text-primary) !important;
    caret-color: var(--teal-bright) !important;
    font-size: 13.5px !important;
    font-weight: 500 !important;
}}

div[data-baseweb="select"] span,
div[data-baseweb="select"] div[value] {{
    color: var(--text-primary) !important;
    font-size: 13.5px !important;
    font-weight: 500 !important;
}}

div[data-baseweb="select"] > div:hover,
div[data-baseweb="input"] > div:hover,
div[data-testid="stNumberInputContainer"]:hover {{
    border-color: var(--border-hover) !important;
    background-color: var(--bg-input-hover) !important;
}}

div[data-baseweb="select"] > div:focus-within,
div[data-baseweb="input"] > div:focus-within,
div[data-testid="stNumberInputContainer"]:focus-within {{
    border-color: var(--teal) !important;
    background-color: var(--bg-input-hover) !important;
    box-shadow: 0 0 0 3px var(--teal-focus-ring) !important;
}}

div[data-baseweb="select"] svg {{
    fill: var(--text-muted) !important;
    color: var(--text-muted) !important;
}}

/* Number input +/- buttons */
div[data-baseweb="input"] button,
div[data-testid="stNumberInput"] button,
button[data-testid="stNumberInputStepDown"],
button[data-testid="stNumberInputStepUp"] {{
    background-color: var(--bg-step-btn) !important;
    color: var(--text-secondary) !important;
    border-color: var(--border-subtle) !important;
}}

div[data-testid="stNumberInput"] button svg,
div[data-baseweb="input"] button svg {{
    fill: var(--text-secondary) !important;
    color: var(--text-secondary) !important;
}}

div[data-baseweb="input"] button:hover,
div[data-testid="stNumberInput"] button:hover,
button[data-testid="stNumberInputStepDown"]:hover,
button[data-testid="stNumberInputStepUp"]:hover {{
    background-color: var(--bg-step-btn-hover) !important;
    color: var(--teal-bright) !important;
}}

div[data-testid="stNumberInput"] button:hover svg,
div[data-baseweb="input"] button:hover svg {{
    fill: var(--teal-bright) !important;
    color: var(--teal-bright) !important;
}}

/* ---------- DROPDOWN POPOVERS & MENUS (PORTAL LEVEL) ---------- */
div[data-baseweb="popover"],
div[data-baseweb="popover"] > div,
div[data-baseweb="popover"] > div > div,
div[data-baseweb="menu"],
ul[role="listbox"],
ul[data-baseweb="menu"] {{
    background-color: var(--bg-popover) !important;
    color: var(--text-primary) !important;
    border-color: var(--border-strong) !important;
}}

div[data-baseweb="popover"] {{
    border-radius: 10px !important;
    box-shadow: {t["popover_shadow"]} !important;
}}

div[data-baseweb="popover"] li,
ul[role="listbox"] li,
li[role="option"],
li[data-baseweb="option"] {{
    background-color: var(--bg-popover) !important;
    color: var(--text-primary) !important;
    font-size: 13.5px !important;
}}

div[data-baseweb="popover"] li:hover,
ul[role="listbox"] li:hover,
li[role="option"]:hover,
li[data-baseweb="option"]:hover {{
    background-color: var(--bg-popover-hover) !important;
    color: var(--text-primary) !important;
}}

li[role="option"][aria-selected="true"],
li[data-baseweb="option"][aria-selected="true"] {{
    background-color: {t["selected_option_bg"]} !important;
    color: var(--teal-bright) !important;
    font-weight: 600 !important;
}}

/* ---------- PRIMARY ACTION BUTTON ---------- */
div.stButton > button,
div[data-testid="stFormSubmitButton"] > button {{
    background: {t["btn_grad"]} !important;
    color: #FFFFFF !important;
    border: 1px solid rgba(45, 212, 191, 0.35) !important;
    border-radius: 11px !important;
    min-height: 52px !important;
    font-size: 15px !important;
    font-weight: 700 !important;
    letter-spacing: -0.01em !important;
    box-shadow: {t["btn_shadow"]} !important;
    transition: transform 0.15s ease, box-shadow 0.15s ease, background 0.15s ease !important;
    margin-top: 6px;
}}

div.stButton > button p,
div[data-testid="stFormSubmitButton"] > button p {{
    color: #FFFFFF !important;
    font-weight: 700 !important;
}}

div.stButton > button:hover,
div[data-testid="stFormSubmitButton"] > button:hover {{
    background: {t["btn_grad_hover"]} !important;
    border-color: rgba(45, 212, 191, 0.55) !important;
    transform: translateY(-1px);
    box-shadow: {t["btn_shadow_hover"]} !important;
    color: #FFFFFF !important;
}}

div.stButton > button:active,
div[data-testid="stFormSubmitButton"] > button:active {{
    transform: translateY(0);
}}

/* ---------- RESULT PANEL ---------- */
.result-badge-risk {{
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
}}

.result-badge-safe {{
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
}}

.result-badge-idle {{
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
}}

.gauge-wrap {{
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    padding: 18px 8px 10px 8px;
}}

.result-label {{
    color: var(--text-muted);
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 0.08em;
    text-transform: uppercase;
}}

.result-value {{
    font-family: 'JetBrains Mono', monospace;
    color: var(--text-primary);
    font-size: 28px;
    font-weight: 700;
    letter-spacing: -0.02em;
    margin-top: 2px;
}}

.result-caption {{
    color: var(--text-secondary);
    font-size: 12.5px;
    line-height: 1.5;
    margin-top: 4px;
    text-align: center;
}}

.idle-title {{
    color: var(--text-primary);
    font-size: 17px;
    font-weight: 700;
    margin-top: 12px;
    text-align: center;
}}

.idle-text {{
    color: var(--text-muted);
    font-size: 13px;
    line-height: 1.55;
    text-align: center;
    max-width: 300px;
    margin: 6px auto 14px auto;
}}

.idle-text strong {{
    color: var(--text-primary);
}}

.snapshot-grid {{
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 9px;
    margin-top: 16px;
}}

.snapshot-item {{
    background: var(--bg-input);
    border: 1px solid var(--border-subtle);
    border-radius: 10px;
    padding: 9px 11px;
}}

.snapshot-k {{
    font-size: 10px;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: var(--label-subtle);
}}

.snapshot-v {{
    font-size: 13px;
    font-weight: 600;
    color: var(--text-primary);
    margin-top: 2px;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
}}

.check-list {{
    margin-top: 14px;
    border-top: 1px solid var(--divider);
    padding-top: 12px;
}}

.check-row {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 8px 0;
    font-size: 12.5px;
    color: var(--text-secondary);
    border-bottom: 1px dashed var(--border-subtle);
}}

.check-row:last-child {{
    border-bottom: none;
}}

.check-tag {{
    font-family: 'JetBrains Mono', monospace;
    font-size: 11px;
    font-weight: 600;
    color: var(--teal-bright);
    background: var(--teal-soft);
    border: 1px solid var(--teal-border);
    border-radius: 6px;
    padding: 2px 7px;
}}

/* Native alerts & progress bar */
div[data-testid="stAlert"] {{
    border-radius: 11px !important;
    margin-top: 10px !important;
    margin-bottom: 8px !important;
}}

div[data-testid="stAlert"] > div,
div[data-testid="stAlertContainer"] {{
    border-radius: 11px !important;
    padding: 12px 14px !important;
    font-weight: 600 !important;
    font-size: 13.5px !important;
}}

div[data-testid="stProgress"] {{
    margin-top: 8px !important;
}}

div[data-testid="stProgress"] > div > div,
div[data-testid="stProgress"] [role="progressbar"] {{
    background-color: {t["progress_track"]} !important;
    border-radius: 999px !important;
    height: 9px !important;
}}

div[data-testid="stProgress"] > div > div > div > div,
div[data-testid="stProgress"] [role="progressbar"] > div {{
    border-radius: 999px !important;
    background-color: var(--teal) !important;
}}

/* Horizontal dividers */
hr {{
    border-color: var(--border-subtle) !important;
}}

/* ---------- FOOTER ---------- */
.footer {{
    text-align: center;
    color: var(--text-muted);
    font-size: 12.5px;
    padding-top: 24px;
    padding-bottom: 6px;
    margin-top: 22px;
    border-top: 1px solid var(--border-subtle);
}}

.footer strong {{
    color: var(--teal-bright);
}}
</style>
""",
    unsafe_allow_html=True
)

# =====================================================
# DARK-MODE-ONLY SELECTBOX / DROPDOWN FIX
# =====================================================
# Injected ONLY when Dark Mode or System Default is active, so Light Mode CSS
# is never touched.
#
# Root cause of the remaining light elements:
#   Streamlit renders every selectbox menu in a BaseWeb portal that lives at
#   <body> level, OUTSIDE the widget and OUTSIDE .stApp:
#       div[data-baseweb="popover"]
#         └ div[data-baseweb="menu"] / (ul|div)[role="listbox"]
#              └ (li|div)[role="option"]  >  nested divs/spans
#   Every one of those layers (popover wrapper, inner positioner, menu,
#   virtualised list, row, row's inner text wrapper) has its own emotion
#   class with a light background, and the previous rules (a) only covered
#   some of those layers, (b) only matched `ul[data-testid=
#   "stSelectboxVirtualDropdown"]` although newer Streamlit builds render it
#   as a <div>, and (c) put `:has()` selectors inside comma-separated groups
#   – one unsupported selector invalidates the WHOLE rule in many browsers,
#   which silently dropped the focus/open styles.
#
# Strategy used below:
#   1. Zero-specificity `:where()` "catch-alls" paint EVERY descendant of the
#      select control and of the popover dark (so no nested layer can stay
#      light, whatever Streamlit renames it to).
#   2. Slightly more specific rules then restore the intended colours for the
#      control, options, hover, selected and focus states.
#   3. Forgiving `:is()` lists are used instead of long selector groups, and
#      the `:has()` rule stands alone.

if is_dark:
    st.markdown(
        """
<style>
/* =====================================================
   A. CLOSED SELECT CONTROL (main form, sidebar, everywhere)
   ===================================================== */

/* A1. Outer BaseWeb wrapper: never paint it */
html body div[data-baseweb="select"] {
    background-color: transparent !important;
    background: transparent !important;
    color-scheme: dark !important;
}

/* A2. Catch-all: every nested element inside the control is transparent
       with light text (specificity kept low on purpose via :where) */
html body div[data-baseweb="select"] :where(div, span, p, input) {
    background-color: transparent !important;
    background: transparent !important;
    color: #F8FAFC !important;
    -webkit-text-fill-color: #F8FAFC !important;
}

/* A3. The actual visible control box */
html body div[data-baseweb="select"] > div {
    background-color: #0F141C !important;
    background: #0F141C !important;
    color: #F8FAFC !important;
    border: 1px solid #324054 !important;
    border-color: #324054 !important;
    border-radius: 9px !important;
    box-shadow: none !important;
}

/* A4. Placeholder text */
html body div[data-baseweb="select"] input::placeholder {
    color: #8B9BB0 !important;
    -webkit-text-fill-color: #8B9BB0 !important;
    opacity: 1 !important;
}

/* A5. Chevron / clear icons */
html body div[data-baseweb="select"] svg,
html body div[data-baseweb="select"] svg path {
    fill: #94A3B8 !important;
    color: #94A3B8 !important;
}

/* A6. Hover */
html body div[data-baseweb="select"] > div:hover {
    background-color: #141C27 !important;
    background: #141C27 !important;
    border-color: #4A5D78 !important;
}

html body div[data-baseweb="select"] > div:hover svg,
html body div[data-baseweb="select"] > div:hover svg path {
    fill: #2DD4BF !important;
    color: #2DD4BF !important;
}

/* A7. Focus / active / open (forgiving :is() list) */
html body div[data-baseweb="select"] > div:is(:focus-within, :focus, :active) {
    background-color: #121A24 !important;
    background: #121A24 !important;
    border-color: #14B8A6 !important;
    box-shadow: 0 0 0 3px rgba(20, 184, 166, 0.24) !important;
}

html body div[data-baseweb="select"] > div:is(:focus-within, :focus, :active) svg,
html body div[data-baseweb="select"] > div:is(:focus-within, :focus, :active) svg path {
    fill: #2DD4BF !important;
    color: #2DD4BF !important;
}

/* A8. Open state via :has() – kept in its OWN rule so browsers without
       :has() support only drop this rule, never the ones above */
html body div[data-baseweb="select"] > div:has([aria-expanded="true"]) {
    background-color: #121A24 !important;
    background: #121A24 !important;
    border-color: #14B8A6 !important;
    box-shadow: 0 0 0 3px rgba(20, 184, 166, 0.24) !important;
}

/* A9. Disabled */
html body div[data-baseweb="select"] > div[aria-disabled="true"] {
    background-color: #0C1017 !important;
    background: #0C1017 !important;
    border-color: #232D3B !important;
    opacity: 0.65 !important;
}

/* =====================================================
   B. OPEN DROPDOWN – POPOVER / MENU / LISTBOX (BODY-LEVEL PORTAL)
   ===================================================== */

/* B1. Popover shell */
html body div[data-baseweb="popover"] {
    background-color: #161D27 !important;
    background: #161D27 !important;
    color: #F8FAFC !important;
    color-scheme: dark !important;
    border: 1px solid #324054 !important;
    border-radius: 10px !important;
    overflow: hidden !important;
    box-shadow: 0 18px 42px rgba(0, 0, 0, 0.65) !important;
}

/* B2. Catch-all: every layer inside the popover is dark, whatever its
       class / tag / testid is (div, ul, li, span, p, nested wrappers) */
html body div[data-baseweb="popover"] :where(div, ul, li, span, p) {
    background-color: #161D27 !important;
    background: #161D27 !important;
    color: #E2E8F0 !important;
    border-color: #324054 !important;
    scrollbar-color: #324054 #161D27 !important;
}

/* B3. Menu / listbox containers even if rendered outside a popover node
       (covers both <ul> and <div> versions of the virtual dropdown) */
html body :is(ul, div)[role="listbox"],
html body :is(ul, div)[data-baseweb="menu"],
html body [data-testid="stSelectboxVirtualDropdown"] {
    background-color: #161D27 !important;
    background: #161D27 !important;
    color: #F8FAFC !important;
    border-color: #324054 !important;
    scrollbar-color: #324054 #161D27 !important;
}

/* B4. Dropdown scrollbars (separate rules: pseudo-elements must stand alone) */
html body :is(ul, div)[role="listbox"]::-webkit-scrollbar,
html body [data-testid="stSelectboxVirtualDropdown"]::-webkit-scrollbar {
    width: 7px !important;
    background: #161D27 !important;
}

html body :is(ul, div)[role="listbox"]::-webkit-scrollbar-track,
html body [data-testid="stSelectboxVirtualDropdown"]::-webkit-scrollbar-track {
    background: #161D27 !important;
}

html body :is(ul, div)[role="listbox"]::-webkit-scrollbar-thumb,
html body [data-testid="stSelectboxVirtualDropdown"]::-webkit-scrollbar-thumb {
    background: #324054 !important;
    border-radius: 999px !important;
}

/* =====================================================
   C. OPTIONS – NORMAL / NESTED / HOVER / FOCUS / SELECTED
   ===================================================== */

/* C1. Option rows */
html body :is(li, div)[role="option"],
html body :is(li, div)[data-baseweb="option"] {
    background-color: #161D27 !important;
    background: #161D27 !important;
    color: #E2E8F0 !important;
    -webkit-text-fill-color: #E2E8F0 !important;
    transition: background-color 0.12s ease, color 0.12s ease !important;
}

/* C2. Anything nested inside an option stays transparent and inherits the
       row colour, so the row highlight is clean and uniform */
html body :is(li, div)[role="option"] :where(*),
html body :is(li, div)[data-baseweb="option"] :where(*),
html body div[data-baseweb="popover"] :is(li, div)[role="option"] :where(*) {
    background-color: transparent !important;
    background: transparent !important;
    color: inherit !important;
    -webkit-text-fill-color: inherit !important;
}

/* C3. Hover / keyboard focus / BaseWeb highlighted */
html body :is(li, div)[role="option"]:is(:hover, :focus, :focus-visible, [data-highlighted="true"]),
html body :is(li, div)[data-baseweb="option"]:is(:hover, :focus, :focus-visible, [data-highlighted="true"]) {
    background-color: #202B3A !important;
    background: #202B3A !important;
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
}

/* C4. Selected option – dark teal accent */
html body :is(li, div)[role="option"][aria-selected="true"],
html body :is(li, div)[data-baseweb="option"][aria-selected="true"] {
    background-color: rgba(20, 184, 166, 0.20) !important;
    background: rgba(20, 184, 166, 0.20) !important;
    color: #2DD4BF !important;
    -webkit-text-fill-color: #2DD4BF !important;
    font-weight: 600 !important;
    box-shadow: inset 3px 0 0 #14B8A6 !important;
}

/* C5. Selected + hovered / focused */
html body :is(li, div)[role="option"][aria-selected="true"]:is(:hover, :focus, :focus-visible),
html body :is(li, div)[data-baseweb="option"][aria-selected="true"]:is(:hover, :focus, :focus-visible) {
    background-color: rgba(20, 184, 166, 0.28) !important;
    background: rgba(20, 184, 166, 0.28) !important;
    color: #5EEAD4 !important;
    -webkit-text-fill-color: #5EEAD4 !important;
}

/* =====================================================
   D. NUMBER INPUTS, TEXT INPUTS & OTHER WIDGETS (unchanged)
   ===================================================== */

html body div[data-testid="stNumberInput"] div[data-testid="stNumberInputContainer"],
html body div[data-testid="stNumberInput"] div[data-baseweb="input"],
html body div[data-testid="stTextInput"] div[data-baseweb="input"],
html body div[data-testid="stTextArea"] div[data-baseweb="textarea"],
html body div[data-baseweb="input"] > div,
html body div[data-baseweb="base-input"] {
    background-color: #0F141C !important;
    color: #F8FAFC !important;
    border-color: #324054 !important;
}

html body div[data-testid="stNumberInput"] div[data-testid="stNumberInputContainer"] {
    border: 1px solid #324054 !important;
    border-radius: 9px !important;
    overflow: hidden !important;
}

html body div[data-testid="stNumberInput"] div[data-testid="stNumberInputContainer"]:hover,
html body div[data-testid="stTextInput"] div[data-baseweb="input"]:hover {
    background-color: #141C27 !important;
    border-color: #4A5D78 !important;
}

html body div[data-testid="stNumberInput"] div[data-testid="stNumberInputContainer"]:focus-within,
html body div[data-testid="stTextInput"] div[data-baseweb="input"]:focus-within {
    background-color: #121A24 !important;
    border-color: #14B8A6 !important;
    box-shadow: 0 0 0 3px rgba(20, 184, 166, 0.24) !important;
}

/* Inner number/text input element + autofill fix */
html body div[data-testid="stNumberInput"] input,
html body div[data-testid="stTextInput"] input,
html body div[data-testid="stTextArea"] textarea,
html body div[data-baseweb="input"] input,
html body div[data-baseweb="base-input"] input {
    background-color: transparent !important;
    color: #F8FAFC !important;
    -webkit-text-fill-color: #F8FAFC !important;
    caret-color: #2DD4BF !important;
}

html body input:-webkit-autofill,
html body input:-webkit-autofill:hover,
html body input:-webkit-autofill:focus {
    -webkit-box-shadow: 0 0 0 1000px #0F141C inset !important;
    -webkit-text-fill-color: #F8FAFC !important;
    caret-color: #2DD4BF !important;
}

/* Number input step button container & buttons */
html body div[data-testid="stNumberInput"] div[data-testid="stNumberInputContainer"] > div:last-child,
html body div[data-testid="stNumberInput"] button,
html body button[data-testid="stNumberInputStepDown"],
html body button[data-testid="stNumberInputStepUp"] {
    background-color: #161D28 !important;
    color: #CBD5E1 !important;
    border-color: #253041 !important;
}

html body div[data-testid="stNumberInput"] button svg,
html body div[data-testid="stNumberInput"] button svg path {
    fill: #CBD5E1 !important;
    color: #CBD5E1 !important;
}

html body div[data-testid="stNumberInput"] button:hover,
html body button[data-testid="stNumberInputStepDown"]:hover,
html body button[data-testid="stNumberInputStepUp"]:hover {
    background-color: #1F2A38 !important;
    color: #2DD4BF !important;
}

html body div[data-testid="stNumberInput"] button:hover svg,
html body div[data-testid="stNumberInput"] button:hover svg path {
    fill: #2DD4BF !important;
    color: #2DD4BF !important;
}

/* MultiSelect & tags fallback if ever added */
html body div[data-baseweb="tag"] {
    background-color: rgba(20, 184, 166, 0.18) !important;
    color: #2DD4BF !important;
    border: 1px solid rgba(45, 212, 191, 0.35) !important;
}

/* Ensure tooltips stay dark */
html body div[data-baseweb="tooltip"],
html body div[data-baseweb="tooltip"] > div {
    background-color: #161D27 !important;
    color: #F8FAFC !important;
    border-color: #324054 !important;
}
</style>
""",
        unsafe_allow_html=True
    )

else:
    st.markdown(
        """
<style>
/* Light-Mode-only selectbox & dropdown fix.
   Uses explicit non-:where() specificity tiers so Emotion/BaseWeb dark rules
   and the shared style block can never override Light Mode.
   Does not affect Dark Mode or System Default. */

/* ---------- 1. CLOSED SELECT CONTROL (SIDEBAR, FORM & MAIN APP) ---------- */
/* Outer BaseWeb wrapper stays transparent */
html body :is([data-testid="stSidebar"], [data-testid="stForm"], .stApp) [data-testid="stSelectbox"] div[data-baseweb="select"] {
    background: transparent !important;
    background-color: transparent !important;
    background-image: none !important;
    color-scheme: light !important;
}

/* Visible closed select box: white background, light grey border, dark text */
html body :is([data-testid="stSidebar"], [data-testid="stForm"], .stApp) [data-testid="stSelectbox"] div[data-baseweb="select"] > div {
    background: #FFFFFF !important;
    background-color: #FFFFFF !important;
    background-image: none !important;
    color: #0F172A !important;
    -webkit-text-fill-color: #0F172A !important;
    border: 1px solid #CBD5E1 !important;
    border-color: #CBD5E1 !important;
    border-radius: 9px !important;
    box-shadow: none !important;
    color-scheme: light !important;
}

/* Every nested wrapper, value label, and combobox input inside the closed control
   (specificity 0,3,5 beats Emotion/BaseWeb atomic & multi-class rules) */
html body :is([data-testid="stSidebar"], [data-testid="stForm"], .stApp) [data-testid="stSelectbox"] div[data-baseweb="select"] > div :is(div, span, p, input, label, button) {
    background: transparent !important;
    background-color: transparent !important;
    background-image: none !important;
    color: #0F172A !important;
    -webkit-text-fill-color: #0F172A !important;
    caret-color: #0D9488 !important;
    color-scheme: light !important;
}

/* Fallback if a selectbox ever renders outside those containers */
html body div[data-baseweb="select"] > div {
    background: #FFFFFF !important;
    background-color: #FFFFFF !important;
    background-image: none !important;
    color: #0F172A !important;
    border: 1px solid #CBD5E1 !important;
    color-scheme: light !important;
}

/* Placeholder text */
html body [data-testid="stSelectbox"] div[data-baseweb="select"] input::placeholder {
    color: #64748B !important;
    -webkit-text-fill-color: #64748B !important;
    opacity: 1 !important;
}

/* Prevent browser autofill / dark color-scheme cache from turning the inner input dark */
html body :is([data-testid="stSidebar"], [data-testid="stForm"], .stApp) [data-testid="stSelectbox"] div[data-baseweb="select"] input:-webkit-autofill,
html body :is([data-testid="stSidebar"], [data-testid="stForm"], .stApp) [data-testid="stSelectbox"] div[data-baseweb="select"] input:-webkit-autofill:hover,
html body :is([data-testid="stSidebar"], [data-testid="stForm"], .stApp) [data-testid="stSelectbox"] div[data-baseweb="select"] input:-webkit-autofill:focus {
    -webkit-box-shadow: 0 0 0 1000px #FFFFFF inset !important;
    -webkit-text-fill-color: #0F172A !important;
    caret-color: #0D9488 !important;
}

/* Dropdown arrows & clear icons: dark */
html body :is([data-testid="stSidebar"], [data-testid="stForm"], .stApp) [data-testid="stSelectbox"] div[data-baseweb="select"] svg,
html body :is([data-testid="stSidebar"], [data-testid="stForm"], .stApp) [data-testid="stSelectbox"] div[data-baseweb="select"] svg path {
    fill: #334155 !important;
    color: #334155 !important;
}

/* Hover state (same specificity tier as base) */
html body :is([data-testid="stSidebar"], [data-testid="stForm"], .stApp) [data-testid="stSelectbox"] div[data-baseweb="select"] > div:hover {
    background: #FFFFFF !important;
    background-color: #FFFFFF !important;
    border-color: #94A3B8 !important;
}

html body :is([data-testid="stSidebar"], [data-testid="stForm"], .stApp) [data-testid="stSelectbox"] div[data-baseweb="select"] > div:hover svg,
html body :is([data-testid="stSidebar"], [data-testid="stForm"], .stApp) [data-testid="stSelectbox"] div[data-baseweb="select"] > div:hover svg path {
    fill: #0F172A !important;
    color: #0F172A !important;
}

/* Focus / active state */
html body :is([data-testid="stSidebar"], [data-testid="stForm"], .stApp) [data-testid="stSelectbox"] div[data-baseweb="select"] > div:is(:focus-within, :focus, :active) {
    background: #FFFFFF !important;
    background-color: #FFFFFF !important;
    border-color: #0D9488 !important;
    box-shadow: 0 0 0 3px rgba(13, 148, 136, 0.18) !important;
}

html body :is([data-testid="stSidebar"], [data-testid="stForm"], .stApp) [data-testid="stSelectbox"] div[data-baseweb="select"] > div:is(:focus-within, :focus, :active) svg,
html body :is([data-testid="stSidebar"], [data-testid="stForm"], .stApp) [data-testid="stSelectbox"] div[data-baseweb="select"] > div:is(:focus-within, :focus, :active) svg path {
    fill: #0F172A !important;
    color: #0F172A !important;
}

/* Open state (:has() kept standalone so older engines only skip this rule) */
html body :is([data-testid="stSidebar"], [data-testid="stForm"], .stApp) [data-testid="stSelectbox"] div[data-baseweb="select"] > div:has([aria-expanded="true"]) {
    background: #FFFFFF !important;
    background-color: #FFFFFF !important;
    border-color: #0D9488 !important;
    box-shadow: 0 0 0 3px rgba(13, 148, 136, 0.18) !important;
}

html body :is([data-testid="stSidebar"], [data-testid="stForm"], .stApp) [data-testid="stSelectbox"] div[data-baseweb="select"] > div:has([aria-expanded="true"]) svg,
html body :is([data-testid="stSidebar"], [data-testid="stForm"], .stApp) [data-testid="stSelectbox"] div[data-baseweb="select"] > div:has([aria-expanded="true"]) svg path {
    fill: #0F172A !important;
    color: #0F172A !important;
}

/* Disabled select box */
html body :is([data-testid="stSidebar"], [data-testid="stForm"], .stApp) [data-testid="stSelectbox"] div[data-baseweb="select"] > div[aria-disabled="true"] {
    background: #F1F5F9 !important;
    background-color: #F1F5F9 !important;
    border-color: #E2E8F0 !important;
    opacity: 0.75 !important;
}

/* ---------- 2. OPEN DROPDOWN PORTAL / MENU / LISTBOX (BODY LEVEL) ---------- */
/* Tier 1 (0,1,3 – 0,2,3): outer popover shell & all non-option wrappers */
html body div[data-baseweb="popover"] {
    background: #FFFFFF !important;
    background-color: #FFFFFF !important;
    background-image: none !important;
    color: #0F172A !important;
    color-scheme: light !important;
    border: 1px solid #CBD5E1 !important;
    border-radius: 10px !important;
    overflow: hidden !important;
    box-shadow: 0 14px 32px rgba(15, 23, 42, 0.12) !important;
}

html body div[data-baseweb="popover"] :is(div, ul, ol) {
    background: #FFFFFF !important;
    background-color: #FFFFFF !important;
    background-image: none !important;
    color: #0F172A !important;
    border-color: #CBD5E1 !important;
    color-scheme: light !important;
    scrollbar-color: #CBD5E1 #FFFFFF !important;
}

html body div[data-baseweb="popover"] [data-baseweb="menu"],
html body div[data-baseweb="popover"] [role="listbox"],
html body div[data-baseweb="popover"] [data-testid="stSelectboxVirtualDropdown"],
html body :is(ul, div)[role="listbox"],
html body :is(ul, div)[data-baseweb="menu"],
html body [data-testid="stSelectboxVirtualDropdown"] {
    background: #FFFFFF !important;
    background-color: #FFFFFF !important;
    background-image: none !important;
    color: #0F172A !important;
    border-color: #CBD5E1 !important;
    color-scheme: light !important;
    scrollbar-color: #CBD5E1 #FFFFFF !important;
}

html body div[data-baseweb="popover"] svg,
html body div[data-baseweb="popover"] svg path {
    fill: #0F172A !important;
    color: #0F172A !important;
}

/* Light scrollbars inside dropdown */
html body :is(ul, div)[role="listbox"]::-webkit-scrollbar,
html body [data-testid="stSelectboxVirtualDropdown"]::-webkit-scrollbar {
    width: 7px !important;
    background: #FFFFFF !important;
}

html body :is(ul, div)[role="listbox"]::-webkit-scrollbar-track,
html body [data-testid="stSelectboxVirtualDropdown"]::-webkit-scrollbar-track {
    background: #FFFFFF !important;
}

html body :is(ul, div)[role="listbox"]::-webkit-scrollbar-thumb,
html body [data-testid="stSelectboxVirtualDropdown"]::-webkit-scrollbar-thumb {
    background: #CBD5E1 !important;
    border-radius: 999px !important;
}

/* ---------- 3. DROPDOWN OPTIONS ---------- */
/* Tier 2 (0,2,3 – 0,2,4): normal option row — white bg, dark text */
html body div[data-baseweb="popover"] :is(li, div)[role="option"],
html body div[data-baseweb="popover"] :is(li, div)[data-baseweb="option"],
html body [data-testid="stSelectboxVirtualDropdown"] :is(li, div)[role="option"],
html body :is(ul, div)[role="listbox"] :is(li, div)[role="option"] {
    background: #FFFFFF !important;
    background-color: #FFFFFF !important;
    background-image: none !important;
    color: #0F172A !important;
    -webkit-text-fill-color: #0F172A !important;
    transition: background-color 0.12s ease, color 0.12s ease !important;
}

/* Tier 3 (0,3,4): hovered / focused / keyboard-highlighted — light grey bg, dark text */
html body div[data-baseweb="popover"] :is(li, div)[role="option"]:is(:hover, :focus, :focus-visible, [data-highlighted="true"]),
html body div[data-baseweb="popover"] :is(li, div)[data-baseweb="option"]:is(:hover, :focus, :focus-visible, [data-highlighted="true"]),
html body [data-testid="stSelectboxVirtualDropdown"] :is(li, div)[role="option"]:is(:hover, :focus, :focus-visible, [data-highlighted="true"]),
html body :is(ul, div)[role="listbox"] :is(li, div)[role="option"]:is(:hover, :focus, :focus-visible, [data-highlighted="true"]) {
    background: #F1F5F9 !important;
    background-color: #F1F5F9 !important;
    background-image: none !important;
    color: #0F172A !important;
    -webkit-text-fill-color: #0F172A !important;
}

/* Tier 4 (0,3,4): selected option — light teal bg, dark text */
html body div[data-baseweb="popover"] :is(li, div)[role="option"][aria-selected="true"],
html body div[data-baseweb="popover"] :is(li, div)[data-baseweb="option"][aria-selected="true"],
html body [data-testid="stSelectboxVirtualDropdown"] :is(li, div)[role="option"][aria-selected="true"],
html body :is(ul, div)[role="listbox"] :is(li, div)[role="option"][aria-selected="true"] {
    background: #CCFBF1 !important;
    background-color: #CCFBF1 !important;
    background-image: none !important;
    color: #0F172A !important;
    -webkit-text-fill-color: #0F172A !important;
    font-weight: 600 !important;
    box-shadow: inset 3px 0 0 #0D9488 !important;
}

/* Tier 5 (0,4,4): selected + hovered / focused — slightly deeper light teal, dark text */
html body div[data-baseweb="popover"] :is(li, div)[role="option"][aria-selected="true"]:is(:hover, :focus, :focus-visible, [data-highlighted="true"]),
html body div[data-baseweb="popover"] :is(li, div)[data-baseweb="option"][aria-selected="true"]:is(:hover, :focus, :focus-visible, [data-highlighted="true"]),
html body [data-testid="stSelectboxVirtualDropdown"] :is(li, div)[role="option"][aria-selected="true"]:is(:hover, :focus, :focus-visible, [data-highlighted="true"]),
html body :is(ul, div)[role="listbox"] :is(li, div)[role="option"][aria-selected="true"]:is(:hover, :focus, :focus-visible, [data-highlighted="true"]) {
    background: #B2F5EA !important;
    background-color: #B2F5EA !important;
    background-image: none !important;
    color: #0F172A !important;
    -webkit-text-fill-color: #0F172A !important;
}

/* Tier 6 (0,2,5 – 0,3,5): nested elements INSIDE an option row stay transparent
   so they never paint a white box on top of the light grey/teal row highlight */
html body div[data-baseweb="popover"] :is(li, div)[role="option"] :is(div, span, p, label, a, strong, em, small),
html body div[data-baseweb="popover"] :is(li, div)[data-baseweb="option"] :is(div, span, p, label, a, strong, em, small),
html body div[data-baseweb="popover"] [role="listbox"] :is(li, div)[role="option"] :is(div, span, p, label, a, strong, em, small),
html body [data-testid="stSelectboxVirtualDropdown"] :is(li, div)[role="option"] :is(div, span, p, label, a, strong, em, small) {
    background: transparent !important;
    background-color: transparent !important;
    background-image: none !important;
    color: inherit !important;
    -webkit-text-fill-color: inherit !important;
}

/* ---------- 4. NUMBER / TEXT INPUTS (PRESERVED) ---------- */
html body div[data-testid="stNumberInput"] div[data-testid="stNumberInputContainer"],
html body div[data-testid="stNumberInput"] div[data-baseweb="input"],
html body div[data-testid="stTextInput"] div[data-baseweb="input"],
html body div[data-baseweb="input"] > div,
html body div[data-baseweb="base-input"] {
    background-color: #F8FAFC !important; color: #0F172A !important; border-color: #CBD5E1 !important;
}
html body div[data-testid="stNumberInput"] input,
html body div[data-testid="stTextInput"] input,
html body div[data-baseweb="input"] input,
html body div[data-baseweb="base-input"] input {
    background-color: transparent !important; color: #0F172A !important;
    -webkit-text-fill-color: #0F172A !important; caret-color: #0D9488 !important;
}
html body div[data-testid="stNumberInput"] button,
html body button[data-testid="stNumberInputStepDown"],
html body button[data-testid="stNumberInputStepUp"] {
    background-color: #F1F5F9 !important; color: #334155 !important; border-color: #E2E8F0 !important;
}
html body div[data-testid="stNumberInput"] button svg,
html body div[data-testid="stNumberInput"] button svg path { fill: #334155 !important; color: #334155 !important; }
html body div[data-testid="stNumberInput"] button:hover,
html body button[data-testid="stNumberInputStepDown"]:hover,
html body button[data-testid="stNumberInputStepUp"]:hover {
    background-color: #E2E8F0 !important; color: #0F766E !important;
}

/* ---------- 5. TOOLTIPS (PRESERVED) ---------- */
html body div[data-baseweb="tooltip"],
html body div[data-baseweb="tooltip"] > div {
    background-color: #FFFFFF !important; color: #0F172A !important; border-color: #CBD5E1 !important;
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
# SIDEBAR NAVIGATION & THEME SELECTOR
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
""",
        unsafe_allow_html=True
    )

    st.selectbox(
        "Theme",
        THEME_OPTIONS,
        key="theme_mode",
        format_func=lambda x: {
            "Light Mode": "☀️  Light Mode",
            "Dark Mode": "🌙  Dark Mode",
            "System Default": "🖥️  System Default (Dark)",
        }[x],
        label_visibility="collapsed"
    )

    st.markdown(
        """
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

            # Visual styling tokens derived strictly from prediction & active theme
            is_churn = prediction == "Yes"
            ring_color = t["risk_accent"] if is_churn else t["safe_accent"]
            track_color = t["risk_track"] if is_churn else t["safe_track"]
            alert_bg = t["risk_bg"] if is_churn else t["safe_bg"]
            alert_border = t["risk_border"] if is_churn else t["safe_border"]
            alert_text = t["risk_fg"] if is_churn else t["safe_fg"]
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
font-size="22" font-weight="700" fill="{t["text_primary"]}">{probability_percentage:.2f}%</text>
<text x="70" y="86" text-anchor="middle" font-family="Inter, sans-serif"
font-size="8.5" font-weight="700" letter-spacing="0.9" fill="{t["text_muted"]}">CHURN PROBABILITY</text>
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
            alert_bg = t["risk_bg"] if is_churn else t["safe_bg"]
            alert_border = t["risk_border"] if is_churn else t["safe_border"]
            alert_text = t["risk_fg"] if is_churn else t["safe_fg"]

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
                f"""
<div style="display:flex; justify-content:space-between; align-items:center;">
<div class="result-label">ASSESSMENT PANEL</div>
<span class="result-badge-idle">● Awaiting Input</span>
</div>
<div class="gauge-wrap" style="padding-top:24px;">
<svg width="164" height="164" viewBox="0 0 140 140">
<circle cx="70" cy="70" r="58" fill="none" stroke="{t["idle_ring"]}" stroke-width="10" stroke-dasharray="6 6" />
<text x="70" y="68" text-anchor="middle" font-family="JetBrains Mono, monospace"
font-size="24" font-weight="700" fill="{t["idle_num"]}">--%</text>
<text x="70" y="86" text-anchor="middle" font-family="Inter, sans-serif"
font-size="8.5" font-weight="700" letter-spacing="0.9" fill="{t["idle_num"]}">CHURN PROBABILITY</text>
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
# =====================================================

st.set_page_config(
    page_title="ChurnIQ | Customer Churn Prediction",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# =====================================================
# CUSTOM DESIGN (UI ONLY)
# =====================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500;600;700&display=swap');

:root {
    --bg: #EEF2F1;
    --surface: #FFFFFF;
    --ink: #10231F;
    --ink-soft: #4B5F5A;
    --ink-faint: #7A8D88;
    --line: #D5DEDB;
    --accent: #0F766E;
    --accent-dark: #0B5A54;
    --risk: #B42318;
    --risk-bg: #FDECEA;
    --safe: #137A4B;
    --safe-bg: #E6F5EC;
}

/* Base */
html, body, .stApp, .stApp * {
    font-family: 'Instrument Sans', -apple-system, 'Segoe UI', sans-serif;
}

.stApp {
    background-color: var(--bg);
    color: var(--ink);
}

.block-container {
    max-width: 1280px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

header[data-testid="stHeader"] {
    background: transparent;
}

/* Page header */
.app-header {
    background: var(--ink);
    border-radius: 14px;
    padding: 30px 34px;
    margin-bottom: 30px;
    border-left: 8px solid var(--accent);
}

.app-title {
    color: #FFFFFF;
    font-size: 34px;
    font-weight: 700;
    letter-spacing: -0.8px;
    line-height: 1.15;
}

.app-subtitle {
    color: #B7C9C5;
    font-size: 15px;
    margin-top: 10px;
    max-width: 640px;
    line-height: 1.5;
}

/* Section headings */
.section-heading {
    color: var(--ink);
    font-size: 20px;
    font-weight: 700;
    letter-spacing: -0.3px;
    margin-bottom: 4px;
}

.section-description {
    color: var(--ink-soft);
    font-size: 14px;
    margin-bottom: 18px;
}

/* Cards */
div[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: var(--surface);
    border: 1px solid var(--line);
    border-radius: 12px;
    padding: 20px 22px;
}

/* Form wrapper: no extra frame around the three cards */
div[data-testid="stForm"] {
    border: none;
    padding: 0;
    background: transparent;
}

/* Input labels */
div[data-testid="stWidgetLabel"] label p {
    color: var(--ink);
    font-weight: 600;
    font-size: 14px;
}

/* Input fields */
div[data-baseweb="select"] > div,
div[data-baseweb="input"] > div {
    background-color: #F8FAF9;
    border: 1px solid var(--line);
    border-radius: 8px;
}

div[data-baseweb="select"] > div:focus-within,
div[data-baseweb="input"] > div:focus-within {
    border-color: var(--accent);
    box-shadow: 0 0 0 1px var(--accent);
}

/* Predict button */
div.stButton > button,
div[data-testid="stFormSubmitButton"] > button {
    background: var(--accent);
    color: #FFFFFF;
    border: none;
    border-radius: 9px;
    min-height: 52px;
    font-size: 16px;
    font-weight: 600;
}

div.stButton > button:hover,
div[data-testid="stFormSubmitButton"] > button:hover {
    background: var(--accent-dark);
    color: #FFFFFF;
    border: none;
}

div[data-testid="stFormSubmitButton"] > button:focus-visible {
    outline: 3px solid #99D5CF;
    outline-offset: 2px;
}

/* Result */
.result-label {
    color: var(--ink-soft);
    font-size: 14px;
    font-weight: 600;
}

.result-value {
    font-size: 44px;
    font-weight: 700;
    letter-spacing: -1.5px;
    line-height: 1.1;
    margin: 6px 0 12px 0;
}

.result-value.risk { color: var(--risk); }
.result-value.safe { color: var(--safe); }

.result-note {
    color: var(--ink-soft);
    font-size: 14px;
    margin-top: 10px;
}

div[data-testid="stProgress"] > div > div > div {
    background-color: #DDE6E3;
    height: 10px;
}

div[data-testid="stProgress"] > div > div > div > div {
    background-color: var(--accent);
}

div[data-testid="stAlert"] {
    border-radius: 10px;
}

hr {
    border-color: var(--line);
}

/* Footer */
.footer {
    text-align: center;
    color: var(--ink-faint);
    font-size: 13px;
    padding-top: 30px;
    padding-bottom: 10px;
    line-height: 1.6;
}

</style>
""", unsafe_allow_html=True)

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
# APPLICATION HEADER
# =====================================================

st.markdown("""
<div class="app-header">
    <div class="app-title">📊 Customer Churn Prediction</div>
    <div class="app-subtitle">
        Enter a customer's profile, services and billing details to see how likely they are to leave.
    </div>
</div>
""", unsafe_allow_html=True)

# =====================================================
# CUSTOMER INPUT FORM
# =====================================================

st.markdown(
    '<div class="section-heading">Customer information</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-description">Fill in all three sections, then run the prediction.</div>',
    unsafe_allow_html=True
)

with st.form("customer_form"):

    # -------------------------------------------------
    # SECTION 1: CUSTOMER PROFILE
    # -------------------------------------------------

    with st.container(border=True):

        st.markdown(
            '<div class="section-heading">👤 Customer profile</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            '<div class="section-description">Personal information and service usage.</div>',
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

    st.write("")

    # -------------------------------------------------
    # SECTION 2: ADDITIONAL SERVICES
    # -------------------------------------------------

    with st.container(border=True):

        st.markdown(
            '<div class="section-heading">🌐 Additional services</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            '<div class="section-description">Select the services the customer subscribes to.</div>',
            unsafe_allow_html=True
        )

        col1, col2, col3 = st.columns(3)

        service_options = ["No", "Yes", "No internet service"]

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

    st.write("")

    # -------------------------------------------------
    # SECTION 3: BILLING AND CONTRACT
    # -------------------------------------------------

    with st.container(border=True):

        st.markdown(
            '<div class="section-heading">💳 Billing & contract</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            "<div class=\"section-description\">Payment and billing details for this customer.</div>",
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

    st.write("")

    submitted = st.form_submit_button(
        "🔍 Predict Customer Churn",
        use_container_width=True
    )

# =====================================================
# PREDICTION LOGIC
# =====================================================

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
    # PREDICTION RESULT
    # =================================================

    st.write("")
    st.divider()

    st.markdown(
        '<div class="section-heading">Prediction result</div>',
        unsafe_allow_html=True
    )

    if hasattr(model, "predict_proba"):

        probabilities = model.predict_proba(customer_encoded)[0]

        churn_probability = probabilities[
            list(model.classes_).index("Yes")
        ]

        probability_percentage = churn_probability * 100

        with st.container(border=True):

            col1, col2 = st.columns([1.4, 1])

            with col1:

                st.markdown(
                    '<div class="result-label">Customer status</div>',
                    unsafe_allow_html=True
                )

                if prediction == "Yes":

                    st.error("⚠️ This customer is likely to churn.")

                    st.markdown(
                        '<div class="result-note">Potential churn risk detected.</div>',
                        unsafe_allow_html=True
                    )

                else:

                    st.success("✅ This customer is likely to stay.")

                    st.markdown(
                        '<div class="result-note">Customer is predicted to stay.</div>',
                        unsafe_allow_html=True
                    )

            with col2:

                st.markdown(
                    '<div class="result-label">Churn probability</div>',
                    unsafe_allow_html=True
                )

                value_class = "risk" if prediction == "Yes" else "safe"

                st.markdown(
                    f'<div class="result-value {value_class}">{probability_percentage:.2f}%</div>',
                    unsafe_allow_html=True
                )

                st.progress(float(churn_probability))

    else:

        with st.container(border=True):

            if prediction == "Yes":
                st.error("⚠️ This customer is likely to churn.")
            else:
                st.success("✅ This customer is likely to stay.")

# =====================================================
# FOOTER
# =====================================================

st.markdown("""
<div class="footer">
    Customer Churn Prediction | Machine Learning Project<br>
    Built with Python, Scikit-learn and Streamlit
</div>
""", unsafe_allow_html=True)
