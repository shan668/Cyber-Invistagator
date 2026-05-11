import streamlit as st

def load_css():
    if "theme" not in st.session_state:
        st.session_state.theme = "dark"

    if st.session_state.theme == "dark":
        app_bg = "#0d0a06"
        sidebar_bg = "#120e08"
        metric_bg = "#120e08"
        text_color = "#c8a882"
        heading_color = "#ff6a00"
        input_bg = "#120e08"
        border = "#ff6a0033"
        border_hover = "#ff6a00aa"
        btn_color = "#ff6a00"
        p_color = "#c8a882"
    else:
        app_bg = "#fff8f0"
        sidebar_bg = "#fff0e0"
        metric_bg = "#fff0e0"
        text_color = "#3a2a1a"
        heading_color = "#cc5500"
        input_bg = "#fff8f0"
        border = "#cc550033"
        border_hover = "#cc5500aa"
        btn_color = "#cc5500"
        p_color = "#5a4a3a"

    st.markdown(f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Share+Tech+Mono&family=Rajdhani:wght@400;600&display=swap');

    .stApp {{
        background: {app_bg} !important;
        color: {text_color};
        font-family: 'Rajdhani', sans-serif;
    }}

    section[data-testid="stSidebar"] {{
        background: {sidebar_bg} !important;
        border-right: 1px solid {border};
    }}

    section[data-testid="stSidebar"] .stRadio label {{
        color: {btn_color} !important;
        font-family: 'Share Tech Mono', monospace !important;
        font-size: 14px !important;
        letter-spacing: 1px;
        transition: color 0.3s ease;
    }}

    section[data-testid="stSidebar"] .stRadio label:hover {{
        color: {text_color} !important;
    }}

    div[data-testid="metric-container"] {{
        background: {metric_bg};
        border: 1px solid {border};
        border-radius: 12px;
        padding: 16px;
        transition: border 0.3s ease;
    }}

    div[data-testid="metric-container"]:hover {{
        border: 1px solid {border_hover};
    }}

    div[data-testid="metric-container"] label {{
        color: {btn_color} !important;
        font-family: 'Share Tech Mono', monospace !important;
        font-size: 12px !important;
        letter-spacing: 2px;
    }}

    div[data-testid="metric-container"] div[data-testid="metric-value"] {{
        color: {text_color} !important;
        font-size: 28px !important;
        font-weight: 600;
    }}

    .stButton > button {{
        background: transparent !important;
        border: 1px solid {btn_color} !important;
        color: {btn_color} !important;
        font-family: 'Share Tech Mono', monospace !important;
        letter-spacing: 2px;
        border-radius: 4px;
        padding: 8px 24px;
        transition: all 0.3s ease;
    }}

    .stButton > button:hover {{
        background: {border} !important;
        color: {text_color} !important;
        border-color: {text_color} !important;
    }}

    .stTextInput > div > input {{
        background: {input_bg} !important;
        border: 1px solid {border} !important;
        color: {text_color} !important;
        font-family: 'Share Tech Mono', monospace !important;
        border-radius: 4px;
    }}

    .stTextInput > div > input:focus {{
        border: 1px solid {btn_color} !important;
    }}

    .stDataFrame {{
        border: 1px solid {border} !important;
        border-radius: 8px;
    }}

    h1, h2, h3 {{
        color: {heading_color} !important;
        font-family: 'Share Tech Mono', monospace !important;
        letter-spacing: 2px;
    }}

    p, li, label {{
        color: {p_color} !important;
    }}

    hr {{
        border-color: {border} !important;
    }}

    .stAlert {{
        border-radius: 8px !important;
        font-family: 'Share Tech Mono', monospace !important;
    }}
    </style>
    """, unsafe_allow_html=True)