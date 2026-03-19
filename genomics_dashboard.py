"""
Genomics Data Explorer Dashboard
Interactive Streamlit application for exploring genomic variant data

Author: Your Name
GitHub: github.com/yourusername/genomics-dashboard
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# Page configuration
st.set_page_config(
    page_title="Genomics Data Explorer",
    page_icon="🧬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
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
""", unsafe_allow_html=True)

# Generate sample genomics data
@st.cache_data
def generate_sample_data():
    """Generate realistic sample genomics data"""
    np.random.seed(42)
    
    # Sample variant data
    n_variants = 500
    chromosomes = [f"chr{i}" for i in range(1, 23)] + ["chrX", "chrY"]
    
    variants = pd.DataFrame({
        'variant_id': [f"rs{np.random.randint(1000000, 9999999)}" for _ in range(n_variants)],
        'chromosome': np.random.choice(chromosomes, n_variants),
        'position': np.random.randint(1000000, 50000000, n_variants),
        'ref_allele': np.random.choice(['A', 'T', 'G', 'C'], n_variants),
        'alt_allele': np.random.choice(['A', 'T', 'G', 'C'], n_variants),
        'variant_type': np.random.choice(['SNV', 'Insertion', 'Deletion'], n_variants, p=[0.7, 0.15, 0.15]),
        'quality_score': np.random.uniform(20, 100, n_variants),
        'read_depth': np.random.randint(10, 200, n_variants),
        'allele_frequency': np.random.uniform(0.01, 0.99, n_variants),
        'clinical_significance': np.random.choice(
            ['Benign', 'Likely Benign', 'VUS', 'Likely Pathogenic', 'Pathogenic'],
            n_variants,
            p=[0.4, 0.25, 0.2, 0.1, 0.05]
        ),
        'gene': np.random.choice([
            'BRCA1', 'BRCA2', 'TP53', 'EGFR', 'KRAS', 'PIK3CA', 'PTEN', 'APC', 
            'BRAF', 'NRAS', 'CDKN2A', 'RB1', 'ATM', 'CHEK2', 'PALB2'
        ], n_variants),
        'consequence': np.random.choice([
            'Missense', 'Nonsense', 'Synonymous', 'Frameshift', 'Splice Site', 'Intronic'
        ], n_variants, p=[0.35, 0.1, 0.25, 0.1, 0.1, 0.1])
    })
    
    # Gene expression data
    genes = ['BRCA1', 'BRCA2', 'TP53', 'EGFR', 'KRAS', 'PIK3CA', 'PTEN', 'APC', 
             'BRAF', 'NRAS', 'CDKN2A', 'RB1', 'ATM', 'CHEK2', 'PALB2']
    n_samples = 50
    
    expression_data = pd.DataFrame({
        'sample_id': [f"Sample_{i:03d}" for i in range(1, n_samples + 1)],
        'condition': np.random.choice(['Normal', 'Tumor'], n_samples),
        **{gene: np.random.lognormal(5, 1.5, n_samples) for gene in genes}
    })
    
    # Pathway data
    pathways = pd.DataFrame({
        'pathway': ['DNA Repair', 'Cell Cycle', 'Apoptosis', 'Signal Transduction', 
                   'Immune Response', 'Metabolism', 'Cell Growth'],
        'enrichment_score': np.random.uniform(1.5, 5.0, 7),
        'p_value': np.random.uniform(0.0001, 0.05, 7),
        'genes_in_pathway': np.random.randint(10, 100, 7)
    })
    
    return variants, expression_data, pathways

# Load data
variants_df, expression_df, pathways_df = generate_sample_data()

# Header
st.markdown('<div class="main-header">🧬 Genomics Data Explorer</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-header">Interactive Dashboard for Variant Analysis & Gene Expression</div>', unsafe_allow_html=True)

# Sidebar
st.sidebar.title("⚙️ Dashboard Controls")
st.sidebar.markdown("---")

# Navigation
page = st.sidebar.radio(
    "Navigate to:",
    ["📊 Overview", "🔬 Variant Analysis", "📈 Gene Expression", "🧪 Pathway Analysis", "📋 Data Table"]
)

st.sidebar.markdown("---")
st.sidebar.markdown("### 📖 About")
st.sidebar.info(
    "This dashboard provides interactive exploration of genomics data including "
    "variant calling, gene expression analysis, and pathway enrichment results."
)

