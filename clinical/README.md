# Clinical review of AJSM publications, 2006–2025

[Word manuscript](AJSM_Manuscript.docx) · [Review tool](https://abhavgarde.github.io/AJSM-Topic-Review/) · [Six figures](figures) · [Trends and intervals](trends.csv)

## How to interpret the results

The primary analysis remains the 56-topic fit at commit 594c2d7. The exploratory clinical analysis uses the same 6,664 publications, saved embeddings and projection. No clustering or embedding model was refitted. Topic IDs retain their original numbering.

Two independent reviewers assessed labels and identified 63 transfers. A subsequent review of 80 additional titles and abstracts completed the redistribution of Topics 16 and 55. [Changes](changes.csv) distinguishes those placements from the initial reviewer decisions and records the 45 articles moved from Topic 30 to Topic 01, bringing systematic reviews and meta-analyses to 435. The [representative article review](representative_review.csv) records the disposition of all 46 flagged papers from the preceding sample at commit ddcd183. Of 33 mismatches, 28 moved to another group and 5 were unmatched. Of 13 borderline articles, 10 moved, 2 were unmatched and 1 remained in its group. Prior ranks refer to that earlier sample. The updated representatives were selected by cosine similarity after these decisions. A [follow-up review](replacement_review.csv) examined 35 flagged representatives as the rankings changed. Starting from commit 9d23960, each stage records the group and rank before that stage. Of these records, 22 transferred, 12 were unmatched and one stayed in its group. An additional systematic review brought Group 01 to 436. The 267 changes relative to the original model comprise 45 pooled articles, 129 other transfers and 93 unmatched records.

[All assignments](assignments.csv) retain the original model ID. Numeric clinical IDs other than −1 identify the 53 groups. Clinical ID −1 includes the 93 articles classified as Unmatched after review and 1,424 Unclustered articles from the original model. All 1,517 contribute to the denominator of annual publication shares. In the clinical count and share tables, column −1 combines these two sets. Only the latter 1,424 represent model noise.

[Clinical trends](trends.csv) use separate Benjamini–Hochberg corrections for linear, quadratic and negative binomial tests across the 53 groups. Slopes and confidence limits are percentage points per year. The recent and early columns are within-group fractions published in 2016–2025 and 2006–2009. [Domain counts](domains.csv) and [annual percentages](domains_annual.csv) use one [domain per group](../labels.csv) and include only the 5,147 grouped records (2,129 and 3,018 by decade). Domain comparisons are descriptive.

## Reproduction from the repository root

With the project dependencies installed, run the following commands against the saved files.

    python clinical/summarize.py
    python clinical/figures.py
    python clinical/review_page.py review.html

The optional command `python clinical/summarize.py --terms` additionally requires the original local corpus.jsonl, complete.npy and projection.npy under private/. It extracts class-based TF–IDF terms, ranks up to 15 articles nearest each clinical centroid, and calculates document NPMI, diversity and the 5-dimensional silhouette score using a 5,000-article sample for the latter. The review tool shows all 794 representatives and additional transfers into the 53 groups once each. Group 45 contains 14 articles, all displayed. Each other group has 15 representatives. Unmatched and unclustered records appear only in the data files. The original fit and its validation files remain in [results](../results).
