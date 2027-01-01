# AJSM clinical review

The source is the saved AJSM run at commit 594c2d7. The original labels, topic IDs, memberships, terms, trends and validation results remain in the model archive. The revised manuscript, tables and figures pair reviewed labels with the original model statistics. No model or statistical analysis was rerun.

## Reading the files

- [Labels](labels.csv) pairs the previous review labels with all 56 revised labels. The original and clinical counts are separate. Restructuring Topic 41 involved a label change with no specified PMID transfers.
- [Changes](changes.csv) lists 63 reviewer-directed changes and 80 proposed placements from the remaining articles in Topics 16 and 55. Filter by placement_source before accepting proposals. PMID 19270188 follows the injury epidemiology option. Nonoperative hip preservation is separate from hip surgery.
- [Assignments](assignments.csv) retains all 6,664 PMIDs, including the 1,424 originally unclustered articles. Join on PMID. To reconstruct the clinical view, start with results/assignments.csv and substitute clinical_id for the IDs listed in changes.csv. Numeric identifiers correspond to existing topic numbers. Text identifiers are descriptive categories outside the fitted model. The code other marks two records awaiting placement (18219051 and 17351119).
- [Figures](figures) reproduce the original model counts, slopes, shares and periods under reviewed names. The clinical counts include proposals and must not be paired with original slope estimates as though trends had been refitted.

The [review page](https://abhavgarde.github.io/AJSM-Topic-Review/) retains the original sample of 840 articles, displays transferred articles at their destinations and adds the 80 other articles from the two redistributed topics. No new centroids or rankings were calculated. Topics 42 and 45 remain distinct from 17. No unsupplied merger was applied.
