<div align="center">

# 🧬 Entegral Health Analytics Engine

[![CI](https://github.com/DrWeems/entegral-health-analytics-engine/actions/workflows/ci.yml/badge.svg)](https://github.com/DrWeems/entegral-health-analytics-engine/actions/workflows/ci.yml)
[![Code Quality](https://github.com/DrWeems/entegral-health-analytics-engine/actions/workflows/code-quality.yml/badge.svg)](https://github.com/DrWeems/entegral-health-analytics-engine/actions/workflows/code-quality.yml)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)

**Comprehensive health analytics platform featuring genomic variant analysis, predictive modeling, statistical analysis, and interactive visualizations for biomedical research and clinical decision support.**

[Quick Start](#-quick-start) · [Features](#-features) · [Documentation](#-documentation) · [Contributing](#-contributing)

</div>

---

## ✨ Features

- **🔬 Genomic Variant Analysis** — Explore variant data across chromosomes, genes, and clinical significance levels
- **📈 Gene Expression Analysis** — Compare expression levels between normal and tumor samples with statistical testing
- **🧪 Pathway Enrichment** — Visualize enriched biological pathways with significance indicators
- **📊 Interactive Dashboards** — Built with Streamlit and Plotly for real-time data exploration
- **📥 Data Export** — Download filtered datasets as CSV for further analysis
- **🐳 Docker Ready** — Containerized deployment with health checks

## 📸 Dashboard Preview

The Genomics Data Explorer provides five interactive views:

| View | Description |
|------|-------------|
| **Overview** | Summary metrics, chromosome distribution, clinical significance breakdown |
| **Variant Analysis** | Scatter plots, gene-level counts, consequence distribution |
| **Gene Expression** | Box plots, heatmaps, fold-change analysis with t-tests |
| **Pathway Analysis** | Enrichment bar charts with p-value color coding |
| **Data Table** | Searchable raw data with CSV download |

## 🚀 Quick Start

### Prerequisites

- Python 3.10 or higher
- pip or conda

### Installation

```bash
# Clone the repository
git clone https://github.com/DrWeems/entegral-health-analytics-engine.git
cd entegral-health-analytics-engine

# Create a virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install the package in development mode
pip install -e ".[dev]"
```

### Run the Dashboard

```bash
streamlit run src/entegral/dashboard/app.py
```

The dashboard will open at `http://localhost:8501`.

### Run with Docker

```bash
docker build -t entegral-health .
docker run -p 8501:8501 entegral-health
```

## 🏗️ Project Structure

```
entegral-health-analytics-engine/
├── src/entegral/                # Main package
│   ├── __init__.py
│   ├── analytics/               # Statistical analysis modules
│   │   ├── __init__.py
│   │   └── statistics.py        # Fold changes, t-tests, variant filtering
│   ├── dashboard/               # Streamlit dashboard
│   │   ├── __init__.py
│   │   └── app.py               # Main dashboard application
│   └── data/                    # Data generation & loading
│       ├── __init__.py
│       └── generators.py        # Sample data generators
├── tests/                       # Test suite
│   ├── conftest.py              # Shared fixtures
│   ├── test_generators.py       # Data generator tests
│   └── test_statistics.py       # Statistics module tests
├── docs/                        # Documentation
│   └── guides/                  # Deployment & usage guides
├── scripts/                     # Deployment scripts
├── data/samples/                # Sample data files
├── notebooks/                   # Jupyter notebooks
├── .github/                     # GitHub Actions & templates
│   ├── workflows/
│   │   ├── ci.yml               # Testing & coverage
│   │   └── code-quality.yml     # Linting & type checking
│   └── ISSUE_TEMPLATE/
├── pyproject.toml               # Project configuration
├── requirements.txt             # Runtime dependencies
├── requirements-dev.txt         # Development dependencies
├── Dockerfile                   # Container configuration
├── CONTRIBUTING.md
├── CHANGELOG.md
├── CODE_OF_CONDUCT.md
└── SECURITY.md
```

## 🧪 Testing

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=src/entegral --cov-report=term-missing

# Run specific test file
pytest tests/test_generators.py -v
```

## 🔧 Development

### Code Quality

```bash
# Format code
black src/ tests/ --line-length 99
isort src/ tests/ --profile black --line-length 99

# Lint
flake8 src/ tests/ --max-line-length=99
mypy src/entegral/ --ignore-missing-imports

# Set up pre-commit hooks
pre-commit install
```

### Using the Library Programmatically

```python
from entegral.data.generators import generate_variant_data, generate_expression_data
from entegral.analytics.statistics import compute_fold_changes, compare_expression

# Generate sample data
variants = generate_variant_data(n_variants=1000)
expression = generate_expression_data(n_samples=100)

# Analyze expression
genes = ["BRCA1", "TP53", "EGFR"]
fold_changes = compute_fold_changes(expression, genes)
print(fold_changes)

# Compare specific gene
result = compare_expression(expression, "BRCA1")
print(f"Fold change: {result['fold_change']:.2f}x, p={result['p_value']:.4f}")
```

## 📖 Documentation

- [Quick Start Guide](docs/guides/QUICKSTART.md)
- [Deployment Guide](docs/guides/DEPLOYMENT_GUIDE.md)
- [Contributing Guidelines](CONTRIBUTING.md)
- [Changelog](CHANGELOG.md)

## 🤝 Contributing

Contributions are welcome! Please read our [Contributing Guidelines](CONTRIBUTING.md) and [Code of Conduct](CODE_OF_CONDUCT.md) before getting started.

## 📄 License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [Streamlit](https://streamlit.io/) for the interactive web framework
- [Plotly](https://plotly.com/) for beautiful visualizations
- [Pandas](https://pandas.pydata.org/) and [NumPy](https://numpy.org/) for data manipulation
- [SciPy](https://scipy.org/) for statistical analysis

---

<div align="center">

Made with ❤️ by [DrEWO](https://github.com/DrWeems)

</div>
