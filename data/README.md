# BCSA | Scene and acquisition inputs

Companion data for *BCSA: Budget-Constrained Scene-Aware Web Asset Acquisition for 3D Scene Assembly*.

This input-only release describes 128 fixed-layout scenes organized into 16 batches of eight. Each scene contains two replaceable targets and three fixed objects. The data support retrieval and budget allocation research. No human ratings, experiment logs, selected actions, completion outcomes or evaluation statistics are distributed.

## Quick start

Read the UTF-8 JSON and CSV files from the repository root. Python 3.10 or later with the standard library is sufficient for loading the frozen inputs.

~~~python
import csv
import json
from pathlib import Path

def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))

settings = load("config/budget_settings.json")
with open("candidates/semantic_scores.csv", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
scores = {(r["scene"], r["role"]): dict(p=float(r["p"]), u=float(r["u"]),
          use=bool(int(r["use"]))) for r in rows}
batch = {s: [scores[s, role] for role in ("role1", "role2")]
         for s in settings["batches"][0]}
assert len(scores) == 256 and len(batch) == 8
~~~

With the companion policy77.py on your Python import path, call allocate(batch, settings["primary"], joint=True) after importing allocate from policy77. Use joint=False for BCSA-L. Repeat in the supplied batch order. The full outcome replay script requires separate evaluation data and cannot run on these inputs alone.

## File guide

| File | Contents |
|---|---|
| scenes/scene_requests.json | Five role IDs, short queries and English requirements keyed by scene ID |
| scenes/scene_layouts.json | Ground anchors (XY in metres), dimensions, support, fixed IDs and scene parameters. A dimension axis of -1 selects the longest dimension |
| assets/local_catalog.csv | 551 searchable local entries, including 491 Kenney and 60 Poly Haven assets |
| assets/web_catalog.csv | 522 Poly Haven snapshot entries. Filter to in_search = 1 for the 462 eligible entries. The other 60 have local IDs prefixed with web_ |
| assets/fixed_assets.csv | Eight Kenney identifiers for fixed roles, in a separate ID namespace |
| candidates/candidate_pairs.json | One top local and one top Web candidate per target, before allocation |
| candidates/semantic_scores.csv | Frozen semantic features and adequacy estimates for 256 targets |
| config/scoring_parameters.json | Encoder, truncation length, fitted coefficients and eligibility rule |
| config/budget_settings.json | Ordered scene batches, budgets and attempt cost |

Join scene and role IDs across the request, layout, candidate and score files. Use local_id and web_id with their respective catalogs. Preserve case. Only role1 and role2 are replaceable. The budget resets for each batch. Each requested role costs one attempt, even on cache hits or transfer failures.

## Scoring

Encode the short query followed by a period, a space and the requirement. Encode candidate names separately using all-mpnet-base-v2 with masked mean pooling and L2 normalization. Rank by cosine similarity within each catalog, resolving ties by ascending ID. The columns a and b are the local and Web maxima. The Web option is eligible (use = 1) only if b > a.

For local_hit and web_hit, lowercase the short query and candidate name and extract runs matching [a-z]+. The hit is one when all distinct query tokens occur in the name. For cosine z and hit h, compute sigmoid(w0 + w1 * 5 * (z - 0.5) + w2 * h) using the three weights in file order. Columns p and u contain the frozen local and Web estimates. They are planning inputs, not human judgments. Use the supplied scores for exact allocation replay. Re-encoding can introduce numerical differences.

## Scope and attribution

Catalog sources are [Kenney](https://kenney.nl/assets) and [Poly Haven](https://polyhaven.com/models). No third-party models, textures, rendered images or encoder weights are bundled. Consult the original providers for asset access and reuse terms. The release does not support independent verification of human completion rates or statistical tests. SHA256SUMS lists the digests of the distributed files.
