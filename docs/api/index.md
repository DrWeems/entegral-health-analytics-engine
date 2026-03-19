# API Reference

## `entegral.data.generators`

### `generate_variant_data(n_variants=500, seed=42, genes=None)`
Generate realistic sample genomic variant data.

### `generate_expression_data(n_samples=50, seed=42, genes=None)`
Generate sample gene expression data.

### `generate_pathway_data(seed=42)`
Generate sample pathway enrichment data.

---

## `entegral.analytics.statistics`

### `compute_fold_changes(expression_df, genes, ...)`
Compute fold changes between tumor and normal samples.

### `compare_expression(expression_df, gene, ...)`
Compare gene expression between conditions with t-test.

### `filter_variants(variants_df, chromosomes=None, genes=None, min_quality=0.0)`
Filter variant data based on criteria.
