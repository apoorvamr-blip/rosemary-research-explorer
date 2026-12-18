
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Rosemary Research Explorer",
    page_icon="🌿",
    layout="wide"
)

# ---------------- CUSTOM STYLING ----------------

st.markdown("""
<style>
.stApp {
    background-color: #F7F8F2;
}
[data-testid="stSidebar"] {
    background-color: #E8EFE3;
}
h1, h2, h3 {
    color: #244B35;
}
</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------

st.sidebar.title("🌿 Rosemary Explorer")
st.sidebar.caption("Biotechnology Research Dashboard")

page = st.sidebar.radio(
    "Navigation",
    [
        "Project Overview",
        "Distillation & Extraction",
        "DPPH Antioxidant Assay",
        "Total Phenolic Content",
        "Molecular Docking",
        "Integrated Results"
    ]
)

# ---------------- PROJECT OVERVIEW ----------------

if page == "Project Overview":

    st.title("🌿 Rosemary Research Explorer")

    st.subheader(
        "Experimental Antioxidant Evaluation "
        "and Computational Molecular Docking"
    )

    st.write("""
    An integrated biotechnology research project investigating
    rosemary (Rosmarinus officinalis) through experimental
    antioxidant assays and computational molecular docking
    against the KEAP1 protein.
    """)

    st.divider()

    col1, col2, col3 = st.columns(3)

    col1.metric("Experimental assays", "2")
    col2.metric("Docked compounds", "8")
    col3.metric("Protein target", "KEAP1")

    st.subheader("Research Workflow")

    st.markdown("""
    1. Rosemary sample preparation
    2. Distillation and extraction
    3. DPPH antioxidant assay
    4. Total Phenolic Content estimation
    5. Molecular docking against KEAP1
    6. Integrated interpretation
    """)

    st.info("Use the sidebar to explore each research section.")

# ---------------- DISTILLATION ----------------

elif page == "Distillation & Extraction":

    st.title("Distillation & Extraction")

    st.write("""
    This section documents the preparation of rosemary samples,
    distillation process, extract, distillate and residue.
    """)

    st.subheader("Sample Information")

    st.write("- Plant: Rosmarinus officinalis")
    st.write("- Process: Distillation")
    st.write("- Samples: Residue, extract and distillate")

    uploaded_image = st.file_uploader(
        "Upload experimental photographs",
        type=["png", "jpg", "jpeg"]
    )

    if uploaded_image:
        st.image(uploaded_image, caption="Experimental photograph")

# ---------------- DPPH ----------------

elif page == "DPPH Antioxidant Assay":

    st.title("DPPH Antioxidant Assay")

    st.write("Experimental antioxidant assay results.")

    dpph_value = 0.743

    st.metric("Reported residue reading", dpph_value)

    st.caption(
        "Measurement type and interpretation are pending confirmation."
    )

    st.info(
        "Additional sample readings and control values can be added later."
    )

# ---------------- TPC ----------------

elif page == "Total Phenolic Content":

    st.title("Total Phenolic Content (TPC)")

    data = pd.DataFrame({
        "Sample": ["Residue", "Extract", "Distillate"],
        "Reported Reading": [0.743, 0.291, 0.009]
    })

    st.subheader("Experimental Results")

    st.dataframe(data, use_container_width=True)

    fig = px.bar(
        data,
        x="Sample",
        y="Reported Reading",
        color="Sample",
        title="TPC Assay: Reported Readings",
        text="Reported Reading"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.warning(
        "These are reported assay readings, not calculated "
        "phenolic concentrations."
    )

# ---------------- MOLECULAR DOCKING ----------------

elif page == "Molecular Docking":

    st.title("Molecular Docking Against KEAP1")

    docking_data = pd.DataFrame({
        "Compound": [
            "Camphor",
            "Borneol",
            "Verbenone",
            "α-Terpineol",
            "1,8-Cineole",
            "Camphene",
            "α-Pinene",
            "Linalool"
        ],
        "Vina Score": [
            -6.1, -6.1, -6.0, -5.9,
            -5.7, -5.4, -5.0, -5.0
        ],
        "Contact Residues": [
            18, 30, 32, 37, 31, 24, 28, 24
        ]
    })

    st.subheader("Docking Summary")

    st.dataframe(docking_data, use_container_width=True)

    fig = px.bar(
        docking_data.sort_values("Vina Score"),
        x="Compound",
        y="Vina Score",
        color="Vina Score",
        title="Predicted Binding Affinity",
        text="Vina Score"
    )

    st.plotly_chart(fig, use_container_width=True)

    fig2 = px.bar(
        docking_data,
        x="Compound",
        y="Contact Residues",
        title="Number of Contact Residues"
    )

    st.plotly_chart(fig2, use_container_width=True)

    st.caption(
        "PDB ID: 4IFJ | Docking platform: CB-Dock2 | "
        "Scores represent computational predictions."
    )

    st.download_button(
        "Download Docking Results",
        docking_data.to_csv(index=False),
        file_name="rosemary_docking_results.csv",
        mime="text/csv"
    )

# ---------------- INTEGRATED RESULTS ----------------

elif page == "Integrated Results":

    st.title("Integrated Results & Discussion")

    st.write("""
    This section will bring together the experimental antioxidant
    findings and computational molecular docking results.
    """)

    st.info(
        "Integrated scientific interpretation will be added "
        "after validation of the experimental measurements."
    )

    st.subheader("Research Components")

    st.markdown("""
    - Distillation and extraction
    - DPPH antioxidant assay
    - Total Phenolic Content
    - KEAP1 molecular docking
    """)

st.sidebar.divider()
st.sidebar.caption("BTech Biotechnology Research Project")
