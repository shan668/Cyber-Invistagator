import streamlit as st
import requests
from bs4 import BeautifulSoup
import pandas as pd
import plotly.express as px

def show_web_scraper():
    st.subheader("Web Scraper (Threat Intelligence)")

    url = st.text_input("Enter URL")

    if st.button("Scrape"):
        try:
            response = requests.get(url, timeout=10)
            soup = BeautifulSoup(response.text, "html.parser")

            # Title
            title = soup.title.string if soup.title else "No Title"
            st.write("### Page Title")
            st.write(title)

            st.markdown("---")

            # Links
            links = [a['href'] for a in soup.find_all('a', href=True)]
            st.write("### Links Found:", len(links))
            st.dataframe(pd.DataFrame(links[:20], columns=["Links"]), use_container_width=True)

            # Headings
            h1 = [tag.text.strip() for tag in soup.find_all("h1")]
            h2 = [tag.text.strip() for tag in soup.find_all("h2")]
            h3 = [tag.text.strip() for tag in soup.find_all("h3")]

            st.write("### H1 Headings")
            st.write(h1)
            st.write("### H2 Headings")
            st.write(h2)

            # Paragraphs
            paragraphs = [p.text for p in soup.find_all("p")]
            st.write("### Paragraph Preview")
            for para in paragraphs[:5]:
                st.write(para)

            st.markdown("---")

            # Bar chart — content breakdown
            st.subheader("📊 Page Content Breakdown")
            content_df = pd.DataFrame({
                "Element": ["Links", "H1 Headings", "H2 Headings", "H3 Headings", "Paragraphs"],
                "Count": [len(links), len(h1), len(h2), len(h3), len(paragraphs)]
            })
            bar_fig = px.bar(
                content_df,
                x="Element",
                y="Count",
                color="Element",
                title="Page Content Breakdown",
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

            # Pie chart — content distribution
            st.subheader("🥧 Content Distribution")
            pie_fig = px.pie(
                content_df,
                names="Element",
                values="Count",
                title="Content Distribution",
                color_discrete_sequence=["#ff6a00", "#ff4444", "#ffaa00", "#00cc66", "#4444ff"]
            )
            pie_fig.update_layout(
                plot_bgcolor="#120e08",
                paper_bgcolor="#120e08",
                font_color="#ff6a00",
                title_font_color="#ff6a00"
            )
            st.plotly_chart(pie_fig, use_container_width=True)

        except Exception as e:
            st.error(f"Error: {e}")