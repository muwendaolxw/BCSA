# BCSA

**Budget-Constrained Scene-Aware Web Asset Acquisition for 3D Scene Assembly**

BCSA allocates a shared acquisition budget across scenes. It estimates how replacing one target affects the value of replacing another and selects a combination of plans by dynamic programming.

## Repository

- [Code](code/README.md) contains the BCSA and BCSA-L allocation routine and a synthetic example.
- [Data](data/README.md) contains scene descriptions, layouts, asset catalogs, candidate scores and budgets for 128 scenes.
- [Overview](figures/overview.pdf) and [framework](figures/framework.pdf) illustrate the method.

## Quick start

Run the example from the repository root with Python 3.10 or later.

    python code/example.py

The example runs without downloads or external packages. The release covers allocation from precomputed inputs. Human ratings, experimental logs, outcome tables and third-party 3D models are excluded.
