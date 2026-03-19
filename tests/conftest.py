"""Shared pytest fixtures for the entegral test suite."""

import pytest
import pandas as pd

from entegral.data.generators import (
    generate_variant_data,
    generate_expression_data,
    generate_pathway_data,
)


@pytest.fixture
def variants_df() -> pd.DataFrame:
    """Small variant dataset for testing."""
    return generate_variant_data(n_variants=100, seed=0)


@pytest.fixture
def expression_df() -> pd.DataFrame:
    """Small expression dataset for testing."""
    return generate_expression_data(n_samples=20, seed=0)


@pytest.fixture
def pathways_df() -> pd.DataFrame:
    """Pathway enrichment dataset for testing."""
    return generate_pathway_data(seed=0)
