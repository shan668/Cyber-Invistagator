import streamlit as st
import socket
import pandas as pd
import re
import threading
import plotly.express as px

COMMON_PORTS = {
    21: "FTP", 22: "SSH", 23: "Telnet", 25: "SMTP",
    53: "DNS", 80: "HTTP", 110: "POP3", 135: "RPC",
    139: "NetBIOS", 143: "IMAP", 443: "HTTPS", 445: "SMB",
    3306: "MySQL", 3389: "RDP", 5432: "PostgreSQL",
    5900: "VNC", 6379: "Redis", 8080: "HTTP-Alt",
    8443: "HTTPS-Alt", 8501: "Streamlit", 9929: "Nmap-Test",
    27017: "MongoDB",
}

def validate_ipv4(ip):
    pattern = r"^(25[0-5]|2[0-4]\d|1\d\d|[1-9]?\d)(\.(25[0-5]|2[0-4]\d|1\d\d|[1-9]?\d)){3}$"
    return re.match(pattern, ip) is not None

def scan_ports(ip, start_port, end_port):
    open_ports = []
    threads = []
    lock = threading.Lock()

    def check_port(port):
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(0.5)
            result = sock.connect_ex((ip, port))
            if result == 0:
                service = COMMON_PORTS.get(port, "Unknown")
                with lock:
                    open_ports.append({
                        "Port": port,
                        "Service": service,
                        "Status": "Open"
                    })
            sock.close()
        except:
            pass

    for port in range(start_port, end_port + 1):
        t = threading.Thread(target=check_port, args=(port,))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

    return sorted(open_ports, key=lambda x: x["Port"])

def show_port_scanner():
    st.subheader("Port Scanner")

    ip = st.text_input("Target IP")
    start_port = st.number_input("Start Port", 1, 65535, 1)
    end_port = st.number_input("End Port", 1, 65535, 100)

    if st.button("Start Scan"):
        if not validate_ipv4(ip):
            st.error("Invalid IP address")
            return

        with st.spinner("Scanning..."):
            results = scan_ports(ip, start_port, end_port)

        if results:
            st.success(f"{len(results)} open port(s) found")
            df = pd.DataFrame(results)
            st.dataframe(df, use_container_width=True)

            st.markdown("---")

            # Bar chart — open ports by service
            st.subheader("📊 Open Ports by Service")
            service_counts = df["Service"].value_counts().reset_index()
            service_counts.columns = ["Service", "Count"]
            bar_fig = px.bar(
                service_counts,
                x="Service",
                y="Count",
                color="Service",
                title="Open Ports by Service",
                color_discrete_sequence=px.colors.sequential.Oranges_r
            )
            bar_fig.update_layout(
                plot_bgcolor="#120e08",
                paper_bgcolor="#120e08",
                font_color="#ff6a00",
                title_font_color="#ff6a00",
                showlegend=False
            )
            st.plotly_chart(bar_fig, use_container_width=True)

            # Pie chart — known vs unknown services
            st.subheader("🥧 Known vs Unknown Services")
            known = df[df["Service"] != "Unknown"].shape[0]
            unknown = df[df["Service"] == "Unknown"].shape[0]
            pie_df = pd.DataFrame({
                "Type": ["Known Services", "Unknown Services"],
                "Count": [known, unknown]
            })
            pie_fig = px.pie(
                pie_df,
                names="Type",
                values="Count",
                title="Known vs Unknown Services",
                color_discrete_sequence=["#ff6a00", "#ff4444"]
            )
            pie_fig.update_layout(
                plot_bgcolor="#120e08",
                paper_bgcolor="#120e08",
                font_color="#ff6a00",
                title_font_color="#ff6a00"
            )
            st.plotly_chart(pie_fig, use_container_width=True)

        else:
            st.warning("No open ports found")