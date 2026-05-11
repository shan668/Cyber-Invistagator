import streamlit as st
import re
import pandas as pd
import plotly.express as px
from scapy.all import rdpcap
from collections import Counter
def detect_sql_injection(text):
    patterns = [
        r"or\s+1=1", r"union\s+select", r"drop\s+table",
        r"insert\s+into", r"select\s+\*", r"' OR '1'='1"
    ]
    found = []
    for p in patterns:
        found.extend(re.findall(p, text, re.IGNORECASE))
    return list(set(found))

def detect_malicious_payload(text):
    patterns = [
        r"<script>", r"javascript:", r"cmd\.exe",
        r"/bin/sh", r"powershell", r"wget\s+http",
        r"curl\s+http", r"nc\s+-e"
    ]
    found = []
    for p in patterns:
        found.extend(re.findall(p, text, re.IGNORECASE))
    return list(set(found))

def basic_packet_stats(packet_text):
    lines = [line for line in packet_text.splitlines() if line.strip()]
    return {
        "total_lines": len(lines),
        "total_chars": len(packet_text)
    }

def read_pcap_file(uploaded_file):
    packets = scapy.all.rdpcap(uploaded_file)
    packet_summaries = []
    payload_text_parts = []
    protocols = []

    for pkt in packets[:200]:
        summary = pkt.summary()
        packet_summaries.append(summary)

        # Detect protocol
        if "TCP" in summary:
            protocols.append("TCP")
        elif "UDP" in summary:
            protocols.append("UDP")
        elif "ICMP" in summary:
            protocols.append("ICMP")
        elif "ARP" in summary:
            protocols.append("ARP")
        else:
            protocols.append("Other")

        if pkt.haslayer("Raw"):
            try:
                raw_bytes = bytes(pkt["Raw"].load)
                payload_text_parts.append(raw_bytes.decode(errors="ignore"))
            except Exception:
                pass

    combined_text = "\n".join(packet_summaries + payload_text_parts)

    return {
        "packet_count": len(packets),
        "preview": packet_summaries[:50],
        "text_for_detection": combined_text,
        "protocols": protocols
    }

def show_packet_analyzer():
    st.subheader("Packet Analyzer")

    packet_input = st.text_area("Paste packet data", height=220)
    uploaded_packet = st.file_uploader(
        "Upload packet file (.txt, .log, .pcap, .pcapng)",
        type=["txt", "log", "pcap", "pcapng"]
    )

    packet_text = ""
    pcap_info = None

    if uploaded_packet is not None:
        if uploaded_packet.name.lower().endswith((".pcap", ".pcapng")):
            try:
                pcap_info = read_pcap_file(uploaded_packet)
                packet_text = pcap_info["text_for_detection"]
            except Exception as e:
                st.error(f"Error reading PCAP file: {e}")
        else:
            packet_text = uploaded_packet.read().decode(errors="ignore")
    elif packet_input.strip():
        packet_text = packet_input

    if st.button("Analyze Packet"):
        if not packet_text.strip():
            st.warning("Please paste packet data or upload a file.")
            return

        stats = basic_packet_stats(packet_text)
        sql_findings = detect_sql_injection(packet_text)
        payload_findings = detect_malicious_payload(packet_text)

        # Metrics
        col1, col2 = st.columns(2)
        with col1:
            st.metric("Total Lines", stats["total_lines"])
        with col2:
            st.metric("Total Characters", stats["total_chars"])

        # PCAP section
        if pcap_info:
            st.subheader("PCAP Summary")
            st.info(f"Total packets loaded: {pcap_info['packet_count']}")

            if pcap_info["preview"]:
                st.dataframe(
                    pd.DataFrame(pcap_info["preview"], columns=["Packet Preview"]),
                    use_container_width=True
                )

            # Pie chart — protocol distribution
            st.subheader("🥧 Protocol Distribution")
            proto_counts = Counter(pcap_info["protocols"])
            proto_df = pd.DataFrame({
                "Protocol": list(proto_counts.keys()),
                "Count": list(proto_counts.values())
            })
            pie_fig = px.pie(
                proto_df,
                names="Protocol",
                values="Count",
                title="Protocol Distribution",
                color_discrete_sequence=["#ff6a00", "#ff4444", "#ffaa00", "#00cc66", "#4444ff"]
            )
            pie_fig.update_layout(
                plot_bgcolor="#120e08",
                paper_bgcolor="#120e08",
                font_color="#ff6a00",
                title_font_color="#ff6a00"
            )
            st.plotly_chart(pie_fig, use_container_width=True)

            # Bar chart — packet count
            st.subheader("📊 Protocol Breakdown")
            bar_fig = px.bar(
                proto_df,
                x="Protocol",
                y="Count",
                color="Protocol",
                title="Packets per Protocol",
                color_discrete_sequence=["#ff6a00", "#ff4444", "#ffaa00", "#00cc66", "#4444ff"]
            )
            bar_fig.update_layout(
                plot_bgcolor="#120e08",
                paper_bgcolor="#120e08",
                font_color="#ff6a00",
                title_font_color="#ff6a00",
                showlegend=False
            )
            st.plotly_chart(bar_fig, use_container_width=True)

        # SQL Injection
        st.subheader("SQL Injection Detection")
        if sql_findings:
            st.error("Possible SQL injection patterns detected.")
            st.write(sql_findings)
        else:
            st.success("No SQL injection patterns detected.")

        # Malicious Payload
        st.subheader("Malicious Payload Detection")
        if payload_findings:
            st.error("Possible malicious payload indicators detected.")

            # Bar chart — threat types
            st.subheader("📊 Threat Indicators Found")
            threat_df = pd.DataFrame({
                "Threat": payload_findings,
                "Count": [1] * len(payload_findings)
            })
            threat_fig = px.bar(
                threat_df,
                x="Threat",
                y="Count",
                color="Threat",
                title="Malicious Payload Indicators",
                color_discrete_sequence=px.colors.sequential.Reds_r
            )
            threat_fig.update_layout(
                plot_bgcolor="#120e08",
                paper_bgcolor="#120e08",
                font_color="#ff6a00",
                title_font_color="#ff6a00",
                showlegend=False
            )
            st.plotly_chart(threat_fig, use_container_width=True)
        else:
            st.success("No malicious payload indicators detected.")