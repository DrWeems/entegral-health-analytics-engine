"""Statistical analysis utilities for genomics data.

Provides functions for computing fold changes, performing
hypothesis testing, and summarizing genomic datasets.
"""

from __future__ import annotations

import pandas as pd
from scipy import stats


def compute_fold_changes(
    expression_df: pd.DataFrame,
    genes: list[str],
    condition_col: str = "condition",
    normal_label: str = "Normal",
    tumor_label: str = "Tumor",
) -> pd.DataFrame:
    """Compute fold changes between tumor and normal samples.

    Parameters
    ----------
    expression_df : pd.DataFrame
        Gene expression data with condition column.
    genes : list[str]
        List of gene column names.
    condition_col : str
        Column name for sample condition.
    normal_label : str
        Label for normal samples.
    tumor_label : str
        Label for tumor samples.

    Returns
    -------
    pd.DataFrame
        DataFrame with Gene and Fold Change columns, sorted descending.
    """
    fold_changes = {}
    for gene in genes:
        normal_mean = expression_df.loc[
            expression_df[condition_col] == normal_label, gene
        ].mean()
        tumor_mean = expression_df.loc[
            expression_df[condition_col] == tumor_label, gene
        ].mean()
        fold_changes[gene] = tumor_mean / normal_mean if normal_mean > 0 else 0.0

    result = pd.DataFrame(
        list(fold_changes.items()), columns=["Gene", "Fold Change"]
    )
    return result.sort_values("Fold Change", ascending=False).reset_index(drop=True)


def compare_expression(
    expression_df: pd.DataFrame,
    gene: str,
    condition_col: str = "condition",
    normal_label: str = "Normal",
    tumor_label: str = "Tumor",
) -> dict:
    """Compare gene expression between normal and tumor samples.

    Parameters
    ----------
    expression_df : pd.DataFrame
        Gene expression data.
    gene : str
        Gene name to compare.
    condition_col : str
        Column name for sample condition.
    normal_label : str
        Label for normal samples.
    tumor_label : str
        Label for tumor samples.

    Returns
    -------
    dict
        Dictionary with normal_mean, tumor_mean, fold_change,
        t_statistic, p_value, and is_significant keys.
    """
    normal_expr = expression_df.loc[
        expression_df[condition_col] == normal_label, gene
    ]
    tumor_expr = expression_df.loc[
        expression_df[condition_col] == tumor_label, gene
    ]

    normal_mean = float(normal_expr.mean())
    tumor_mean = float(tumor_expr.mean())
    fold_change = tumor_mean / normal_mean if normal_mean > 0 else 0.0

    t_stat, p_value = stats.ttest_ind(normal_expr, tumor_expr)

    return {
        "normal_mean": normal_mean,
        "tumor_mean": tumor_mean,
        "fold_change": fold_change,
        "t_statistic": float(t_stat),
        "p_value": float(p_value),
        "is_significant": p_value < 0.05,
    }


def filter_variants(
    variants_df: pd.DataFrame,
    chromosomes: list[str] | None = None,
    genes: list[str] | None = None,
    min_quality: float = 0.0,
) -> pd.DataFrame:
    """Filter variant data based on criteria.

    Parameters
    ----------
    variants_df : pd.DataFrame
        Variant data.
    chromosomes : list[str] | None
        Chromosomes to include. None means all.
    genes : list[str] | None
        Genes to include. None means all.
    min_quality : float
        Minimum quality score threshold.

    Returns
    -------
    pd.DataFrame
        Filtered variant DataFrame.
    """
    filtered = variants_df.copy()

    if chromosomes is not None:
        filtered = filtered[filtered["chromosome"].isin(chromosomes)]
    if genes is not None:
        filtered = filtered[filtered["gene"].isin(genes)]
    if min_quality > 0:
        filtered = filtered[filtered["quality_score"] >= min_quality]

    return filtered
