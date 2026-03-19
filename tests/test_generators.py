"""Tests for entegral.data.generators module."""

import pandas as pd
import pytest

from entegral.data.generators import (
    generate_variant_data,
    generate_expression_data,
    generate_pathway_data,
    DEFAULT_GENES,
    CHROMOSOMES,
)


class TestGenerateVariantData:
    """Tests for generate_variant_data."""

    def test_returns_dataframe(self):
        df = generate_variant_data(n_variants=10)
        assert isinstance(df, pd.DataFrame)

    def test_correct_row_count(self):
        df = generate_variant_data(n_variants=42)
        assert len(df) == 42

    def test_required_columns_present(self):
        df = generate_variant_data(n_variants=5)
        expected_cols = {
            "variant_id", "chromosome", "position", "ref_allele",
            "alt_allele", "variant_type", "quality_score", "read_depth",
            "allele_frequency", "clinical_significance", "gene", "consequence",
        }
        assert expected_cols.issubset(set(df.columns))

    def test_chromosomes_valid(self):
        df = generate_variant_data(n_variants=200)
        assert set(df["chromosome"].unique()).issubset(set(CHROMOSOMES))

    def test_quality_score_range(self):
        df = generate_variant_data(n_variants=100)
        assert df["quality_score"].min() >= 20
        assert df["quality_score"].max() <= 100

    def test_reproducibility(self):
        df1 = generate_variant_data(n_variants=50, seed=123)
        df2 = generate_variant_data(n_variants=50, seed=123)
        pd.testing.assert_frame_equal(df1, df2)

    def test_custom_genes(self):
        custom_genes = ["GENE_A", "GENE_B"]
        df = generate_variant_data(n_variants=50, genes=custom_genes)
        assert set(df["gene"].unique()).issubset(set(custom_genes))


class TestGenerateExpressionData:
    """Tests for generate_expression_data."""

    def test_returns_dataframe(self):
        df = generate_expression_data(n_samples=10)
        assert isinstance(df, pd.DataFrame)

    def test_correct_sample_count(self):
        df = generate_expression_data(n_samples=25)
        assert len(df) == 25

    def test_has_condition_column(self):
        df = generate_expression_data(n_samples=10)
        assert "condition" in df.columns
        assert set(df["condition"].unique()).issubset({"Normal", "Tumor"})

    def test_gene_columns_present(self):
        df = generate_expression_data(n_samples=10)
        for gene in DEFAULT_GENES:
            assert gene in df.columns

    def test_expression_values_positive(self):
        df = generate_expression_data(n_samples=50)
        gene_cols = [c for c in df.columns if c not in ("sample_id", "condition")]
        for col in gene_cols:
            assert (df[col] > 0).all()


class TestGeneratePathwayData:
    """Tests for generate_pathway_data."""

    def test_returns_dataframe(self):
        df = generate_pathway_data()
        assert isinstance(df, pd.DataFrame)

    def test_has_expected_columns(self):
        df = generate_pathway_data()
        expected = {"pathway", "enrichment_score", "p_value", "genes_in_pathway"}
        assert expected.issubset(set(df.columns))

    def test_pathway_count(self):
        df = generate_pathway_data()
        assert len(df) == 7

    def test_p_values_in_range(self):
        df = generate_pathway_data()
        assert (df["p_value"] > 0).all()
        assert (df["p_value"] <= 1).all()
