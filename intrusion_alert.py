import streamlit as st
import re
import pandas as pd
from collections import Counter
import plotly.express as px


INTRUSION_RULES = [
    {
        "name": "Brute Force Attack",
        "pattern": r"failed password|authentication failed|login failed|invalid user",
        "severity": "HIGH",
        "color": "#ff4444",
        "emoji": "🔴",
        "description": "Multiple failed login attempts detected — possible brute force attack"
    },
    {
        "name": "Port Scan Detected",
        "pattern": r"port scan|nmap|portscan|syn scan|xmas scan",
        "severity": "HIGH",
        "color": "#ff4444",
        "emoji": "🔴",
        "description": "Port scanning activity detected — possible reconnaissance"
    },
    {
        "name": "SQL Injection Attempt",
        "pattern": r"union\s+select|or\s+1=1|drop\s+table|insert\s+into|select\s+\*",
        "severity": "HIGH",
        "color": "#ff4444",
        "emoji": "🔴",
        "description": "SQL injection patterns detected in logs"
    },
    {
        "name": "Unauthorized Access",
        "pattern": r"unauthorized|access denied|forbidden|401|403",
        "severity": "MEDIUM",
        "color": "#ffaa00",
        "emoji": "🟡",
        "description": "Unauthorized access attempts detected"
    },
    {
        "name": "Malware Activity",
        "pattern": r"malware|virus|trojan|ransomware|backdoor|rootkit",
        "severity": "CRITICAL",
        "color": "#ff0000",
        "emoji": "🚨",
        "description": "Malware related activity detected in logs"
    },
    {
        "name": "XSS Attack Attempt",
        "pattern": r"<script>|javascript:|onerror=|onload=",
        "severity": "HIGH",
        "color": "#ff4444",
        "emoji": "🔴",
        "description": "Cross site scripting attack patterns detected"
    },
    {
        "name": "Suspicious IP Activity",
        "pattern": r"blocked|blacklist|banned|suspicious",
        "severity": "MEDIUM",
        "color": "#ffaa00",
        "emoji": "🟡",
        "description": "Suspicious IP activity detected in logs"
    },
    {
        "name": "Privilege Escalation",
        "pattern": r"sudo|su root|privilege|escalation|root access",
        "severity": "CRITICAL",
        "color": "#ff0000",
        "emoji": "🚨",
        "description": "Possible privilege escalation attempt detected"
    },
    {
        "name": "DDoS Activity",
        "pattern": r"ddos|flood|syn flood|udp flood|too many requests",
        "severity": "CRITICAL",
        "color": "#ff0000",
        "emoji": "🚨",
        "description": "Possible DDoS attack activity detected"
    },
    {
        "name": "Directory Traversal",
        "pattern": r"\.\./|\.\.\\|etc/passwd|etc/shadow",
        "severity": "HIGH",
        "color": "#ff4444",
        "emoji": "🔴",
        "description": "Directory traversal attack attempt detected"
    }
]


def analyze_intrusions(text):
    alerts = []
    lines = text.splitlines()

    for rule in INTRUSION_RULES:
        matching_lines = []
        for line in lines:
            if re.search(rule["pattern"], line, re.IGNORECASE):
                matching_lines.append(line)

        if matching_lines:
            alerts.append({
                "name": rule["name"],
                "severity": rule["severity"],
                "color": rule["color"],
                "emoji": rule["emoji"],
                "description": rule["description"],
                "count": len(matching_lines),
                "lines": matching_lines[:5]
            })

    return alerts


