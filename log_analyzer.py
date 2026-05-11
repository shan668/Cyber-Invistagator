import streamlit as st
import re
import pandas as pd
from collections import Counter
import plotly.express as px

def extract_ips(text):
    return re.findall(r"\b(?:\d{1,3}\.){3}\d{1,3}\b", text)

def count_failed_logins(text):
    patterns = [
        r"failed password", r"authentication failed",
        r"login failed", r"invalid user", r"access denied"
    ]
    count = 0
    for line in text.splitlines():
        if any(re.search(p, line, re.IGNORECASE) for p in patterns):
            count += 1
    return count

def detect_bruteforce(text, threshold=5):
    suspicious = {}
    for line in text.splitlines():
        if re.search(r"failed password|authentication failed|login failed|invalid user", line, re.IGNORECASE):
            ips = re.findall(r"\b(?:\d{1,3}\.){3}\d{1,3}\b", line)
            for ip in ips:
                suspicious[ip] = suspicious.get(ip, 0) + 1
    return {ip: count for ip, count in suspicious.items() if count >= threshold}

def suspicious_ip_alerts(text):
    ips = extract_ips(text)
    ip_counts = Counter(ips)
    alerts = []
    for ip, count in ip_counts.items():
        if count >= 10:
            alerts.append({"IP Address": ip, "Reason": "High frequency activity", "Count": count})
    return alerts

def show_log_analyzer():
    st.subheader("Log Analyzer")
    uploaded = st.file_uploader("Upload log file", type=["log", "txt"])

    if uploaded is not None:
        text = uploaded.read().decode(errors="ignore")

        threshold = st.slider("Brute Force Detection Threshold", min_value=3, max_value=20, value=5)

        ips = extract_ips(text)
        failed = count_failed_logins(text)
        top_ips = Counter(ips).most_common(10)
        brute_force_data = detect_bruteforce(text, threshold)
        suspicious_alerts = suspicious_ip_alerts(text)

        # Metrics
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Total IP Hits", len(ips))
        with col2:
            st.metric("Unique IPs", len(set(ips)))
        with col3:
            st.metric("Failed Logins", failed)

        st.markdown("---")

        # Top IPs table
        st.subheader("Top IP Addresses")
        if top_ips:
            top_df = pd.DataFrame(top_ips, columns=["IP Address", "Count"])
            st.dataframe(top_df, use_container_width=True)

            # Bar chart — top IPs
            st.subheader("📊 Top IP Activity")
            bar_fig = px.bar(
                top_df,
                x="IP Address",
                y="Count",
                color="Count",
                title="Top 10 Most Active IPs",
                color_continuous_scale="Oranges"
            )
            bar_fig.update_layout(
                plot_bgcolor="#120e08",
                paper_bgcolor="#120e08",
                font_color="#ff6a00",
                title_font_color="#ff6a00"
            )
            st.plotly_chart(bar_fig, use_container_width=True)

            # Pie chart — top 5 IPs share
            st.subheader("🥧 Top 5 IPs Traffic Share")
            top5_df = pd.DataFrame(top_ips[:5], columns=["IP Address", "Count"])
            pie_fig = px.pie(
                top5_df,
                names="IP Address",
                values="Count",
                title="Top 5 IPs Traffic Share",
                color_discrete_sequence=px.colors.sequential.Oranges_r
            )
            pie_fig.update_layout(
                plot_bgcolor="#120e08",
                paper_bgcolor="#120e08",
                font_color="#ff6a00",
                title_font_color="#ff6a00"
            )
            st.plotly_chart(pie_fig, use_container_width=True)

        else:
            st.info("No IP addresses found.")

        # Brute force
        st.subheader("Brute Force Attack Detection")
        if brute_force_data:
            brute_df = pd.DataFrame(
                [{"IP Address": ip, "Failed Attempts": count} for ip, count in brute_force_data.items()]
            )
            st.error("Possible brute force activity detected.")
            st.dataframe(brute_df, use_container_width=True)

            # Bar chart — brute force attempts
            st.subheader("📊 Brute Force Attempts per IP")
            bf_fig = px.bar(
                brute_df,
                x="IP Address",
                y="Failed Attempts",
                color="Failed Attempts",
                title="Brute Force Attempts per IP",
                color_continuous_scale="Reds"
            )
            bf_fig.update_layout(
                plot_bgcolor="#120e08",
                paper_bgcolor="#120e08",
                font_color="#ff6a00",
                title_font_color="#ff6a00"
            )
            st.plotly_chart(bf_fig, use_container_width=True)
        else:
            st.success("No brute force attack pattern detected.")

        # Suspicious IPs
        st.subheader("Suspicious IP Alerts")
        if suspicious_alerts:
            alert_df = pd.DataFrame(suspicious_alerts)
            st.warning("Suspicious IP activity detected.")
            st.dataframe(alert_df, use_container_width=True)

            # Pie chart — suspicious IP activity
            st.subheader("🥧 Suspicious IP Activity Share")
            sus_fig = px.pie(
                alert_df,
                names="IP Address",
                values="Count",
                title="Suspicious IP Activity Share",
                color_discrete_sequence=["#ff6a00", "#ff4444", "#ffaa00"]
            )
            sus_fig.update_layout(
                plot_bgcolor="#120e08",
                paper_bgcolor="#120e08",
                font_color="#ff6a00",
                title_font_color="#ff6a00"
            )
            st.plotly_chart(sus_fig, use_container_width=True)
        else:
            st.success("No suspicious IP alerts found.")

        # Suspicious lines
        st.subheader("Suspicious Log Lines")
        suspicious_keywords = ["failed", "denied", "attack", "unauthorized", "malware", "blocked"]
        suspicious_lines = [
            line for line in text.splitlines()
            if any(keyword in line.lower() for keyword in suspicious_keywords)
        ]
        if suspicious_lines:
            for line in suspicious_lines[:20]:
                st.code(line)
        else:
            st.info("No suspicious log lines found.")

        # Download button
        if top_ips:
            st.download_button(
                "📥 Download Results as CSV",
                data=pd.DataFrame(top_ips, columns=["IP Address", "Count"]).to_csv(index=False),
                file_name="log_analysis.csv"
            )