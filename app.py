
import streamlit as st
import pandas as pd
import plotly.express as px

# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="Rosemary Research Explorer",
    page_icon="🌿",
    layout="wide"
)

# ==================================================
# CUSTOM STYLING
# ==================================================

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

[data-testid="stMetric"] {
    background-color: white;
    padding: 15px;
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)

# ==================================================
# EXPERIMENTAL DATA
# ==================================================

tpc_data = pd.DataFrame({
    "Sample": [
        "Distillation residue",
        "Extract",
        "Distillate"
    ],
    "Absorbance (OD)": [
        0.743,
        0.291,
        0.009
    ]
})

# ==================================================
# MOLECULAR DOCKING DATA
# ==================================================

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
        "2758",
        "2537",
        "64685",
        "29025",
        "17100",
        "Not provided",
        "Not provided",
        "Not provided"
    ],

    "Binding Energy (kcal/mol)": [
        -5.7,
        -6.1,
        -6.1,
        -6.0,
        -5.9,
        -5.4,
        -5.0,
        -5.0
    ],

    "Contact Residues": [
        31,
        18,
        30,
        32,
        37,
        24,
        28,
        24
    ]
})

# ==================================================
# SIDEBAR NAVIGATION
# ==================================================

st.sidebar.title("🌿 Rosemary Explorer")

st.sidebar.caption(
    "Biotechnology Research Dashboard"
)

st.sidebar.divider()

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

st.sidebar.divider()

st.sidebar.caption(
    "Rosemary (Rosmarinus officinalis)"
)

st.sidebar.caption(
    "Experimental and Computational Study"
)

# ==================================================
# PAGE 1: PROJECT OVERVIEW
# ==================================================

if page == "Project Overview":

    st.title("🌿 Rosemary Research Explorer")

    st.subheader(
        "Phytochemical Evaluation and Molecular Docking "
        "of Rosemary Compounds Against KEAP1"
    )

    st.write("""
    This research investigates the phytochemical properties
    of rosemary (*Rosmarinus officinalis*) through experimental
    analysis and computational molecular docking.

    The project combines extraction, antioxidant evaluation,
    total phenolic content analysis and molecular docking
    to investigate the potential interactions of rosemary
    compounds with the KEAP1 protein.
    """)

    st.divider()

    st.subheader("Research Highlights")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Docked Compounds",
        "8"
    )

    col2.metric(
        "TPC Samples",
        "3"
    )

    col3.metric(
        "Target Protein",
        "KEAP1"
    )

    st.divider()

    st.subheader("Research Workflow")

    st.markdown("""
    **01. Sample Preparation**

    Preparation of rosemary material for experimental analysis.

    **02. Distillation and Extraction**

    Obtaining different rosemary fractions.

    **03. Antioxidant Evaluation**

    Evaluation using the DPPH assay.

    **04. Total Phenolic Content**

    Estimation of phenolic content using the Folin-Ciocalteu method.

    **05. Molecular Docking**

    Computational analysis of rosemary compounds against KEAP1.

    **06. Integrated Analysis**

    Comparison of experimental and computational observations.
    """)

    st.info(
        "This dashboard presents experimental observations "
        "and computational findings from the rosemary study."
    )

# ==================================================
# PAGE 2: DISTILLATION AND EXTRACTION
# ==================================================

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

        st.write("""
        Material remaining after the extraction
        or distillation process.
        """)

    with col2:

        st.subheader("Extract")

        st.write("""
        Extracted rosemary sample used for
        phytochemical analysis.
        """)

    with col3:

        st.subheader("Distillate")

        st.write("""
        Collected aqueous distillate,
        also referred to as hydrosol.
        """)

    st.divider()

    st.subheader("Purpose of Extraction")

    st.write("""
    The different rosemary fractions are evaluated to
    understand their phytochemical characteristics and
    potential antioxidant properties.
    """)

    st.warning("""
    Experimental conditions, extraction duration,
    temperature and sample quantities can be added
    using the final laboratory records.
    """)

# ==================================================
# PAGE 3: DPPH ANTIOXIDANT ASSAY
# ==================================================

elif page == "DPPH Antioxidant Assay":

    st.title("DPPH Antioxidant Assay")

    st.write("""
    The DPPH assay is used to evaluate the free-radical
    scavenging potential of rosemary samples.

    A decrease in DPPH absorbance indicates radical
    scavenging activity.
    """)

    st.divider()

    st.subheader("Available Experimental Observation")

    st.metric(
        "Residue Reading",
        "0.743"
    )

    st.warning("""
    The reading 0.743 has not yet been confirmed as
    absorbance or percentage inhibition.

    Control absorbance and sample absorbance are required
    to calculate percentage inhibition.
    """)

    st.subheader("Calculation Principle")

    st.write(
        "Percentage inhibition = "
        "((Control absorbance - Sample absorbance) / "
        "Control absorbance) × 100"
    )

    st.info(
        "Final antioxidant activity will be interpreted "
        "after confirming the experimental readings."
    )

# ==================================================
# PAGE 4: TOTAL PHENOLIC CONTENT
# ==================================================

