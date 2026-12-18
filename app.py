
import streamlit as st
import pandas as pd
import plotly.express as px

# PAGE CONFIG
st.set_page_config(
    page_title="Rosemary Research Explorer",
    page_icon="🌿",
    layout="wide"
)

# STYLING
st.markdown("""
<style>
.stApp {
    background-color: #F7F8F1;
}
h1, h2, h3 {
    color: #285943;
}
[data-testid="stSidebar"] {
    background-color: #E8EFE3;
}
</style>
""", unsafe_allow_html=True)

# DATA
tpc_data = pd.DataFrame({
    "Sample": ["Distillation residue", "Extract", "Distillate"],
    "Absorbance (OD)": [0.743, 0.291, 0.009]
})

docking_data = pd.DataFrame({
    "Compound": [
        "1,8-Cineole", "Camphor", "Borneol",
        "Verbenone", "Alpha-Terpineol", "Camphene",
        "Alpha-Pinene", "Linalool"
    ],
    "PubChem CID": [
        "2758", "2537", "64685", "29025",
        "17100", "Not provided", "Not provided", "Not provided"
    ],
    "Binding Energy (kcal/mol)": [
        -5.7, -6.1, -6.1, -6.0, -5.9, -5.4, -5.0, -5.0
    ],
    "Contact Residues": [31, 18, 30, 32, 37, 24, 28, 24]
})

# SIDEBAR
st.sidebar.title("🌿 Rosemary Explorer")
st.sidebar.write("Biotechnology Research Dashboard")

page = st.sidebar.selectbox(
    "Navigate",
    [
        "Project Overview",
        "Distillation & Extraction",
        "DPPH Antioxidant Assay",
        "Total Phenolic Content",
        "Molecular Docking",
        "Integrated Results"
    ]
)

# PAGE 1: OVERVIEW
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

    The study includes extraction, antioxidant evaluation,
    total phenolic content analysis and molecular docking
    against the KEAP1 protein.
    """)

    c1, c2, c3 = st.columns(3)

    c1.metric("Docked compounds", "8")
    c2.metric("TPC samples", "3")
    c3.metric("Target protein", "KEAP1")

    st.divider()

    st.subheader("Research Workflow")

    st.markdown("""
    1. Rosemary sample preparation
    2. Distillation and extraction
    3. DPPH antioxidant assay
    4. Total phenolic content analysis
    5. Molecular docking against KEAP1
    6. Comparative interpretation
    """)

# PAGE 2: DISTILLATION
elif page == "Distillation & Extraction":

    st.title("Distillation & Extraction")

    st.write("""
    Rosemary was processed to obtain different fractions
    for subsequent phytochemical analysis.
    """)

    c1, c2, c3 = st.columns(3)

    c1.info("RESIDUE\n\nMaterial remaining after processing.")
    c2.info("EXTRACT\n\nExtracted rosemary sample.")
    c3.info("DISTILLATE\n\nCollected aqueous distillate (hydrosol).")

    st.subheader("Analytical Objective")

    st.write("""
    The different fractions are compared to investigate
    their phytochemical characteristics and antioxidant potential.
    """)

    st.warning(
        "Add actual distillation conditions, sample quantities "
        "and extraction details when available."
    )

# PAGE 3: DPPH
elif page == "DPPH Antioxidant Assay":

    st.title("DPPH Antioxidant Assay")

    st.write("""
    The DPPH assay evaluates the free-radical scavenging
    potential of a sample. A decrease in DPPH absorbance
    indicates radical scavenging activity.
    """)

    st.metric("Residue reading", "0.743")

    st.warning("""
    The value 0.743 has not yet been confirmed as absorbance
    or percentage inhibition.

    Control absorbance and sample absorbance are required
    to calculate percentage inhibition.
    """)

    st.write(
        "Percentage inhibition = "
        "((Control absorbance - Sample absorbance) / "
        "Control absorbance) × 100"
    )

# PAGE 4: TPC
elif page == "Total Phenolic Content":

    st.title("Total Phenolic Content (TPC)")

    st.write("""
    Total phenolic content is commonly estimated using
    the Folin-Ciocalteu method.
    """)

    st.dataframe(tpc_data, use_container_width=True)

    fig = px.bar(
        tpc_data,
        x="Sample",
        y="Absorbance (OD)",
        title="TPC Assay: Absorbance Comparison",
        text="Absorbance (OD)"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.warning("""
    These values are absorbance readings, not calculated
    phenolic concentrations. A gallic acid calibration curve
    and dilution factors are required to calculate TPC.
    """)

    st.download_button(
        label="Download TPC Data",
        data=tpc_data.to_csv(index=False),
        file_name="rosemary_tpc_data.csv",
        mime="text/csv"
    )

# PAGE 5: MOLECULAR DOCKING
elif page == "Molecular Docking":

    st.title("Molecular Docking Analysis")

    st.write("""
    Structure-based molecular docking was performed to
    investigate predicted interactions between selected
    rosemary compounds and the KEAP1 protein.
    """)

    c1, c2, c3 = st.columns(3)

    c1.metric("Target", "KEAP1")
    c2.metric("PDB ID", "4IFJ")
    c3.metric("Platform", "CB-Dock2")

    st.subheader("Docking Results")

    st.dataframe(
        docking_data,
        use_container_width=True,
        hide_index=True
    )

    fig = px.bar(
        docking_data.sort_values("Binding Energy (kcal/mol)"),
        x="Compound",
        y="Binding Energy (kcal/mol)",
        title="Predicted Binding Energy",
        text="Binding Energy (kcal/mol)"
    )

    fig.update_layout(xaxis_tickangle=-35)

    st.plotly_chart(fig, use_container_width=True)

    best = docking_data.loc[
        docking_data["Binding Energy (kcal/mol)"].idxmin()
    ]

    st.success(
        f"{best['Compound']} has the most negative predicted "
        f"binding energy: "
        f"{best['Binding Energy (kcal/mol)']} kcal/mol."
    )

    st.info("""
    More negative predicted binding energies generally indicate
    more favourable predicted binding.

    Contact residue counts alone do not establish binding strength.
    Docking does not prove KEAP1 inhibition or Nrf2 activation.
    Experimental validation is required.
    """)

    st.download_button(
        label="Download Docking Results",
        data=docking_data.to_csv(index=False),
        file_name="rosemary_docking_results.csv",
        mime="text/csv"
    )

# PAGE 6: INTEGRATED RESULTS
elif page == "Integrated Results":

    st.title("Integrated Results")

    st.subheader("Experimental Analysis")

    st.write("""
    The available TPC absorbance readings differ among
    the rosemary fractions. The residue has the highest
    recorded absorbance, followed by the extract and distillate.
    """)

    st.dataframe(tpc_data, use_container_width=True)

    st.divider()

    st.subheader("Computational Analysis")

    st.write("""
    Eight compounds have available docking results against KEAP1.
    Camphor and borneol show the most negative predicted
    binding energies in the current dataset.
    """)

    st.dataframe(
        docking_data.sort_values("Binding Energy (kcal/mol)"),
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    st.subheader("Overall Interpretation")

    st.write("""
    Experimental and computational analyses provide
    complementary preliminary information about rosemary.

    Further work involving calibration-based TPC calculations,
    complete DPPH analysis, detailed protein-ligand interaction
    studies and experimental validation is required.
    """)

# FOOTER
st.divider()

st.caption(
    "Rosemary Research Explorer | Biotechnology Research Project"
)
