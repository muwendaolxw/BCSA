# BCSA allocation core

This directory contains the standalone two-target allocation routine for *BCSA: Budget-Constrained Scene-Aware Web Asset Acquisition for 3D Scene Assembly*.

Run the synthetic example from this directory with Python 3.10 or later. No packages, network access or dataset are required.

    python example.py

## Interface

Import allocate from policy77. Pass an ordered dictionary mapping scene IDs to two role dictionaries, an integer budget of zero or more attempts, and the joint flag. Each role supplies local adequacy p, Web adequacy u and a Boolean eligibility flag use. The caller supplies these inputs before allocation.

The returned mask is 0 for keeping both local assets, 1 for replacing the first, 2 for replacing the second and 3 for replacing both. Each requested role costs one attempt.

For each selected role let x = u - p, and otherwise x = 0. BCSA-L uses p2*x1 + p1*x2. BCSA adds x1*x2. Both can select pairs. Dynamic programming maximizes total gain across the batch. Equal final gains favor lower cost. Preserve scene order for deterministic tie handling.

In the example BCSA spends both attempts on A. BCSA-L splits them across A and B. This is a synthetic illustration of the interaction term.

The release covers allocation only. It excludes candidate retrieval, score estimation, downloads, rendering, human ratings and outcome analysis.
