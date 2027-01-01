# Twenty years of sports medicine research in AJSM

This project analyzes English-language publications with abstracts in *The American Journal of Sports Medicine* (AJSM), by journal issue year from 2006 through 2025. The PubMed snapshot is dated December 29, 2026. It contains **6,664 eligible articles**. The cohort represents indexed publications meeting the criteria, not the entire journal or the wider field.

## Clinical review

[Revised manuscript](clinical/AJSM_Manuscript.docx) · [Interactive review](https://abhavgarde.github.io/AJSM-Topic-Review/) · [Reviewed labels](clinical/labels.csv) · [Article changes](clinical/changes.csv) · [All assignments](clinical/assignments.csv) · [Updated figures](clinical/figures)

The primary analysis retains all 56 model topics. The [clinical analysis](clinical/README.md) combines the two systematic review topics and redistributes Topics 16 and 55. It includes 5,166 articles across 53 groups. The 74 articles unmatched after clinical review and 1,424 originally unclustered articles remain in the annual denominators. Of these groups, 11 were Emerging, 27 Stable and 15 Cold. [Clinical trends](clinical/trends.csv) and [domain counts](clinical/domains.csv) are reported separately from the original model.

## Original model outputs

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

The reported run used CPU inference. Hardware and package changes can shift clusters despite fixed seeds. Topic numbers are local to a fit. The original five-record extracts and working labels are archived below. See the clinical review for the 15-record sample per topic and updated labels.

## Reading the results

- [Annual shares](results/shares.csv) use all eligible articles per year, including unclustered articles (topic −1). Slopes are **percentage points per year**. Stable means the adjusted test did not detect a linear change.
- [Within-topic periods](results/05_periods.pdf) show how a topic's own publications are spread across five four-year periods. [Clinical domains](results/06_domains.pdf) use only clustered articles.
- [Parameter sensitivity](results/sensitivity.csv) compares clusterings with the adjusted Rand index (ARI) including noise. [Window sensitivity](results/window_check.csv) pairs full-input and truncated assignments by PMID.
- [MeSH network](results/mesh.net) is a Pajek file suitable for VOSviewer. [Coverage](results/mesh_coverage.csv) documents indexing. It is a separate descriptor analysis.
- All six main figure designs from the arthroplasty paper and the four overlapping designs from the Spine Deformity paper are adapted for AJSM. Cross-journal specialization plots from the pooled spine repository require multiple journals and have no single-journal interpretation.

## What the first run shows

The complete-input model grouped 5,240 articles into 56 topics and left 1,424 unclustered (21.4%). Twelve topics increased in share and met the recency threshold, 16 declined, and 28 showed no statistically detectable linear trend. No increasing topic fell below the recency threshold. The largest increases included evidence syntheses (+0.57 percentage points per year) and hip arthroscopy (+0.54). These labels describe clusters that may combine study design, anatomy and reporting style.

**The topic solution is sensitive to modeling choices.** Eight configurations yielded 17–56 topics. The first-window comparison placed 3,418 articles in a single cluster, found 18 clusters overall, and had ARI 0.155 versus the primary model. The primary solution had mean document NPMI 0.214, top-term diversity 0.646 and reduced-space silhouette 0.512. Count and share models agreed on 50 of 56 classifications. These checks support independent clinical review and further theme-level sensitivity testing before manuscript submission.

[Downloadable offline explorer](results/explorer.html) · [Labeled topic summary](results/topic_summary.csv) · [Six model disagreements](results/model_disagreements.csv) · [Reviewer worksheet](results/review_template.csv) · [Proposed labels](labels.csv)

Open the downloaded HTML file in a browser. The explorer works offline except for its PubMed links. Numeric topic IDs begin at zero. Do not interpret the topic counts as a definitive taxonomy.
