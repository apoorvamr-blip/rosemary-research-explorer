
import streamlit as st

st.set_page_config(
    page_title="Rosemary Research Explorer",
    page_icon="🌿",
    layout="wide"
)

st.title("🌿 Rosemary Research Explorer")

st.success("Your Streamlit application is running!")

st.write("Welcome to our Biotechnology Research Dashboard.")

col1, col2, col3 = st.columns(3)

col1.metric("Docking compounds", "8")
col2.metric("TPC samples", "3")
col3.metric("Protein target", "KEAP1")

st.subheader("Application Status")
st.write("The dashboard is successfully rendering.")
