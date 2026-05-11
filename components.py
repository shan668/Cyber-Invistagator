import streamlit as st

def banner():
    # Initialize theme
    if "theme" not in st.session_state:
        st.session_state.theme = "dark"

    # Colors based on theme
    if st.session_state.theme == "dark":
        banner_bg = "#120e08"
        border_color = "#ff6a0033"
        title_color = "#ff6a00"
        subtitle_color = "#7a5a38"
        tag_color = "#ff6a00"
        tag_border = "#ff6a0044"
        shimmer_color = "#ff6a00"
    else:
        banner_bg = "#fff8f0"
        border_color = "#ff6a0055"
        title_color = "#cc5500"
        subtitle_color = "#aa7744"
        tag_color = "#cc5500"
        tag_border = "#cc550044"
        shimmer_color = "#cc5500"

    # Toggle button in top right
    col1, col2 = st.columns([9, 1])

    with col2:
        current = st.session_state.theme
        label = "🌙" if current == "dark" else "☀️"
        if st.button(label, help="Toggle Dark/Light Mode"):
            st.session_state.theme = "light" if current == "dark" else "dark"
            st.rerun()

    with col1:
        st.markdown(f"""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Share+Tech+Mono&display=swap');

        @keyframes fadeIn {{
            from {{ opacity: 0; transform: translateY(-10px); }}
            to   {{ opacity: 1; transform: translateY(0); }}
        }}
        @keyframes glitch {{
            0%   {{ text-shadow: 2px 0 {shimmer_color}, -2px 0 #ff0000; }}
            25%  {{ text-shadow: -2px 0 {shimmer_color}, 2px 0 #ff0000; }}
            50%  {{ text-shadow: 2px 0 #ff0000, -2px 0 {shimmer_color}; }}
            75%  {{ text-shadow: -2px 0 #ff0000, 2px 0 {shimmer_color}; }}
            100% {{ text-shadow: 2px 0 {shimmer_color}, -2px 0 #ff0000; }}
        }}
        @keyframes borderPulse {{
            0%, 100% {{ border-color: {border_color}; }}
            50%      {{ border-color: {shimmer_color}aa; }}
        }}
        @keyframes shimmer {{
            0%   {{ transform: translateX(-100%); }}
            100% {{ transform: translateX(100%); }}
        }}
        .cyber-banner {{
            padding: 28px 32px;
            border-radius: 8px;
            background: {banner_bg};
            border: 1px solid {border_color};
            margin-bottom: 24px;
            animation: fadeIn 0.8s ease, borderPulse 3s infinite;
            position: relative;
            overflow: hidden;
        }}
        .cyber-banner::before {{
            content: '';
            position: absolute;
            top: 0; left: 0; right: 0;
            height: 1px;
            background: linear-gradient(90deg, transparent, {shimmer_color}, transparent);
            animation: shimmer 3s infinite;
        }}
        .cyber-title {{
            font-family: 'Share Tech Mono', monospace;
            font-size: 32px;
            color: {title_color};
            margin: 0 0 8px 0;
            animation: glitch 5s infinite;
            letter-spacing: 4px;
        }}
        .cyber-subtitle {{
            font-family: 'Share Tech Mono', monospace;
            font-size: 13px;
            color: {subtitle_color};
            letter-spacing: 3px;
            margin: 0;
        }}
        .cyber-tag {{
            display: inline-block;
            font-family: 'Share Tech Mono', monospace;
            font-size: 10px;
            color: {tag_color};
            border: 1px solid {tag_border};
            padding: 2px 8px;
            border-radius: 2px;
            margin-top: 12px;
            letter-spacing: 2px;
        }}
        .corner {{
            position: absolute;
            width: 12px;
            height: 12px;
            border-color: {title_color};
            border-style: solid;
        }}
        .corner-tl {{ top: 8px; left: 8px; border-width: 1px 0 0 1px; }}
        .corner-tr {{ top: 8px; right: 8px; border-width: 1px 1px 0 0; }}
        .corner-bl {{ bottom: 8px; left: 8px; border-width: 0 0 1px 1px; }}
        .corner-br {{ bottom: 8px; right: 8px; border-width: 0 1px 1px 0; }}
        </style>

        <div class='cyber-banner'>
            <div class='corner corner-tl'></div>
            <div class='corner corner-tr'></div>
            <div class='corner corner-bl'></div>
            <div class='corner corner-br'></div>
            <h1 class='cyber-title'>🛡️ CYBER INVESTIGATOR</h1>
            <p class='cyber-subtitle'>// ADVANCED SECURITY ANALYSIS DASHBOARD //</p>
            <span class='cyber-tag'>● SYSTEM ACTIVE</span>
            <span class='cyber-tag' style='margin-left:8px;'>▸ v1.0.0</span>
        </div>
        """, unsafe_allow_html=True)