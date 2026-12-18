
import streamlit as st

st.set_page_config(
    page_title="Rosemary Research Explorer",
    page_icon="🌿",
    layout="wide"
)

st.sidebar.title("🌿 Rosemary Explorer")
st.sidebar.success("Sidebar is working!")

st.title("Rosemary Research Explorer")

st.subheader("Main Dashboard Test")

st.write("If you can see this text, the main page is rendering.")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Compounds", 8)

with col2:
    st.metric("TPC Samples", 3)

with col3:
    st.metric("Target Protein", "KEAP1")

st.divider()

st.success("Main dashboard is working!")

st.write("We can now rebuild the research dashboard section by section.")