elif page == "Total Phenolic Content":

    st.title("Total Phenolic Content (TPC)")

    st.write("""
    Total phenolic content is commonly determined using
    the Folin-Ciocalteu method.

    The assay provides an estimate of the phenolic
    content present in the rosemary fractions.
    """)

    st.divider()

    st.subheader("Experimental Readings")

    st.dataframe(
        tpc_data,
        use_container_width=True,
        hide_index=True
    )

    st.subheader("Absorbance Comparison")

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
        xaxis_title="Sample",
        template="plotly_white"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.warning("""
    These are raw absorbance readings, not final phenolic
    concentrations.

    A gallic acid calibration curve and dilution factors
    are required to calculate total phenolic content,
    generally expressed as mg GAE/g.
    """)

    st.download_button(
        label="Download TPC Data",
        data=tpc_data.to_csv(index=False),
        file_name="rosemary_tpc_data.csv",
        mime="text/csv"
    )

# ==================================================
# PAGE 5: MOLECULAR DOCKING
# ==================================================

elif page == "Molecular Docking":

    st.title("Molecular Docking Analysis")

    st.write("""
    Structure-based molecular docking was performed
    to investigate the predicted binding of selected
    rosemary compounds against the KEAP1 protein.
    """)

    st.divider()

    st.subheader("Protein Target Information")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Target Protein",
        "KEAP1"
    )

    col2.metric(
        "PDB Structure",
        "4IFJ"
    )

    col3.metric(
        "Docking Platform",
        "CB-Dock2"
    )

    st.divider()

    st.subheader("Docking Results")

    st.dataframe(
        docking_data,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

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
        xaxis_title="Compound",
        template="plotly_white"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.divider()

    st.subheader("Contact Residue Comparison")

    contact_data = docking_data.sort_values(
        "Contact Residues",
        ascending=False
    )

    fig2 = px.bar(
        contact_data,
        x="Compound",
        y="Contact Residues",
        text="Contact Residues",
        title="Number of Reported Contact Residues"
    )

    fig2.update_layout(
        xaxis_tickangle=-35,
        template="plotly_white"
    )

    st.plotly_chart(
        fig2,
        use_container_width=True
    )

    st.divider()

    st.subheader("Preliminary Interpretation")

    st.write("""
    Camphor and borneol showed the most negative predicted
    binding energies in the available dataset,
    with values of -6.1 kcal/mol.

    Borneol had 30 reported contact residues,
    whereas camphor had 18.

    Alpha-terpineol showed the highest reported
    contact residue count, with 37.
    """)

    st.warning("""
    More negative predicted binding energies generally
    indicate more favourable predicted binding.

    Contact residue counts alone cannot establish binding
    strength. Docking predictions do not prove KEAP1
    inhibition or Nrf2 activation.

    Further interaction analysis and experimental
    validation are required.
    """)

    st.download_button(
        label="Download Docking Results",
        data=docking_data.to_csv(index=False),
        file_name="rosemary_docking_results.csv",
        mime="text/csv"
    )

# ==================================================
# PAGE 6: INTEGRATED RESULTS
# ==================================================

elif page == "Integrated Results":

    st.title("Integrated Research Results")

    st.write("""
    This section combines the experimental observations
    and computational docking findings from the rosemary study.
    """)

    st.divider()

    # EXPERIMENTAL RESULTS

    st.subheader("1. Experimental Analysis")

    st.markdown(
        "**Total Phenolic Content: Absorbance Observations**"
    )

    st.dataframe(
        tpc_data,
        use_container_width=True,
        hide_index=True
    )

    fig = px.bar(
        tpc_data,
        x="Sample",
        y="Absorbance (OD)",
        title="Comparison of Rosemary Fractions"
    )

    fig.update_layout(
        template="plotly_white"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.info("""
    The residue showed the highest recorded absorbance
    (0.743), followed by the extract (0.291) and
    distillate (0.009).

    These are raw observations and not calculated
    phenolic concentrations.
    """)

    st.divider()

    # COMPUTATIONAL RESULTS

    st.subheader("2. Computational Analysis")

    st.markdown("**KEAP1 Molecular Docking**")

    st.dataframe(
        docking_data.sort_values(
            "Binding Energy (kcal/mol)"
        ),
        use_container_width=True,
        hide_index=True
    )

    st.write("""
    Camphor and borneol showed the most negative predicted
    binding energies (-6.1 kcal/mol) among the compounds
    in the available dataset.
    """)

    st.divider()

    # KEY FINDINGS

    st.subheader("3. Key Findings")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Highest TPC Absorbance",
        "0.743",
        "Residue"
    )

    col2.metric(
        "Best Docking Score",
        "-6.1 kcal/mol"
    )

    col3.metric(
        "Compounds Analysed",
        "8"
    )

    st.divider()

    # LIMITATIONS

    st.subheader("4. Research Limitations")

    st.markdown("""
    - TPC concentrations require a gallic acid calibration curve.
    - DPPH percentage inhibition requires confirmed sample and control absorbance values.
    - Detailed ligand-protein interaction analysis requires docking pose files.
    - Docking predictions require experimental validation.
    """)

    st.success("""
    The integrated analysis provides preliminary experimental
    and computational insights into rosemary phytochemicals.
    """)

# ==================================================
# FOOTER
# ==================================================

st.divider()

st.caption(
    "Rosemary Research Explorer | Biotechnology Research Project"
)
st.title("🌿 Rosemary Research Explorer")
st.success("Main page rendering test")
