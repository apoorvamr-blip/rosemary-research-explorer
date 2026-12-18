
import streamlit as st
import pandas as pd
import plotly.express as px

# PAGE CONFIGURATION
st.set_page_config(
    page_title="Rosemary Research Explorer",
    page_icon="🌿",
    layout="wide"
)

# THEME
st.markdown("""
<style>
.stApp {
    background-color: #F7F8F2;
}
h1, h2, h3 {
    color: #244B35;
}
section[data-testid="stSidebar"] {
    background-color: #E8EFE5;
}
div[data-testid="stMetric"] {
    background-color: #E8EFE5;
    padding: 15px;
    border-radius: 10px;
}
</style>
""", unsafe_allow_html=True)

# DATA
tpc_data = pd.DataFrame({
    "Sample": ["Distillation Residue", "Extract", "Distillate"],
    "Absorbance": [0.743, 0.291, 0.009]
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
    "Binding Energy (kcal/mol)": [
        -5.7, -6.1, -6.1, -6.0,
        -5.9, -5.4, -5.0, -5.0
    ],
    "Contact Residues": [31, 18, 30, 32, 37, 24, 28, 24]
})

# SIDEBAR
st.sidebar.title("🌿 Rosemary Research")
st.sidebar.caption("Phytochemical & Molecular Docking Study")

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

# PAGE 1: OVERVIEW
if page == "Project Overview":

    st.title("🌿 Rosemary Research Explorer")

    st.subheader("Research Overview")

    st.write("""
    This research investigates the phytochemical properties of
    rosemary (Rosmarinus officinalis) through experimental analysis
    and computational molecular docking.

    The study combines extraction, antioxidant evaluation,
    total phenolic content analysis, HPLC and molecular docking
    to investigate potential interactions between rosemary
    phytochemicals and the KEAP1 protein.
    """)

    col1, col2, col3 = st.columns(3)

    col1.metric("Docking Compounds", "8")
    col2.metric("Experimental Samples", "3")
    col3.metric("Protein Target", "KEAP1")

    st.subheader("Research Workflow")

    st.markdown("""
    1. Rosemary sample preparation
    2. Distillation and extraction
    3. DPPH antioxidant assay
    4. Total phenolic content estimation
    5. HPLC analysis
    6. Molecular docking against KEAP1
    """)

# PAGE 2: DISTILLATION
elif page == "Distillation & Extraction":

    st.title("Distillation & Extraction")

    st.write("""
    Rosemary leaves were subjected to distillation to obtain
    different fractions for phytochemical evaluation.
    """)

    st.subheader("Sample Fractions")

    st.markdown("""
    - **Distillation residue:** Material remaining after distillation.
    - **Extract:** Prepared rosemary extract.
    - **Distillate:** Aqueous fraction collected during distillation
      (hydrosol).
    """)

    st.info(
        "These fractions are evaluated separately to understand "
        "their phytochemical properties."
    )

# PAGE 3: DPPH
elif page == "DPPH Antioxidant Assay":

    st.title("DPPH Antioxidant Assay")

    st.write("""
    The DPPH assay is used to evaluate the free-radical scavenging
    potential of rosemary samples.
    """)

    st.subheader("Principle")

    st.write("""
    DPPH is a stable free radical with a characteristic purple colour.
    Antioxidant compounds can reduce DPPH, resulting in a decrease
    in absorbance.
    """)

    st.subheader("Calculation")

    st.latex(
        r"\\%\\ Inhibition = "
        r"\\frac{A_{control}-A_{sample}}{A_{control}}"
        r"\\times 100"
    )

    st.warning(
        "Enter control and sample absorbance values before "
        "calculating percentage inhibition."
    )

# PAGE 4: TPC
elif page == "Total Phenolic Content":

    st.title("Total Phenolic Content")

    st.write("""
    Total phenolic content is estimated using the Folin-Ciocalteu
    method. Absorbance readings are compared with a gallic acid
    calibration curve to determine phenolic concentration.
    """)

    st.subheader("Experimental Absorbance Readings")

    st.dataframe(
        tpc_data,
        width="stretch",
        hide_index=True
    )

    fig = px.bar(
        tpc_data,
        x="Sample",
        y="Absorbance",
        color="Sample",
        title="TPC Assay: Absorbance Comparison",
        text="Absorbance"
    )

    st.plotly_chart(fig, width="stretch")

    st.warning(
        "These are raw absorbance readings, not calculated "
        "total phenolic concentrations. A gallic acid standard "
        "curve is required."
    )

# PAGE 5: MOLECULAR DOCKING
elif page == "Molecular Docking":

    st.title("Molecular Docking Analysis")

    st.write("""
    Molecular docking was performed to investigate the predicted
    interactions of selected rosemary-associated compounds
    with the KEAP1 protein.
    """)

    st.subheader("Target Protein")

    col1, col2 = st.columns(2)

    col1.metric("Protein", "KEAP1")
    col2.metric("PDB ID", "4IFJ")

    st.subheader("Docking Results")

    st.dataframe(
        docking_data,
        width="stretch",
        hide_index=True
    )

    fig = px.bar(
        docking_data.sort_values(
            "Binding Energy (kcal/mol)"
        ),
        x="Compound",
        y="Binding Energy (kcal/mol)",
        color="Binding Energy (kcal/mol)",
        title="Predicted Binding Energies",
        text="Binding Energy (kcal/mol)"
    )

    st.plotly_chart(fig, width="stretch")

    st.caption(
        "More negative predicted binding energies generally "
        "indicate more favourable docking scores. These values "
        "do not independently establish biological activity."
    )

# FOOTER
st.sidebar.markdown("---")
st.sidebar.caption("Biotechnology Research Project | 2026")
