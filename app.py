
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Rosemary Research Explorer",
    page_icon="🌿",
    layout="wide"
)

# DOCKING DATA
docking_data = pd.DataFrame({
    "Compound": [
        "1,8-Cineole",
        "Camphor",
        "Borneol",
        "Verbenone",
        "Alpha-Terpineol",
        "Camphene",
        "Alpha-Pinene",
        "Linalool"
    ],
    "PubChem CID": [
        "2758", "2537", "64685", "29025",
        "17100", "Not provided", "Not provided", "Not provided"
    ],
    "Binding Energy (kcal/mol)": [
        -5.7, -6.1, -6.1, -6.0, -5.9, -5.4, -5.0, -5.0
    ],
    "Contact Residues": [
        31, 18, 30, 32, 37, 24, 28, 24
    ]
})

# TPC DATA
tpc_data = pd.DataFrame({
    "Sample": [
        "Distillation residue",
        "Extract",
        "Distillate"
    ],
    "Absorbance (OD)": [0.743, 0.291, 0.009]
})

# SIDEBAR
st.sidebar.title("🌿 Rosemary Explorer")
st.sidebar.caption("Biotechnology Research Dashboard")

page = st.sidebar.selectbox(
    "Navigate",
    [
        "Project Overview",
        "Distillation & Extraction",
        "DPPH Antioxidant Assay",
        "Total Phenolic Content",
        "Molecular Docking"
    ]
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

# DISTILLATION
elif page == "Distillation & Extraction":

    st.title("Distillation & Extraction")

    st.write("""
    Rosemary was processed to obtain different fractions
    for subsequent phytochemical evaluation.
    """)

    st.subheader("Fractions Obtained")

    c1, c2, c3 = st.columns(3)

    c1.info("**RESIDUE**\n\nMaterial remaining after processing.")
    c2.info("**EXTRACT**\n\nExtracted rosemary sample.")
    c3.info("**DISTILLATE**\n\nCollected aqueous distillate (hydrosol).")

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
    The DPPH assay evaluates the free-radical scavenging
    potential of rosemary samples.
    """)

    st.metric("Residue reading", "0.743")

    st.warning("""
    The reading 0.743 has not yet been confirmed as absorbance
    or percentage inhibition.

    Control absorbance and sample absorbance are required
    to calculate percentage inhibition.
    """)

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

    st.plotly_chart(fig, use_container_width=True)

    st.warning("""
    These are raw absorbance readings, not final phenolic
    concentrations. A gallic acid calibration curve and
    dilution factors are required for TPC calculation.
    """)

    st.download_button(
        "Download TPC Data",
        data=tpc_data.to_csv(index=False),
        file_name="rosemary_tpc_data.csv",
        mime="text/csv"
    )

# MOLECULAR DOCKING
elif page == "Molecular Docking":

    st.title("Molecular Docking Analysis")

    st.subheader("KEAP1 Protein Target")

    c1, c2, c3 = st.columns(3)

    c1.metric("Target Protein", "KEAP1")
    c2.metric("PDB Structure", "4IFJ")
    c3.metric("Docking Platform", "CB-Dock2")

    st.write("""
    Structure-based blind docking was performed using CB-Dock2
    to investigate the predicted binding of selected rosemary
    compounds against KEAP1.
    """)

    st.divider()
    st.subheader("Docking Results")

    st.dataframe(
        docking_data,
        use_container_width=True,
        hide_index=True
    )

    st.subheader("Binding Energy Comparison")

    sorted_data = docking_data.sort_values(
        "Binding Energy (kcal/mol)"
    )

    fig = px.bar(
        sorted_data,
        x="Compound",
        y="Binding Energy (kcal/mol)",
        color="Binding Energy (kcal/mol)",
        text="Binding Energy (kcal/mol)",
        title="Predicted Binding Energies of Rosemary Compounds"
    )

    fig.update_layout(
        xaxis_tickangle=-35,
        yaxis_title="Binding Energy (kcal/mol)",
        xaxis_title="Compound"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Contact Residue Comparison")

    fig2 = px.bar(
        docking_data.sort_values("Contact Residues", ascending=False),
        x="Compound",
        y="Contact Residues",
        title="Number of Reported Contact Residues",
        text="Contact Residues"
    )

    fig2.update_layout(xaxis_tickangle=-35)

    st.plotly_chart(fig2, use_container_width=True)

    st.subheader("Preliminary Interpretation")

    st.write("""
    Camphor and borneol showed the most negative predicted
    binding energies in the current dataset (-6.1 kcal/mol).

    Borneol had 30 reported contact residues, whereas camphor
    had 18. Alpha-terpineol showed the highest reported contact
    residue count, with 37.
    """)

    st.warning("""
    More negative predicted binding energies generally indicate
    more favourable predicted binding.

    Contact residue counts alone cannot establish binding strength.
    Docking predictions do not prove KEAP1 inhibition or Nrf2
    activation. Further interaction analysis and experimental
    validation are required.
    """)

    st.download_button(
        "Download Docking Results",
        data=docking_data.to_csv(index=False),
        file_name="rosemary_docking_results.csv",
        mime="text/csv"
    )

# FOOTER
st.divider()
st.caption("Rosemary Research Explorer | Biotechnology Research Project")
