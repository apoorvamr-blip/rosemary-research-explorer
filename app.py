
import streamlit as st
import pandas as pd
import plotly.express as px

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
    [
        "Project Overview",
        "Distillation & Extraction",
        "DPPH Antioxidant Assay",
        "Total Phenolic Content"
    ]
)

# TPC DATA
tpc_data = pd.DataFrame({
    "Sample": ["Distillation residue", "Extract", "Distillate"],
    "Absorbance (OD)": [0.743, 0.291, 0.009]
})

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

    c1, c2, c3 = st.columns(3)
    c1.metric("Docked Compounds", "8")
    c2.metric("TPC Samples", "3")
    c3.metric("Target Protein", "KEAP1")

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

# DISTILLATION
elif page == "Distillation & Extraction":

    st.title("Distillation & Extraction")

    st.write("""
    Rosemary was processed to obtain different fractions
    for subsequent phytochemical evaluation.
    """)

    st.divider()
    st.subheader("Fractions Obtained")

    c1, c2, c3 = st.columns(3)

    c1.info("**RESIDUE**\n\nMaterial remaining after processing.")
    c2.info("**EXTRACT**\n\nExtracted rosemary sample.")
    c3.info("**DISTILLATE**\n\nCollected aqueous distillate (hydrosol).")

    st.divider()
    st.subheader("Purpose of Extraction")

    st.write("""
    The different rosemary fractions are evaluated to
    understand their phytochemical characteristics and
    potential antioxidant properties.
    """)

# DPPH
elif page == "DPPH Antioxidant Assay":

    st.title("DPPH Antioxidant Assay")

    st.write("""
    The DPPH assay is used to evaluate the free-radical
    scavenging potential of rosemary samples.
    """)

    st.subheader("Available Experimental Observation")

    st.metric("Residue reading", "0.743")

    st.warning("""
    The reading 0.743 has not yet been confirmed as absorbance
    or percentage inhibition.

    Control absorbance and sample absorbance are required
    to calculate percentage inhibition.
    """)

    st.subheader("Calculation Principle")

    st.write(
        "Percentage inhibition = "
        "((Control absorbance - Sample absorbance) / "
        "Control absorbance) × 100"
    )

# TPC
elif page == "Total Phenolic Content":

    st.title("Total Phenolic Content (TPC)")

    st.write("""
    Total phenolic content is commonly determined using
    the Folin-Ciocalteu method.
    """)

    st.subheader("Experimental Readings")

    st.dataframe(
        tpc_data,
        use_container_width=True,
        hide_index=True
    )

    fig = px.bar(
        tpc_data,
        x="Sample",
        y="Absorbance (OD)",
        title="Absorbance Comparison of Rosemary Fractions",
        text="Absorbance (OD)"
    )

    fig.update_layout(
        showlegend=False,
        yaxis_title="Absorbance (OD)",
        xaxis_title="Sample"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.warning("""
    These are raw absorbance readings, not final phenolic
    concentrations.

    A gallic acid calibration curve and dilution factors
    are required to calculate total phenolic content,
    generally expressed as mg GAE/g.
    """)

    st.download_button(
        "Download TPC Data",
        data=tpc_data.to_csv(index=False),
        file_name="rosemary_tpc_data.csv",
        mime="text/csv"
    )

# FOOTER
st.divider()
st.caption("Rosemary Research Explorer | Biotechnology Research Project")
