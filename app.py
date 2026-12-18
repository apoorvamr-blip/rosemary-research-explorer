
import streamlit as st

st.set_page_config(
    page_title="Rosemary Research Explorer",
    page_icon="🌿",
    layout="wide"
)

st.title("🌿 Rosemary Research Explorer")

st.write("Testing the main page.")

st.success("The main page is rendering successfully!")

st.subheader("Test readings")

col1, col2, col3 = st.columns(3)

col1.metric("TPC Residue", "0.743")
col2.metric("TPC Extract", "0.291")
col3.metric("TPC Distillate", "0.009")

st.write("If you can see these readings, Streamlit is working.")