st.sidebar.markdown("---")
st.sidebar.markdown("### 🛠️ Built With")
st.sidebar.markdown("- Python 3.8+")
st.sidebar.markdown("- Streamlit")
st.sidebar.markdown("- Plotly")
st.sidebar.markdown("- Pandas")

# Main content based on page selection
if page == "📊 Overview":
    st.header("📊 Dataset Overview")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            label="Total Variants",
            value=f"{len(variants_df):,}",
            delta="High Quality"
        )
    
    with col2:
        pathogenic_count = len(variants_df[variants_df['clinical_significance'].isin(['Pathogenic', 'Likely Pathogenic'])])
        st.metric(
            label="Pathogenic Variants",
            value=pathogenic_count,
            delta=f"{pathogenic_count/len(variants_df)*100:.1f}%"
        )
    
    with col3:
        st.metric(
            label="Genes Analyzed",
            value=len(variants_df['gene'].unique()),
            delta="Cancer-related"
        )
    
    with col4:
        st.metric(
            label="Expression Samples",
            value=len(expression_df),
            delta="Normal + Tumor"
        )
    
    st.markdown("---")
    
    # Variant distribution by chromosome
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Variant Distribution by Chromosome")
        chr_counts = variants_df['chromosome'].value_counts().sort_index()
        fig = px.bar(
            x=chr_counts.index,
            y=chr_counts.values,
            labels={'x': 'Chromosome', 'y': 'Number of Variants'},
            color=chr_counts.values,
            color_continuous_scale='Blues'
        )
        fig.update_layout(showlegend=False, height=400)
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.subheader("Clinical Significance Distribution")
        sig_counts = variants_df['clinical_significance'].value_counts()
        colors = ['#2ecc71', '#3498db', '#f39c12', '#e74c3c', '#c0392b']
        fig = px.pie(
            values=sig_counts.values,
            names=sig_counts.index,
            color_discrete_sequence=colors
        )
        fig.update_traces(textposition='inside', textinfo='percent+label')
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)
    
    # Variant types
    st.subheader("Variant Type Distribution")
    col1, col2, col3 = st.columns(3)
    
    type_counts = variants_df['variant_type'].value_counts()
    
    with col1:
        st.markdown(f"### {type_counts['SNV']:,}")
        st.markdown("**SNVs**")
    
    with col2:
        st.markdown(f"### {type_counts['Insertion']:,}")
        st.markdown("**Insertions**")
    
    with col3:
        st.markdown(f"### {type_counts['Deletion']:,}")
        st.markdown("**Deletions**")

elif page == "🔬 Variant Analysis":
    st.header("🔬 Variant Analysis")
    
    # Filters
    st.sidebar.markdown("### 🔍 Filters")
    
    selected_chromosomes = st.sidebar.multiselect(
        "Select Chromosomes",
        options=sorted(variants_df['chromosome'].unique()),
        default=sorted(variants_df['chromosome'].unique())[:5]
    )
    
    selected_genes = st.sidebar.multiselect(
        "Select Genes",
        options=sorted(variants_df['gene'].unique()),
        default=['BRCA1', 'BRCA2', 'TP53']
    )
    
    quality_threshold = st.sidebar.slider(
        "Minimum Quality Score",
        min_value=20,
        max_value=100,
        value=30,
        step=5
    )
    
    # Filter data
    filtered_variants = variants_df[
        (variants_df['chromosome'].isin(selected_chromosomes)) &
        (variants_df['gene'].isin(selected_genes)) &
        (variants_df['quality_score'] >= quality_threshold)
    ]
    
    st.info(f"📌 Showing {len(filtered_variants)} variants based on selected filters")
    
    # Variant quality vs allele frequency
    st.subheader("Variant Quality vs Allele Frequency")
    
    fig = px.scatter(
        filtered_variants,
        x='allele_frequency',
        y='quality_score',
        color='clinical_significance',
        size='read_depth',
        hover_data=['variant_id', 'gene', 'consequence'],
        color_discrete_map={
            'Benign': '#2ecc71',
            'Likely Benign': '#3498db',
            'VUS': '#f39c12',
            'Likely Pathogenic': '#e74c3c',
            'Pathogenic': '#c0392b'
        }
    )
    fig.update_layout(height=500)
    st.plotly_chart(fig, use_container_width=True)
    
    # Gene-level analysis
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Variants per Gene")
        gene_counts = filtered_variants['gene'].value_counts().head(10)
        fig = px.bar(
            x=gene_counts.values,
            y=gene_counts.index,
            orientation='h',
            labels={'x': 'Number of Variants', 'y': 'Gene'},
            color=gene_counts.values,
            color_continuous_scale='Reds'
        )
        fig.update_layout(showlegend=False, height=400)
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.subheader("Consequence Distribution")
        cons_counts = filtered_variants['consequence'].value_counts()
        fig = px.pie(
            values=cons_counts.values,
            names=cons_counts.index,
            hole=0.4
        )
        fig.update_traces(textposition='inside', textinfo='percent+label')
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)
    
    # Pathogenic variants table
    st.subheader("🚨 Pathogenic and Likely Pathogenic Variants")
    pathogenic_variants = filtered_variants[
        filtered_variants['clinical_significance'].isin(['Pathogenic', 'Likely Pathogenic'])
    ].sort_values('quality_score', ascending=False)
    
    if len(pathogenic_variants) > 0:
        st.dataframe(
            pathogenic_variants[['variant_id', 'gene', 'chromosome', 'position', 
                                'consequence', 'clinical_significance', 'quality_score']],
            use_container_width=True
        )
    else:
        st.warning("No pathogenic variants found with current filters.")

