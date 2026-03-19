"""Tests for entegral.analytics.statistics module."""

import pandas as pd
import pytest

from entegral.analytics.statistics import (
    compute_fold_changes,
    compare_expression,
    filter_variants,
)
from entegral.data.generators import DEFAULT_GENES


class TestComputeFoldChanges:
    """Tests for compute_fold_changes."""

    def test_returns_dataframe(self, expression_df):
        genes = [c for c in expression_df.columns if c not in ("sample_id", "condition")]
        result = compute_fold_changes(expression_df, genes)
        assert isinstance(result, pd.DataFrame)

    def test_has_expected_columns(self, expression_df):
        genes = [c for c in expression_df.columns if c not in ("sample_id", "condition")]
        result = compute_fold_changes(expression_df, genes)
        assert "Gene" in result.columns
        assert "Fold Change" in result.columns

    def test_sorted_descending(self, expression_df):
        genes = [c for c in expression_df.columns if c not in ("sample_id", "condition")]
        result = compute_fold_changes(expression_df, genes)
        fc_values = result["Fold Change"].tolist()
        assert fc_values == sorted(fc_values, reverse=True)


class TestCompareExpression:
    """Tests for compare_expression."""

    def test_returns_dict(self, expression_df):
        result = compare_expression(expression_df, "BRCA1")
        assert isinstance(result, dict)

    def test_has_expected_keys(self, expression_df):
        result = compare_expression(expression_df, "BRCA1")
        expected_keys = {
            "normal_mean", "tumor_mean", "fold_change",
            "t_statistic", "p_value", "is_significant",
        }
        assert expected_keys == set(result.keys())

    def test_fold_change_positive(self, expression_df):
        result = compare_expression(expression_df, "TP53")
        assert result["fold_change"] > 0

    def test_p_value_in_range(self, expression_df):
        result = compare_expression(expression_df, "EGFR")
        assert 0 <= result["p_value"] <= 1


class TestFilterVariants:
    """Tests for filter_variants."""

    def test_no_filters_returns_all(self, variants_df):
        result = filter_variants(variants_df)
        assert len(result) == len(variants_df)

    def test_filter_by_chromosomes(self, variants_df):
        result = filter_variants(variants_df, chromosomes=["chr1", "chr2"])
        assert set(result["chromosome"].unique()).issubset({"chr1", "chr2"})

    def test_filter_by_genes(self, variants_df):
        result = filter_variants(variants_df, genes=["BRCA1"])
        assert (result["gene"] == "BRCA1").all()

    def test_filter_by_quality(self, variants_df):
        result = filter_variants(variants_df, min_quality=50)
        assert (result["quality_score"] >= 50).all()

    def test_combined_filters(self, variants_df):
        result = filter_variants(
            variants_df, chromosomes=["chr1"], genes=["BRCA1"], min_quality=50
        )
        if len(result) > 0:
            assert (result["chromosome"] == "chr1").all()
            assert (result["gene"] == "BRCA1").all()
            assert (result["quality_score"] >= 50).all()
