# ── Imports ───────────────────────────────────────────────────────────────────
import pandas as pd
import streamlit as st

# ── Setup ─────────────────────────────────────────────────────────────────────
# Use README.md to generate the content
with open("README.md", encoding="utf-8") as f:
    md = f.read()
with open("Attrition Analysis.pbix", "rb") as f:
    pbix = f.read()

st.set_page_config(
    page_title="Attrition Analysis",
    page_icon="social-care.png",
    layout="wide",
)

# ── Header ────────────────────────────────────────────────────────────────────
col1, col2 = st.columns((0.06, 0.94), vertical_alignment="center")
col1.image("social-care.png", width=64)
col2.title("Attrition Analysis")
st.write("")

# ── Helpers ───────────────────────────────────────────────────────────────────
@st.fragment
def show_dataset():
    st.dataframe(pd.read_csv("HR_Analytics.csv"), hide_index=True)

# Button to download the dashboard
@st.fragment
def download_dashboard():
    st.download_button(
        "Download dashboard",
        pbix,
        file_name="Attrition Analysis.pbix",
        icon=":material/download:",
    )

# ── Entry point ───────────────────────────────────────────────────────────────
# Add 2 tabs: Overview, Dashboard
overview, dashboard = st.tabs([':material/description: Overview', ':material/space_dashboard: Dashboard'])
dashboard.image("attrition-preview.png")

with overview:
    # Project overview, Objective
    content_start = md.find("## Project")
    methodology_start = md.find("## Methodology")
    
    if content_start != -1 and methodology_start != -1:
        st.markdown(md[content_start : methodology_start])
    elif content_start != -1: # fallback
        st.markdown(md[content_start:])
    else:
        st.markdown(md)

    # Expander to show the dataset
    with st.expander("See the dataset", icon=":material/table:"):
        st.caption("The dataset contains demographic, occupational, and compensation details for attrition analysis.")
        show_dataset()

    # Methodology, Key Takeaways, Conclusion
    if methodology_start != -1:
        st.markdown(md[methodology_start:])
    st.divider()
    download_dashboard()
