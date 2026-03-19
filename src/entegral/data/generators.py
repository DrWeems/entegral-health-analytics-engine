"""Sample data generators for genomics analytics.

Provides functions to generate realistic sample genomics data
for testing, demonstration, and development purposes.
"""

import numpy as np
import pandas as pd

# Default gene list for cancer-related genomics analysis
DEFAULT_GENES = [
    "BRCA1", "BRCA2", "TP53", "EGFR", "KRAS",
    "PIK3CA", "PTEN", "APC", "BRAF", "NRAS",
    "CDKN2A", "RB1", "ATM", "CHEK2", "PALB2",
]

CHROMOSOMES = [f"chr{i}" for i in range(1, 23)] + ["chrX", "chrY"]

VARIANT_TYPES = ["SNV", "Insertion", "Deletion"]
VARIANT_TYPE_PROBS = [0.7, 0.15, 0.15]

CLINICAL_SIGNIFICANCE_LEVELS = [
    "Benign",
    "Likely Benign",
    "VUS",
    "Likely Pathogenic",
    "Pathogenic",
]
CLINICAL_SIGNIFICANCE_PROBS = [0.4, 0.25, 0.2, 0.1, 0.05]

CONSEQUENCE_TYPES = [
    "Missense", "Nonsense", "Synonymous",
    "Frameshift", "Splice Site", "Intronic",
]
CONSEQUENCE_PROBS = [0.35, 0.1, 0.25, 0.1, 0.1, 0.1]


def generate_variant_data(
    n_variants: int = 500,
    seed: int = 42,
    genes: list[str] | None = None,
) -> pd.DataFrame:
    """Generate realistic sample genomic variant data.

    Parameters
    ----------
    n_variants : int
        Number of variants to generate.
    seed : int
        Random seed for reproducibility.
    genes : list[str] | None
        List of gene names. Defaults to DEFAULT_GENES.

    Returns
    -------
    pd.DataFrame
        DataFrame containing variant data with columns:
        variant_id, chromosome, position, ref_allele, alt_allele,
        variant_type, quality_score, read_depth, allele_frequency,
        clinical_significance, gene, consequence.
    """
    if genes is None:
        genes = DEFAULT_GENES

    rng = np.random.default_rng(seed)

    return pd.DataFrame({
        "variant_id": [f"rs{rng.integers(1_000_000, 9_999_999)}" for _ in range(n_variants)],
        "chromosome": rng.choice(CHROMOSOMES, n_variants),
        "position": rng.integers(1_000_000, 50_000_000, n_variants),
        "ref_allele": rng.choice(["A", "T", "G", "C"], n_variants),
        "alt_allele": rng.choice(["A", "T", "G", "C"], n_variants),
        "variant_type": rng.choice(VARIANT_TYPES, n_variants, p=VARIANT_TYPE_PROBS),
        "quality_score": rng.uniform(20, 100, n_variants),
        "read_depth": rng.integers(10, 200, n_variants),
        "allele_frequency": rng.uniform(0.01, 0.99, n_variants),
        "clinical_significance": rng.choice(
            CLINICAL_SIGNIFICANCE_LEVELS, n_variants, p=CLINICAL_SIGNIFICANCE_PROBS
        ),
        "gene": rng.choice(genes, n_variants),
        "consequence": rng.choice(CONSEQUENCE_TYPES, n_variants, p=CONSEQUENCE_PROBS),
    })


def generate_expression_data(
    n_samples: int = 50,
    seed: int = 42,
    genes: list[str] | None = None,
) -> pd.DataFrame:
    """Generate sample gene expression data.

    Parameters
    ----------
    n_samples : int
        Number of samples to generate.
    seed : int
        Random seed for reproducibility.
    genes : list[str] | None
        List of gene names. Defaults to DEFAULT_GENES.

    Returns
    -------
    pd.DataFrame
        DataFrame with sample_id, condition, and gene expression columns.
    """
    if genes is None:
        genes = DEFAULT_GENES

    rng = np.random.default_rng(seed)

    data = {
        "sample_id": [f"Sample_{i:03d}" for i in range(1, n_samples + 1)],
        "condition": rng.choice(["Normal", "Tumor"], n_samples),
    }
    for gene in genes:
        data[gene] = rng.lognormal(5, 1.5, n_samples)

    return pd.DataFrame(data)


def generate_pathway_data(seed: int = 42) -> pd.DataFrame:
    """Generate sample pathway enrichment data.

    Parameters
    ----------
    seed : int
        Random seed for reproducibility.

    Returns
    -------
    pd.DataFrame
        DataFrame with pathway, enrichment_score, p_value, genes_in_pathway.
    """
    rng = np.random.default_rng(seed)

    pathways = [
        "DNA Repair", "Cell Cycle", "Apoptosis", "Signal Transduction",
        "Immune Response", "Metabolism", "Cell Growth",
    ]
    n = len(pathways)

    return pd.DataFrame({
        "pathway": pathways,
        "enrichment_score": rng.uniform(1.5, 5.0, n),
        "p_value": rng.uniform(0.0001, 0.05, n),
        "genes_in_pathway": rng.integers(10, 100, n),
    })