def show_intrusion_alert():
    st.subheader("Intrusion Alert Script")

    uploaded = st.file_uploader("Upload log file for intrusion detection", type=["log", "txt"])

    if uploaded is not None:
        text = uploaded.read().decode(errors="ignore")

        st.info(f"📄 Analyzing {len(text.splitlines())} log lines...")

        with st.spinner("🔍 Scanning for intrusions..."):
            alerts = analyze_intrusions(text)

        st.markdown("---")

        critical = sum(1 for a in alerts if a["severity"] == "CRITICAL")
        high = sum(1 for a in alerts if a["severity"] == "HIGH")
        medium = sum(1 for a in alerts if a["severity"] == "MEDIUM")

        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("Total Alerts", len(alerts))
        with col2:
            st.metric("🚨 Critical", critical)
        with col3:
            st.metric("🔴 High", high)
        with col4:
            st.metric("🟡 Medium", medium)

        st.markdown("---")

        if not alerts:
            st.success("✅ No intrusion attempts detected. System appears clean!")
            return

        if critical > 0:
            st.error("🚨 CRITICAL INTRUSION ACTIVITY DETECTED — IMMEDIATE ACTION REQUIRED!")
        elif high > 0:
            st.error("🔴 HIGH SEVERITY THREATS DETECTED — INVESTIGATE IMMEDIATELY!")
        elif medium > 0:
            st.warning("🟡 MEDIUM SEVERITY THREATS DETECTED — REVIEW RECOMMENDED!")

        st.markdown("---")

        st.subheader("🚨 Intrusion Alerts")
        for alert in alerts:
            st.markdown(f"""
            <div style='
                background: #120e08;
                border: 1px solid {alert["color"]};
                border-left: 4px solid {alert["color"]};
                border-radius: 8px;
                padding: 16px;
                margin-bottom: 12px;
            '>
                <div style='font-family: Share Tech Mono, monospace;
                            color: {alert["color"]};
                            font-size: 16px;
                            letter-spacing: 2px;'>
                    {alert["emoji"]} {alert["name"]}
                    <span style='float:right; font-size:12px;
                                 border: 1px solid {alert["color"]};
                                 padding: 2px 8px; border-radius: 4px;'>
                        {alert["severity"]}
                    </span>
                </div>
                <div style='font-family: Share Tech Mono, monospace;
                            color: #c8a882; font-size: 12px;
                            margin-top: 8px; letter-spacing: 1px;'>
                    ⚠ {alert["description"]}
                </div>
                <div style='font-family: Share Tech Mono, monospace;
                            color: #ff6a00; font-size: 12px;
                            margin-top: 6px;'>
                    📊 Occurrences: {alert["count"]}
                </div>
            </div>
            """, unsafe_allow_html=True)

            with st.expander(f"View sample log lines for {alert['name']}"):
                for line in alert["lines"]:
                    st.code(line)

        st.markdown("---")

        alert_df = pd.DataFrame([{
            "Threat": a["name"],
            "Count": a["count"],
            "Severity": a["severity"]
        } for a in alerts])

        st.subheader("📊 Threat Occurrences")
        bar_fig = px.bar(
            alert_df,
            x="Threat",
            y="Count",
            color="Severity",
            title="Intrusion Attempts by Type",
            color_discrete_map={
                "CRITICAL": "#ff0000",
                "HIGH": "#ff4444",
                "MEDIUM": "#ffaa00"
            }
        )
        bar_fig.update_layout(
            plot_bgcolor="#120e08",
            paper_bgcolor="#120e08",
            font_color="#ff6a00",
            title_font_color="#ff6a00",
            xaxis_tickangle=-45
        )
        st.plotly_chart(bar_fig, use_container_width=True)

        st.subheader("🥧 Severity Distribution")
        severity_counts = alert_df["Severity"].value_counts().reset_index()
        severity_counts.columns = ["Severity", "Count"]
        pie_fig = px.pie(
            severity_counts,
            names="Severity",
            values="Count",
            title="Alerts by Severity",
            color_discrete_map={
                "CRITICAL": "#ff0000",
                "HIGH": "#ff4444",
                "MEDIUM": "#ffaa00"
            }
        )
        pie_fig.update_layout(
            plot_bgcolor="#120e08",
            paper_bgcolor="#120e08",
            font_color="#ff6a00",
            title_font_color="#ff6a00"
        )
        st.plotly_chart(pie_fig, use_container_width=True)

        st.download_button(
            "📥 Download Alerts as CSV",
            data=alert_df.to_csv(index=False),
            file_name="intrusion_alerts.csv"
        )