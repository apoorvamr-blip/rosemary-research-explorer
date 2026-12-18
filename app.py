
import streamlit as st

st.set_page_config(
    page_title="Rosemary Research Explorer",
    page_icon="🌿",
    layout="wide"
)

# SIDEBAR
st.sidebar.title("🌿 Rosemary Explorer")
st.sidebar.caption("Biotechnology Research Dashboard")

page = st.sidebar.selectbox(
    "Navigate",
    ["Project Overview", "Distillation & Extraction"]
)

# PROJECT OVERVIEW
if page == "Project Overview":

    st.title("🌿 Rosemary Research Explorer")

    st.subheader(
        "Phytochemical Evaluation and Molecular Docking "
        "of Rosemary Compounds Against KEAP1"
    )

    st.write("""
    This research investigates the phytochemical properties
    of rosemary (Rosmarinus officinalis) through experimental
    analysis and computational molecular docking.

    The project combines extraction, antioxidant evaluation,
    total phenolic content analysis and molecular docking
    to investigate the potential interactions of rosemary
    compounds with the KEAP1 protein.
    """)

    st.divider()

    st.subheader("Research Highlights")

    col1, col2, col3 = st.columns(3)

    col1.metric("Docked Compounds", "8")
    col2.metric("TPC Samples", "3")
    col3.metric("Target Protein", "KEAP1")

    st.divider()

    st.subheader("Research Workflow")

    st.markdown("""
    1. Rosemary sample preparation
    2. Distillation and extraction
    3. DPPH antioxidant assay
    4. Total phenolic content analysis
    5. Molecular docking against KEAP1
    6. Integrated analysis of results
    """)

    st.info(
        "This dashboard presents experimental observations "
        "and computational findings from the rosemary study."
    )

# DISTILLATION AND EXTRACTION
elif page == "Distillation & Extraction":

    st.title("Distillation & Extraction")

    st.write("""
    Rosemary was processed to obtain different fractions
    for subsequent phytochemical evaluation.
    """)

    st.divider()

    st.subheader("Fractions Obtained")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.subheader("Residue")
        st.write(
            "Material remaining after the extraction or "
            "distillation process."
        )

    with col2:
        st.subheader("Extract")
        st.write(
            "Extracted rosemary sample used for "
            "phytochemical analysis."
        )

    with col3:
        st.subheader("Distillate")
        st.write(
            "Collected aqueous distillate (hydrosol) "
            "obtained during distillation."
        )

    st.divider()

    st.subheader("Purpose of Extraction")

    st.write("""
    The different rosemary fractions are evaluated to
    understand their phytochemical characteristics and
    potential antioxidant properties.
    """)

    st.warning(
        "Experimental conditions, extraction duration, "
        "temperature and sample quantities can be added "
        "once the final laboratory records are available."
    )

# FOOTER
st.divider()
st.caption("Rosemary Research Explorer | Biotechnology Research Project")
