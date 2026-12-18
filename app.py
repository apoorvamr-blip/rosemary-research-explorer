
import streamlit as st
import pandas as pd
import plotly.express as px

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Rosemary Research Explorer",
    page_icon="🌿",
    layout="wide"
)

# ---------------- STYLING ----------------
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
.metric-card {
    background-color: white;
    padding: 18px;
    border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)

# ---------------- DATA ----------------

tpc_data = pd.DataFrame({
    "Sample": ["Distillation residue", "Extract", "Distillate"],
    "Absorbance (OD)": [0.743, 0.291, 0.009]
})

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
    "Contact Residues": [31, 18, 30, 32, 37, 24, 28, 24]
})

# ---------------- SIDEBAR ----------------

st.sidebar.title("🌿 Rosemary Explorer")
st.sidebar.caption("Biotechnology Research Dashboard")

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

st.sidebar.markdown("---")
st.sidebar.caption("Rosemary phytochemical and computational study")

# ---------------- PROJECT OVERVIEW ----------------

if page == "Project Overview":

    st.title("🌿 Rosemary Research Explorer")
    st.subheader(
        "Phytochemical Evaluation and Molecular Docking "
        "of Rosemary Compounds Against KEAP1"
    )

    st.markdown("""
    This research explores the phytochemical properties of rosemary
    (*Rosmarinus officinalis*) through experimental analysis and
    computational molecular docking.

    The study combines extraction, antioxidant evaluation,
    total phenolic content estimation, and molecular docking
    to investigate the potential interactions of rosemary
    phytochemicals with the KEAP1 protein.
    """)

    col1, col2, col3 = st.columns(3)

    col1.metric("Docked compounds", "8")
    col2.metric("TPC samples", "3")
    col3.metric("Target protein", "KEAP1")

    st.markdown("---")
    st.subheader("Research Workflow")

    st.markdown("""
    1. Rosemary sample preparation
    2. Distillation and extraction
    3. DPPH antioxidant assay
    4. Total phenolic content analysis
    5. Molecular docking against KEAP1
    6. Comparative interpretation of results
    """)

# ---------------- DISTILLATION ----------------

elif page == "Distillation & Extraction":

    st.title("Distillation & Extraction")

    st.write("""
    Rosemary was processed to obtain different fractions for
    subsequent phytochemical analysis.
    """)

    st.subheader("Fractions obtained")

    col1, col2, col3 = st.columns(3)

    col1.info("**Residue**\n\nMaterial remaining after processing.")
    col2.info("**Extract**\n\nExtracted rosemary sample.")
    col3.info("**Distillate**\n\nCollected aqueous distillate (hydrosol).")

    st.subheader("Analytical objective")

    st.write("""
    The different fractions can be compared to investigate
    their phytochemical characteristics and antioxidant potential.
    """)

    st.warning(
        "Add your actual distillation conditions, sample quantities "
        "and extraction details when available."
    )

# ---------------- DPPH ----------------

elif page == "DPPH Antioxidant Assay":

    st.title("DPPH Antioxidant Assay")

    st.write("""
    The DPPH assay is used to evaluate the free-radical scavenging
    potential of a sample. A reduction in DPPH absorbance indicates
    radical scavenging activity.
    """)

    st.subheader("Available observation")

    st.metric("Residue reading", "0.743")

    st.warning("""
    The value 0.743 has not yet been classified as absorbance
    or percentage inhibition. Therefore, antioxidant activity
    cannot be calculated or interpreted from this value alone.

    Control absorbance and sample absorbance are required if
    percentage inhibition is to be calculated.
    """)

    st.latex(
        r"\\%\\text{ Inhibition} = "
        r"\\frac{A_{control}-A_{sample}}{A_{control}}"
        r"\\times 100"
    )

# ---------------- TPC ----------------