elif page == "📈 Gene Expression":
    st.header("📈 Gene Expression Analysis")
    
    # Sample selection
    st.sidebar.markdown("### 🔍 Sample Filters")
    selected_condition = st.sidebar.multiselect(
        "Select Condition",
        options=expression_df['condition'].unique(),
        default=expression_df['condition'].unique()
    )
    
    filtered_expression = expression_df[expression_df['condition'].isin(selected_condition)]
    
    # Gene selection for detailed view
    genes = [col for col in expression_df.columns if col not in ['sample_id', 'condition']]
    selected_gene = st.selectbox("Select Gene for Detailed Analysis", genes)
    
    # Expression comparison
    st.subheader(f"{selected_gene} Expression: Normal vs Tumor")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        fig = px.box(
            filtered_expression,
            x='condition',
            y=selected_gene,
            color='condition',
            points='all',
            color_discrete_map={'Normal': '#3498db', 'Tumor': '#e74c3c'}
        )
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        normal_expr = expression_df[expression_df['condition'] == 'Normal'][selected_gene]
        tumor_expr = expression_df[expression_df['condition'] == 'Tumor'][selected_gene]
        
        st.markdown("### 📊 Statistics")
        st.markdown(f"**Normal Mean:** {normal_expr.mean():.2f}")
        st.markdown(f"**Tumor Mean:** {tumor_expr.mean():.2f}")
        st.markdown(f"**Fold Change:** {(tumor_expr.mean() / normal_expr.mean()):.2f}x")
        
        # Simple t-test
        from scipy import stats
        t_stat, p_value = stats.ttest_ind(normal_expr, tumor_expr)
        st.markdown(f"**P-value:** {p_value:.4f}")
        
        if p_value < 0.05:
            st.success("✅ Significantly different")
        else:
            st.info("ℹ️ Not significant")
    
    # Heatmap
    st.subheader("Gene Expression Heatmap")
    
    # Prepare data for heatmap
    heatmap_data = filtered_expression.set_index('sample_id').drop('condition', axis=1)
    
    fig = px.imshow(
        heatmap_data.T,
        labels=dict(x="Sample", y="Gene", color="Expression Level"),
        aspect="auto",
        color_continuous_scale='RdBu_r'
    )
    fig.update_layout(height=600)
    st.plotly_chart(fig, use_container_width=True)
    
    # Top differentially expressed genes
    st.subheader("Top Differentially Expressed Genes")
    
    fold_changes = {}
    for gene in genes:
        normal_mean = expression_df[expression_df['condition'] == 'Normal'][gene].mean()
        tumor_mean = expression_df[expression_df['condition'] == 'Tumor'][gene].mean()
        fold_changes[gene] = tumor_mean / normal_mean if normal_mean > 0 else 0
    
    fc_df = pd.DataFrame(list(fold_changes.items()), columns=['Gene', 'Fold Change'])
    fc_df = fc_df.sort_values('Fold Change', ascending=False)
    
    fig = px.bar(
        fc_df,
        x='Gene',
        y='Fold Change',
        color='Fold Change',
        color_continuous_scale='RdBu_r',
        color_continuous_midpoint=1
    )
    fig.add_hline(y=1, line_dash="dash", line_color="gray")
    fig.update_layout(height=400)
    st.plotly_chart(fig, use_container_width=True)

