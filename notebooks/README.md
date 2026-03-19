# Notebooks

This directory contains Jupyter notebooks for exploratory data analysis
and examples.

## Getting Started

```bash
pip install jupyter
jupyter notebook
```

Notebooks should import from the `entegral` package:

```python
from entegral.data.generators import generate_variant_data
from entegral.analytics.statistics import compute_fold_changes
```