elif page == "Total Phenolic Content":

    st.title("Total Phenolic Content (TPC)")

    st.write("""
    Total phenolic content is commonly estimated using the
    Folin-Ciocalteu method. The readings below are the currently
    available absorbance observations.
    """)

    st.dataframe(tpc_data, use_container_width=True)

    fig = px.bar(
        tpc_data,
        x="Sample",
        y="Absorbance (OD)",
        color="Sample",
        title="TPC Assay: Absorbance Comparison",
        text="Absorbance (OD)"
    )

    fig.update_layout(showlegend=False)
    st.plotly_chart(fig, use_container_width=True)

    st.warning("""
    These are absorbance readings, not calculated phenolic
    concentrations. A gallic acid calibration curve and the
    relevant dilution factors are needed to report TPC as
    mg GAE/g or another appropriate unit.
    """)

    st.download_button(
        "Download TPC Data",
        data=tpc_data.to_csv(index=False),
        file_name="rosemary_tpc_data.csv",
        mime="text/csv"
    )

# ---------------- MOLECULAR DOCKING ----------------

elif page == "Molecular Docking":

    st.title("Molecular Docking Analysis")

    st.write("""
    Structure-based molecular docking was performed to investigate
    the predicted binding of selected rosemary compounds with KEAP1.
    """)

    col1, col2, col3 = st.columns(3)

    col1.metric("Target protein", "KEAP1")
    col2.metric("PDB ID", "4IFJ")
    col3.metric("Docking platform", "CB-Dock2")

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
        color="Binding Energy (kcal/mol)",
        title="Predicted Binding Energy of Rosemary Compounds",
        text="Binding Energy (kcal/mol)"
    )

    fig.update_layout(xaxis_tickangle=-35)
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Preliminary Interpretation")

    best = docking_data.loc[
        docking_data["Binding Energy (kcal/mol)"].idxmin()
    ]

    st.success(
        f"{best['Compound']} showed the most negative predicted "
        f"binding energy in this dataset: "
        f"{best['Binding Energy (kcal/mol)']} kcal/mol."
    )

    st.info("""
    More negative predicted binding energies generally indicate
    more favourable predicted binding. Small differences should
    not be overinterpreted.

    Contact residue counts describe the reported contacts and
    do not independently establish binding strength.
    """)

    st.warning("""
    Docking is computational evidence only. It does not establish
    KEAP1 inhibition, Nrf2 activation, or biological antioxidant
    activity. Further interaction analysis and experimental
    validation are required.
    """)

    st.download_button(
        "Download Docking Results",
        data=docking_data.to_csv(index=False),
        file_name="rosemary_docking_results.csv",
        mime="text/csv"
    )

# ---------------- INTEGRATED RESULTS ----------------

elif page == "Integrated Results":

    st.title("Integrated Results")

    st.subheader("Experimental Analysis")

    st.write("""
    The TPC absorbance observations show differences among
    the rosemary fractions. The distillation residue has the
    highest recorded absorbance, followed by the extract and
    distillate.
    """)

    st.dataframe(tpc_data, use_container_width=True)

    st.markdown("---")

    st.subheader("Computational Analysis")

    st.write("""
    Eight rosemary compounds have available docking results
    against the KEAP1 target protein. Camphor and borneol
    show the most negative predicted binding energies in
    the current dataset.
    """)

    st.dataframe(
        docking_data.sort_values("Binding Energy (kcal/mol)"),
        use_container_width=True,
        hide_index=True
    )

    st.markdown("---")

    st.subheader("Overall Research Interpretation")

    st.write("""
    The experimental and computational components provide
    complementary preliminary information about rosemary.

    Further work, including calibration-based TPC calculations,
    complete DPPH analysis, detailed protein-ligand interaction
    studies, and experimental validation, is necessary before
    drawing biological conclusions.
    """)

# ---------------- FOOTER ----------------

st.markdown("---")
st.caption(
    "Rosemary Research Explorer | Biotechnology Research Project"
)