elif page == "🧪 Pathway Analysis":
    st.header("🧪 Pathway Enrichment Analysis")
    
    st.info("📌 Showing enriched pathways identified in the variant and expression analysis")
    
    # Pathway enrichment plot
    st.subheader("Enriched Pathways")
    
    pathways_df_sorted = pathways_df.sort_values('enrichment_score', ascending=True)
    
    fig = go.Figure()
    
    # Color by p-value
    colors = ['#c0392b' if p < 0.01 else '#e74c3c' if p < 0.05 else '#95a5a6' 
              for p in pathways_df_sorted['p_value']]
    
    fig.add_trace(go.Bar(
        y=pathways_df_sorted['pathway'],
        x=pathways_df_sorted['enrichment_score'],
        orientation='h',
        marker=dict(color=colors),
        text=pathways_df_sorted['enrichment_score'].round(2),
        textposition='outside'
    ))
    
    fig.update_layout(
        xaxis_title="Enrichment Score",
        yaxis_title="Pathway",
        height=500,
        showlegend=False
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Legend
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("🔴 **p < 0.01** (Highly significant)")
    with col2:
        st.markdown("🟠 **p < 0.05** (Significant)")
    with col3:
        st.markdown("⚪ **p ≥ 0.05** (Not significant)")
    
    # Detailed pathway table
    st.subheader("Pathway Details")
    
    pathway_display = pathways_df.copy()
    pathway_display['p_value'] = pathway_display['p_value'].apply(lambda x: f"{x:.4f}")
    pathway_display['enrichment_score'] = pathway_display['enrichment_score'].apply(lambda x: f"{x:.2f}")
    
    st.dataframe(pathway_display, use_container_width=True)
    
    # Network visualization concept
    st.subheader("Pathway Network (Conceptual)")
    
    st.markdown("""
    <div class="info-box">
    <b>🔗 Pathway Interactions</b><br>
    In a full implementation, this section would show an interactive network graph 
    displaying relationships between pathways, genes, and variants. Common tools include:
    <ul>
        <li>Cytoscape.js for web-based network visualization</li>
        <li>NetworkX for network analysis</li>
        <li>Plotly network graphs for interactive exploration</li>
    </ul>
    </div>
    """, unsafe_allow_html=True)

elif page == "📋 Data Table":
    st.header("📋 Raw Data Explorer")
    
    data_type = st.radio(
        "Select Data Type",
        ["Variants", "Gene Expression", "Pathways"]
    )
    
    if data_type == "Variants":
        st.subheader("Variant Data")
        
        # Search functionality
        search_term = st.text_input("🔍 Search by Gene or Variant ID")
        
        if search_term:
            filtered = variants_df[
                variants_df['gene'].str.contains(search_term, case=False, na=False) |
                variants_df['variant_id'].str.contains(search_term, case=False, na=False)
            ]
        else:
            filtered = variants_df
        
        st.dataframe(filtered, use_container_width=True, height=600)
        
        # Download button
        csv = filtered.to_csv(index=False)
        st.download_button(
            label="📥 Download Filtered Data as CSV",
            data=csv,
            file_name="variants_filtered.csv",
            mime="text/csv"
        )
    
    elif data_type == "Gene Expression":
        st.subheader("Gene Expression Data")
        st.dataframe(expression_df, use_container_width=True, height=600)
        
        csv = expression_df.to_csv(index=False)
        st.download_button(
            label="📥 Download Expression Data as CSV",
            data=csv,
            file_name="expression_data.csv",
            mime="text/csv"
        )
    
    else:
        st.subheader("Pathway Enrichment Data")
        st.dataframe(pathways_df, use_container_width=True, height=600)
        
        csv = pathways_df.to_csv(index=False)
        st.download_button(
            label="📥 Download Pathway Data as CSV",
            data=csv,
            file_name="pathway_data.csv",
            mime="text/csv"
        )

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #7f8c8d; padding: 2rem 0;'>
    <p><b>Genomics Data Explorer Dashboard</b></p>
    <p>Built with ❤️ using Streamlit | Sample data for demonstration purposes</p>
    <p>📧 Contact: your.email@example.com | 🔗 <a href='https://github.com/yourusername'>GitHub</a> | 💼 <a href='https://linkedin.com/in/yourprofile'>LinkedIn</a></p>
</div>
""", unsafe_allow_html=True)
