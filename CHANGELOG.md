# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.0] - 2026-03-19

### Added

- Initial project structure with `src/entegral/` layout
- **Genomics Data Explorer Dashboard** — interactive Streamlit application
  - Overview page with summary metrics
  - Variant analysis with filtering and scatter plots
  - Gene expression comparison with box plots and heatmaps
  - Pathway enrichment visualization
  - Raw data explorer with search and CSV export
- **Data generators** (`entegral.data.generators`)
  - `generate_variant_data()` — realistic genomic variant samples
  - `generate_expression_data()` — gene expression datasets
  - `generate_pathway_data()` — pathway enrichment results
- **Analytics module** (`entegral.analytics.statistics`)
  - `compute_fold_changes()` — tumor vs normal fold change analysis
  - `compare_expression()` — statistical comparison with t-tests
  - `filter_variants()` — flexible variant filtering
- Test suite with pytest (generators and statistics)
- CI/CD pipeline (GitHub Actions for testing and code quality)
- Docker support with Dockerfile
- Comprehensive documentation (README, deployment guide, quickstart)
- Pre-commit configuration (Black, isort, flake8, mypy)
- Issue and PR templates
- Community health files (CODE_OF_CONDUCT, SECURITY, CONTRIBUTING)

[0.1.0]: https://github.com/DrWeems/entegral-health-analytics-engine/releases/tag/v0.1.0
