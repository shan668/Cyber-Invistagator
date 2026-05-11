import streamlit as st
from ui.styles import load_css
from ui.components import banner
from modules.port_scanner import show_port_scanner
from modules.log_analyzer import show_log_analyzer
from modules.packet_analyzer import show_packet_analyzer
from modules.web_scraper import show_web_scraper
from modules.intrusion_alert import show_intrusion_alert

st.set_page_config(
    page_title="Cyber Investigator",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

load_css()
banner()

st.sidebar.title("Navigation")
page = st.sidebar.radio(
    "Choose Module",
    ["Dashboard", "Port Scanner", "Log Analyzer", "Packet Analyzer", "Web Scraping (Threat Intelligence)", "Intrusion Alert"]
)

if page == "Dashboard":
    st.subheader("Welcome to Cyber Investigator")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Modules", "5")
    with col2:
        st.metric("PCAP Support", "Yes")
    with col3:
        st.metric("Web Scraping", "Enabled")
    with col4:
        st.metric("Log Alerts", "Enabled")

    st.markdown("---")

    st.subheader("Project Overview")
    st.write(
        "Cyber Investigator is a beginner-friendly cybersecurity tool that combines "
        "port scanning, log analysis, packet analysis, web scraping and intrusion detection in one dashboard."
    )

    st.subheader("Features Included")
    st.markdown("""
    - **Port Scanner** → Scan target IP and detect open ports
    - **Log Analyzer** → Detect failed logins, brute force activity, suspicious IPs
    - **Packet Analyzer** → Analyze text packets and PCAP files
    - **Web Scraping (Threat Intelligence)** → Extract title, headings, links, and text from websites
    - **Intrusion Alert** → Automatically detect and alert intrusion attempts from logs
    """)

    st.subheader("Use Cases")
    st.markdown("""
    - Basic network reconnaissance
    - Security log monitoring
    - Packet inspection for suspicious patterns
    - Website structure analysis
    - Real time intrusion detection
    """)

elif page == "Port Scanner":
    show_port_scanner()

elif page == "Log Analyzer":
    show_log_analyzer()

elif page == "Packet Analyzer":
    show_packet_analyzer()

elif page == "Web Scraping (Threat Intelligence)":
    show_web_scraper()

elif page == "Intrusion Alert":
    show_intrusion_alert()