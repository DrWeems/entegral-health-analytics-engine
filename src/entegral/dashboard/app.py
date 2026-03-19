"""Genomics Data Explorer Dashboard.

Interactive Streamlit application for exploring genomic variant data,
gene expression, and pathway enrichment analysis.

Author: DrEWO
GitHub: github.com/DrWeems/entegral-health-analytics-engine
"""

from __future__ import annotations

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from scipy import stats

from entegral.data.generators import (
    generate_variant_data,
    generate_expression_data,
    generate_pathway_data,
)
from entegral.analytics.statistics import (
    compute_fold_changes,
    compare_expression,
    filter_variants,
)

# ---------------------------------------------------------------------------
# Page configuration
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title="Genomics Data Explorer",
    page_icon="\U0001f9ec",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------------------------------------------------------------------------
# Custom CSS
# ---------------------------------------------------------------------------
st.markdown(
    """
    <style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        padding: 1rem 0;
    }
    .sub-header {
        font-size: 1.5rem;
        color: #555;
        text-align: center;
        padding-bottom: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 0.5rem 0;
    }
    .info-box {
        background-color: #e7f3ff;
        padding: 1rem;
        border-left: 5px solid #1f77b4;
        border-radius: 0.3rem;
        margin: 1rem 0;
    }
    </style>
""",
    unsafe_allow_html=True,
)


# ---------------------------------------------------------------------------
# Data loading (cached)
# ---------------------------------------------------------------------------
@st.cache_data
def load_data():
    """Load all sample datasets."""
    variants = generate_variant_data()
    expression = generate_expression_data()
    pathways = generate_pathway_data()
    return variants, expression, pathways


variants_df, expression_df, pathways_df = load_data()

# ---------------------------------------------------------------------------
# Header
# ---------------------------------------------------------------------------
st.markdown(
    '<div class="main-header">\U0001f9ec Genomics Data Explorer</div>',
    unsafe_allow_html=True,
)
st.markdown(
    '<div class="sub-header">Interactive Dashboard for Variant Analysis '
    "& Gene Expression</div>",
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------------------
# Sidebar
# ---------------------------------------------------------------------------
st.sidebar.title("\u2699\ufe0f Dashboard Controls")
st.sidebar.markdown("---")

page = st.sidebar.radio(
    "Navigate to:",
    [
        "\U0001f4ca Overview",
        "\U0001f52c Variant Analysis",
        "\U0001f4c8 Gene Expression",
        "\U0001f9ea Pathway Analysis",
        "\U0001f4cb Data Table",
    ],
)

st.sidebar.markdown("---")
st.sidebar.markdown("### \U0001f4d6 About")
st.sidebar.info(
    "This dashboard provides interactive exploration of genomics data including "
    "variant calling, gene expression analysis, and pathway enrichment results."
)

st.sidebar.markdown("---")
st.sidebar.markdown("### \U0001f6e0\ufe0f Built With")
st.sidebar.markdown("- Python 3.10+")
st.sidebar.markdown("- Streamlit")
st.sidebar.markdown("- Plotly")
st.sidebar.markdown("- Pandas")

# ---------------------------------------------------------------------------
# Pages
# ---------------------------------------------------------------------------
if page == "\U0001f4ca Overview":
    st.header("\U0001f4ca Dataset Overview")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(label="Total Variants", value=f"{len(variants_df):,}", delta="High Quality")

    with col2:
        pathogenic_count = len(
            variants_df[
                variants_df["clinical_significance"].isin(
                    ["Pathogenic", "Likely Pathogenic"]
                )
            ]
        )
        st.metric(
            label="Pathogenic Variants",
            value=pathogenic_count,
            delta=f"{pathogenic_count / len(variants_df) * 100:.1f}%",
        )

    with col3:
        st.metric(
            label="Genes Analyzed",
            value=len(variants_df["gene"].unique()),
            delta="Cancer-related",
        )

    with col4:
        st.metric(
            label="Expression Samples",
            value=len(expression_df),
            delta="Normal + Tumor",
        )

    st.markdown("---")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Variant Distribution by Chromosome")
        chr_counts = variants_df["chromosome"].value_counts().sort_index()
        fig = px.bar(
            x=chr_counts.index,
            y=chr_counts.values,
            labels={"x": "Chromosome", "y": "Number of Variants"},
            color=chr_counts.values,
            color_continuous_scale="Blues",
        )
        fig.update_layout(showlegend=False, height=400)
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.subheader("Clinical Significance Distribution")
        sig_counts = variants_df["clinical_significance"].value_counts()
        colors = ["#2ecc71", "#3498db", "#f39c12", "#e74c3c", "#c0392b"]
        fig = px.pie(
            values=sig_counts.values,
            names=sig_counts.index,
            color_discrete_sequence=colors,
        )
        fig.update_traces(textposition="inside", textinfo="percent+label")
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)

    st.subheader("Variant Type Distribution")
    col1, col2, col3 = st.columns(3)
    type_counts = variants_df["variant_type"].value_counts()

    with col1:
        st.markdown(f"### {type_counts.get('SNV', 0):,}")
        st.markdown("**SNVs**")
    with col2:
        st.markdown(f"### {type_counts.get('Insertion', 0):,}")
        st.markdown("**Insertions**")
    with col3:
        st.markdown(f"### {type_counts.get('Deletion', 0):,}")
        st.markdown("**Deletions**")


