
# Databricks PySpark Project – Flight Delays Analysis

This repository demonstrates a production‑ready structure for Databricks + PySpark projects. It includes:

- Real code in notebooks and reusable `src/` modules
- Sample Delta Lake (Bronze/Silver/Gold) pipeline
- Databricks Jobs JSON workflow definition
- CI/CD via GitHub Actions (lint + tests)
- Basic unit tests

## Quick Start

1. Import `notebooks/` into Databricks (Repos or Workspace)
2. Attach a cluster (Spark 3.x recommended)
3. Update `configs/paths.yaml` if needed
4. Run notebooks in order: 01 → 04

## Repository Structure

```
notebooks/                  # Databricks source notebooks (.py)
src/                        # Reusable PySpark modules
workflows/                  # Databricks job JSON
configs/                    # Paths, cluster, logging
tests/                      # pytest unit tests
.github/workflows/          # CI
README.md                   # This file
requirements.txt            # Local/CI deps
pyproject.toml              # Tooling configs
.gitignore
```

## Delta Lake Layers
- **Bronze**: raw ingestion to Delta
- **Silver**: cleaned & typed
- **Gold**: curated analytics (aggregations)

## CI
See `.github/workflows/ci.yml` to run lint & tests on push/PR.

## License
MIT (example)
