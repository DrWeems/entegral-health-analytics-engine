# Sample Data

This directory contains sample data files for testing and demonstration.

The dashboard generates synthetic genomics data at runtime using the
`entegral.data.generators` module. Place any external sample files here.

## Generating Sample Data

```python
from entegral.data.generators import generate_variant_data

variants = generate_variant_data(n_variants=1000)
variants.to_csv("data/samples/variants.csv", index=False)
```