elif page == "\U0001f52c Variant Analysis":
    st.header("\U0001f52c Variant Analysis")

    st.sidebar.markdown("### \U0001f50d Filters")

    selected_chromosomes = st.sidebar.multiselect(
        "Select Chromosomes",
        options=sorted(variants_df["chromosome"].unique()),
        default=sorted(variants_df["chromosome"].unique())[:5],
    )
    selected_genes = st.sidebar.multiselect(
        "Select Genes",
        options=sorted(variants_df["gene"].unique()),
        default=["BRCA1", "BRCA2", "TP53"],
    )
    quality_threshold = st.sidebar.slider(
        "Minimum Quality Score", min_value=20, max_value=100, value=30, step=5
    )

    filtered_variants = filter_variants(
        variants_df,
        chromosomes=selected_chromosomes,
        genes=selected_genes,
        min_quality=quality_threshold,
    )

    st.info(f"\U0001f4cc Showing {len(filtered_variants)} variants based on selected filters")

    st.subheader("Variant Quality vs Allele Frequency")
    fig = px.scatter(
        filtered_variants,
        x="allele_frequency",
        y="quality_score",
        color="clinical_significance",
        size="read_depth",
        hover_data=["variant_id", "gene", "consequence"],
        color_discrete_map={
            "Benign": "#2ecc71",
            "Likely Benign": "#3498db",
            "VUS": "#f39c12",
            "Likely Pathogenic": "#e74c3c",
            "Pathogenic": "#c0392b",
        },
    )
    fig.update_layout(height=500)
    st.plotly_chart(fig, use_container_width=True)

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Variants per Gene")
        gene_counts = filtered_variants["gene"].value_counts().head(10)
        fig = px.bar(
            x=gene_counts.values,
            y=gene_counts.index,
            orientation="h",
            labels={"x": "Number of Variants", "y": "Gene"},
            color=gene_counts.values,
            color_continuous_scale="Reds",
        )
        fig.update_layout(showlegend=False, height=400)
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.subheader("Consequence Distribution")
        cons_counts = filtered_variants["consequence"].value_counts()
        fig = px.pie(values=cons_counts.values, names=cons_counts.index, hole=0.4)
        fig.update_traces(textposition="inside", textinfo="percent+label")
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)

    st.subheader("\U0001f6a8 Pathogenic and Likely Pathogenic Variants")
    pathogenic_variants = filtered_variants[
        filtered_variants["clinical_significance"].isin(
            ["Pathogenic", "Likely Pathogenic"]
        )
    ].sort_values("quality_score", ascending=False)

    if len(pathogenic_variants) > 0:
        st.dataframe(
            pathogenic_variants[
                [
                    "variant_id", "gene", "chromosome", "position",
                    "consequence", "clinical_significance", "quality_score",
                ]
            ],
            use_container_width=True,
        )
    else:
        st.warning("No pathogenic variants found with current filters.")


elif page == "\U0001f4c8 Gene Expression":
    st.header("\U0001f4c8 Gene Expression Analysis")

    st.sidebar.markdown("### \U0001f50d Sample Filters")
    selected_condition = st.sidebar.multiselect(
        "Select Condition",
        options=expression_df["condition"].unique(),
        default=expression_df["condition"].unique(),
    )

    filtered_expression = expression_df[
        expression_df["condition"].isin(selected_condition)
    ]

    genes = [
        col for col in expression_df.columns if col not in ["sample_id", "condition"]
    ]
    selected_gene = st.selectbox("Select Gene for Detailed Analysis", genes)

    st.subheader(f"{selected_gene} Expression: Normal vs Tumor")

    col1, col2 = st.columns([2, 1])

    with col1:
        fig = px.box(
            filtered_expression,
            x="condition",
            y=selected_gene,
            color="condition",
            points="all",
            color_discrete_map={"Normal": "#3498db", "Tumor": "#e74c3c"},
        )
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        result = compare_expression(expression_df, selected_gene)
        st.markdown("### \U0001f4ca Statistics")
        st.markdown(f"**Normal Mean:** {result['normal_mean']:.2f}")
        st.markdown(f"**Tumor Mean:** {result['tumor_mean']:.2f}")
        st.markdown(f"**Fold Change:** {result['fold_change']:.2f}x")
        st.markdown(f"**P-value:** {result['p_value']:.4f}")

        if result["is_significant"]:
            st.success("\u2705 Significantly different")
        else:
            st.info("\u2139\ufe0f Not significant")

    st.subheader("Gene Expression Heatmap")
    heatmap_data = filtered_expression.set_index("sample_id").drop("condition", axis=1)
    fig = px.imshow(
        heatmap_data.T,
        labels={"x": "Sample", "y": "Gene", "color": "Expression Level"},
        aspect="auto",
        color_continuous_scale="RdBu_r",
    )
    fig.update_layout(height=600)
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Top Differentially Expressed Genes")
    fc_df = compute_fold_changes(expression_df, genes)
    fig = px.bar(
        fc_df,
        x="Gene",
        y="Fold Change",
        color="Fold Change",
        color_continuous_scale="RdBu_r",
        color_continuous_midpoint=1,
    )
    fig.add_hline(y=1, line_dash="dash", line_color="gray")
    fig.update_layout(height=400)
    st.plotly_chart(fig, use_container_width=True)


