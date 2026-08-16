"""Central theme / CSS injection for the RENEWAI Streamlit app."""
import base64
import os

import streamlit as st

ASSETS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "images")

PALETTE = {
    "deep_violet": "#4C1D95",
    "royal_violet": "#6D28D9",
    "electric_violet": "#8B5CF6",
    "bright_purple": "#A855F7",
    "lavender": "#C4B5FD",
    "bg1": "#0B0712",
    "bg2": "#100A1A",
    "bg3": "#181025",
    "bg4": "#211638",
    "white": "#F8FAFC",
    "light_lav": "#DDD6FE",
    "muted_lav": "#A78BFA",
    "green": "#22C55E",
    "amber": "#F59E0B",
    "red": "#EF4444",
}


def image_to_base64(filename: str) -> str:
    path = os.path.join(ASSETS, filename)
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode()


def inject_global_css():
    p = PALETTE
    st.markdown(
        f"""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;600;700&family=Inter:wght@300;400;500;600;700&display=swap');

        html, body, [class*="css"] {{
            font-family: 'Inter', sans-serif;
        }}

        .stApp {{
            background: radial-gradient(circle at 15% 10%, {p['bg4']} 0%, {p['bg2']} 45%, {p['bg1']} 100%);
            color: {p['white']};
        }}

        h1, h2, h3, h4, .renewai-heading {{
            font-family: 'Space Grotesk', sans-serif;
            letter-spacing: 0.3px;
        }}

        /* Sidebar */
        section[data-testid="stSidebar"] {{
            background: linear-gradient(180deg, {p['bg3']} 0%, {p['bg1']} 100%);
            border-right: 1px solid rgba(139,92,246,0.25);
        }}
        section[data-testid="stSidebar"] * {{
            color: {p['light_lav']} !important;
        }}

        /* Headers/toolbar transparent */
        header[data-testid="stHeader"] {{
            background: rgba(11,7,18,0.0);
        }}

        /* Glass card */
        .glass-card {{
            background: rgba(139, 92, 246, 0.07);
            border: 1px solid rgba(196, 181, 253, 0.18);
            border-radius: 18px;
            padding: 1.4rem 1.6rem;
            backdrop-filter: blur(14px);
            -webkit-backdrop-filter: blur(14px);
            box-shadow: 0 8px 32px rgba(76, 29, 149, 0.35);
            margin-bottom: 1rem;
        }}

        .glass-card-glow {{
            border: 1.5px solid {p['electric_violet']};
            box-shadow: 0 0 24px rgba(139, 92, 246, 0.55), 0 8px 32px rgba(76,29,149,0.4);
        }}

        .metric-label {{
            color: {p['muted_lav']};
            font-size: 0.78rem;
            text-transform: uppercase;
            letter-spacing: 1.2px;
            margin-bottom: 0.2rem;
        }}
        .metric-value {{
            font-family: 'Space Grotesk', sans-serif;
            font-size: 1.9rem;
            font-weight: 700;
            color: {p['white']};
        }}
        .metric-delta-up {{ color: {p['green']}; font-size: 0.85rem; }}
        .metric-delta-down {{ color: {p['red']}; font-size: 0.85rem; }}

        .status-dot {{
            display: inline-block;
            width: 9px; height: 9px;
            border-radius: 50%;
            margin-right: 6px;
            box-shadow: 0 0 8px currentColor;
        }}
        .status-online {{ background: {p['green']}; color: {p['green']}; }}
        .status-warning {{ background: {p['amber']}; color: {p['amber']}; }}
        .status-offline {{ background: {p['red']}; color: {p['red']}; }}

        .badge {{
            display: inline-block;
            padding: 3px 12px;
            border-radius: 999px;
            font-size: 0.72rem;
            font-weight: 600;
            letter-spacing: 0.6px;
            background: rgba(139,92,246,0.18);
            border: 1px solid rgba(139,92,246,0.5);
            color: {p['light_lav']};
        }}

        .gradient-divider {{
            height: 2px;
            border: none;
            background: linear-gradient(90deg, transparent, {p['electric_violet']}, transparent);
            margin: 1.2rem 0;
        }}

        .brand-title {{
            font-family: 'Space Grotesk', sans-serif;
            font-weight: 700;
            font-size: 2.1rem;
            background: linear-gradient(90deg, {p['lavender']}, {p['bright_purple']} 60%, {p['electric_violet']});
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
            letter-spacing: 1px;
        }}
        .brand-subtitle {{
            color: {p['muted_lav']};
            font-size: 0.85rem;
            letter-spacing: 0.5px;
            margin-top: -6px;
        }}

        /* Buttons */
        div.stButton > button, .stFormSubmitButton > button {{
            background: linear-gradient(90deg, {p['royal_violet']}, {p['electric_violet']});
            color: {p['white']};
            border: none;
            border-radius: 10px;
            padding: 0.55rem 1.4rem;
            font-weight: 600;
            letter-spacing: 0.3px;
            box-shadow: 0 4px 18px rgba(139,92,246,0.45);
            transition: all 0.15s ease-in-out;
        }}
        div.stButton > button:hover, .stFormSubmitButton > button:hover {{
            box-shadow: 0 6px 26px rgba(168,85,247,0.65);
            transform: translateY(-1px);
        }}

        /* Inputs */
        .stTextInput input, .stTextArea textarea, .stNumberInput input, .stSelectbox div[data-baseweb="select"] {{
            background: rgba(24,16,37,0.75) !important;
            border: 1px solid rgba(196,181,253,0.25) !important;
            color: {p['white']} !important;
            border-radius: 8px !important;
        }}

        /* Tabs */
        .stTabs [data-baseweb="tab"] {{
            color: {p['muted_lav']};
        }}
        .stTabs [aria-selected="true"] {{
            color: {p['white']} !important;
            border-bottom-color: {p['electric_violet']} !important;
        }}

        /* DataFrame */
        [data-testid="stDataFrame"] {{
            border-radius: 12px;
            overflow: hidden;
            border: 1px solid rgba(139,92,246,0.25);
        }}

        #MainMenu, footer {{visibility: hidden;}}
        </style>
        """,
        unsafe_allow_html=True,
    )


def hero_bg_style(image_filename: str, opacity: float = 1.0) -> str:
    b64 = image_to_base64(image_filename)
    return (
        f"background-image: linear-gradient(180deg, rgba(11,7,18,{1-opacity}), rgba(11,7,18,{1-opacity})), "
        f"url('data:image/png;base64,{b64}');"
        "background-size: cover; background-position: center;"
    )


def status_dot(status: str) -> str:
    cls = {"online": "status-online", "warning": "status-warning", "offline": "status-offline"}.get(status, "status-online")
    label = {"online": "ONLINE", "warning": "WARNING", "offline": "OFFLINE"}.get(status, status.upper())
    return f'<span class="status-dot {cls}"></span><span style="font-size:0.85rem;letter-spacing:0.5px;">{label}</span>'


def brand_header(subtitle: str = "Physics-Informed Renewable Intelligence"):
    st.markdown(
        f"""
        <div style="display:flex;align-items:center;justify-content:space-between;margin-bottom:0.4rem;">
            <div>
                <div class="brand-title">RENEWAI</div>
                <div class="brand-subtitle">{subtitle}</div>
            </div>
            <div class="badge">{status_dot('online')}&nbsp; AI SYSTEM ONLINE</div>
        </div>
        <hr class="gradient-divider"/>
        """,
        unsafe_allow_html=True,
    )
