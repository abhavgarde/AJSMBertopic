# Twenty years of sports medicine research in AJSM

This project analyzes English-language publications with abstracts in *The American Journal of Sports Medicine* (AJSM), by journal issue year from 2006 through 2025. The PubMed snapshot is dated December 29, 2026. It contains **6,664 eligible articles**. The cohort represents indexed publications meeting the criteria, not the entire journal or the wider field.

[Figure atlas](results/atlas.pdf) · [Screening ledger](results/screen.csv) · [Annual counts](results/annual.csv) · [Trends](results/trends.csv) · [Representative PMIDs](results/representatives.csv) · [Methods audit](METHODS.md)

![Selection of publications](results/01_flow.png)

## Reproduce the snapshot

Use Python 3.12, bash and curl. The environment was frozen on Apple Silicon. Run from the repository root in a clean checkout.

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
bash run.sh
```

The first run contacts NCBI and Hugging Face. Abstracts, XML, embeddings, token caches and the Microsoft model stay in the ignored private directory. Do not publish that directory. The search manifest contains both original PMID lists. Collection reuses these lists and checks each fetched batch. PubMed metadata can change. Compare the regenerated ledger with Git before interpreting differences. To conduct a fresh search, move results/search.json aside in a separate clean checkout. Update snapshot assertions, labels and the flow diagram for a new cohort.

The reported run used CPU inference. Hardware and package changes can shift clusters despite fixed seeds. Topic numbers are local to a fit. Inspect the top terms and five central articles per topic before reusing the proposed labels. Two reviewers should independently assess the labels and domains, document disagreements and adjudicate them before submission. The presented labels are provisional.

## Reading the results

- [Annual shares](results/shares.csv) use all eligible articles per year, including unclustered articles (topic −1). Slopes are **percentage points per year**. Stable means the adjusted test did not detect a linear change.
- [Within-topic periods](results/05_periods.pdf) show how a topic's own publications are spread across five four-year periods. [Clinical domains](results/06_domains.pdf) use only clustered articles.
- [Parameter sensitivity](results/sensitivity.csv) compares clusterings with the adjusted Rand index (ARI) including noise. [Window sensitivity](results/window_check.csv) pairs full-input and truncated assignments by PMID.
- [MeSH network](results/mesh.net) is a Pajek file suitable for VOSviewer. [Coverage](results/mesh_coverage.csv) documents indexing. It is a separate descriptor analysis.
- All six main figure designs from the arthroplasty paper and the four overlapping designs from the Spine Deformity paper are adapted for AJSM. Cross-journal specialization plots from the pooled spine repository require multiple journals and have no single-journal interpretation.