elif page == "\U0001f9ea Pathway Analysis":
    st.header("\U0001f9ea Pathway Enrichment Analysis")
    st.info(
        "\U0001f4cc Showing enriched pathways identified in the variant "
        "and expression analysis"
    )

    st.subheader("Enriched Pathways")
    pathways_sorted = pathways_df.sort_values("enrichment_score", ascending=True)

    colors = [
        "#c0392b" if p < 0.01 else "#e74c3c" if p < 0.05 else "#95a5a6"
        for p in pathways_sorted["p_value"]
    ]

    fig = go.Figure()
    fig.add_trace(
        go.Bar(
            y=pathways_sorted["pathway"],
            x=pathways_sorted["enrichment_score"],
            orientation="h",
            marker={"color": colors},
            text=pathways_sorted["enrichment_score"].round(2),
            textposition="outside",
        )
    )
    fig.update_layout(
        xaxis_title="Enrichment Score",
        yaxis_title="Pathway",
        height=500,
        showlegend=False,
    )
    st.plotly_chart(fig, use_container_width=True)

    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("\U0001f534 **p < 0.01** (Highly significant)")
    with col2:
        st.markdown("\U0001f7e0 **p < 0.05** (Significant)")
    with col3:
        st.markdown("\u26aa **p \u2265 0.05** (Not significant)")

    st.subheader("Pathway Details")
    pathway_display = pathways_df.copy()
    pathway_display["p_value"] = pathway_display["p_value"].apply(lambda x: f"{x:.4f}")
    pathway_display["enrichment_score"] = pathway_display["enrichment_score"].apply(
        lambda x: f"{x:.2f}"
    )
    st.dataframe(pathway_display, use_container_width=True)

    st.subheader("Pathway Network (Conceptual)")
    st.markdown(
        """
    <div class="info-box">
    <b>\U0001f517 Pathway Interactions</b><br>
    In a full implementation, this section would show an interactive network graph
    displaying relationships between pathways, genes, and variants. Common tools include:
    <ul>
        <li>Cytoscape.js for web-based network visualization</li>
        <li>NetworkX for network analysis</li>
        <li>Plotly network graphs for interactive exploration</li>
    </ul>
    </div>
    """,
        unsafe_allow_html=True,
    )


elif page == "\U0001f4cb Data Table":
    st.header("\U0001f4cb Raw Data Explorer")

    data_type = st.radio("Select Data Type", ["Variants", "Gene Expression", "Pathways"])

    if data_type == "Variants":
        st.subheader("Variant Data")
        search_term = st.text_input("\U0001f50d Search by Gene or Variant ID")

        if search_term:
            filtered = variants_df[
                variants_df["gene"].str.contains(search_term, case=False, na=False)
                | variants_df["variant_id"].str.contains(
                    search_term, case=False, na=False
                )
            ]
        else:
            filtered = variants_df

        st.dataframe(filtered, use_container_width=True, height=600)
        csv = filtered.to_csv(index=False)
        st.download_button(
            label="\U0001f4e5 Download Filtered Data as CSV",
            data=csv,
            file_name="variants_filtered.csv",
            mime="text/csv",
        )

    elif data_type == "Gene Expression":
        st.subheader("Gene Expression Data")
        st.dataframe(expression_df, use_container_width=True, height=600)
        csv = expression_df.to_csv(index=False)
        st.download_button(
            label="\U0001f4e5 Download Expression Data as CSV",
            data=csv,
            file_name="expression_data.csv",
            mime="text/csv",
        )

    else:
        st.subheader("Pathway Enrichment Data")
        st.dataframe(pathways_df, use_container_width=True, height=600)
        csv = pathways_df.to_csv(index=False)
        st.download_button(
            label="\U0001f4e5 Download Pathway Data as CSV",
            data=csv,
            file_name="pathway_data.csv",
            mime="text/csv",
        )

# ---------------------------------------------------------------------------
# Footer
# ---------------------------------------------------------------------------
st.markdown("---")
st.markdown(
    """
<div style='text-align: center; color: #7f8c8d; padding: 2rem 0;'>
    <p><b>Entegral Health Analytics Engine \u2014 Genomics Data Explorer</b></p>
    <p>Built with \u2764\ufe0f using Streamlit | Sample data for demonstration</p>
    <p>\U0001f517 <a href='https://github.com/DrWeems/entegral-health-analytics-engine'>GitHub</a></p>
</div>
""",
    unsafe_allow_html=True,
)
