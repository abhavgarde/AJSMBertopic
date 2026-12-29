# Retrieval and analysis decisions

## Reference audit

[Rohan's collection code](https://github.com/rohanpa27/joa-bertopic-analysis/blob/ce3a001f0a6c6bde54fabdf67ad53ce904d93deb/src/01_data_collection/fetch_pubmed.py) searches PubMed through Entrez, combining the journal abbreviation and both ISSNs with publication-date blocks, English and abstract filters. It fetches publication XML and removes duplicate PMIDs. [Preprocessing](https://github.com/rohanpa27/joa-bertopic-analysis/blob/ce3a001f0a6c6bde54fabdf67ad53ce904d93deb/src/02_preprocessing/preprocess.py) repeats PMID deduplication, filters publication types and years, and joins cleaned titles and abstracts. It does not systematically detect different PMIDs for a single article.

The supplied JOA paper and [reproduction notes](https://github.com/rohanpa27/joa-bertopic-analysis/blob/ce3a001f0a6c6bde54fabdf67ad53ce904d93deb/docs/REPRODUCIBILITY.md) describe 10,626 records, zero repeated PMIDs, 17 publication-type exclusions, 12 short abstracts and 10,597 retained. The code applies both 50 words and 200 characters to the combined document. Its cleaning also removes some inline terms. The AJSM comparison uses whitespace-normalized text, so it tests the length thresholds without reproducing every cleaning substitution. JOA included partial 2026 descriptively. Its corrected trend model ends in 2025.

[Samer’s repository](https://github.com/samersalman/spine-literature-bertopic/tree/caba8eb42f104b1bbd13dbac244744b552e0923f) pools six journals and removes duplicate PMIDs during collection and processing. The [supplied article](https://doi.org/10.1007/s43390-026-01534-4) analyzes Spine Deformity alone. Its 29-topic solution is specific to that corpus.

## AJSM screening

The exact ESearch strings, translations and ID lists are in [search.json](results/search.json). The two blocks returned 3,378 and 4,397 hits. PubMed can match both electronic and print publication dates, so date blocks can overlap. Deduplicating before EFetch removed 93 repeated IDs. We searched without language or abstract filters to make those exclusions visible. PubMed translated the ISSN terms to All Fields. Every unique record passed the independent NLM journal check (7609541), issue-year and English checks. No indexing-date fallback was needed.

We joined all AbstractText elements without their XML labels, preserved inline text and normalized whitespace. Of 7,682 records, 998 lacked abstract text. The publication-type screen then removed 16 published errata and one comment. The full exclusion list is in screen.py. Two more abstracts had fewer than 50 words. Applying the combined-document thresholds at that stage yielded the same eligible set. Reviews and basic science were eligible.

[PMID 19841140](https://pubmed.ncbi.nlm.nih.gov/19841140/) and [PMID 28075145](https://pubmed.ncbi.nlm.nih.gov/28075145/) share DOI 10.1177/0363546509351481, issue year and normalized title, with near-identical abstracts. We retained the earlier PMID. Title matches alone were flagged for review without automatic exclusion. All final DOIs are present and unique. Distinct articles reporting overlapping patient populations are separate publications.

## Modeling

We used the abstract-only Microsoft BiomedBERT checkpoint formerly named PubMedBERT, pinned in weights.sh. Inputs combine title and abstract. Of 6,664 inputs, 2,609 exceeded 512 tokens including special tokens. Truncation would disproportionately affect later years. After inspecting lengths and before fitting topics, we selected complete inputs as primary. We split after 510 content tokens, added special tokens, mean-pooled nonpadding states, normalized each 768-dimensional window, weighted by content length and normalized the sum. A first-window-only fit assesses sensitivity. No article was removed for exceeding 512 tokens.

UMAP uses cosine distance, 10 neighbors, five dimensions, minimum distance zero and seed 42. HDBSCAN uses minimum cluster size 20, five samples and excess of mass. Settings were borrowed from JOA without optimizing on AJSM. Noise stays unassigned. BERTopic c-TF-IDF uses English and project stopwords, unigrams and bigrams. We report direct term weights without KeyBERT or MMR reranking. Five representative PMIDs per topic are nearest to its mean embedding by cosine similarity. Inspection of these records and clinician validation remain important. The MeSH analysis omits selected common descriptors listed in mesh.py and uses the 60 most frequent remaining terms.

OLS uses the 20 annual shares, including zero-count years, with conventional 95% intervals. Benjamini–Hochberg correction is applied across topics separately for linear, quadratic and negative binomial tests. Positive slopes with q < 0.05 are Emerging when at least 60% of topic articles appeared in 2016–2025 and Hot otherwise. Significant negative slopes are Cold. We also fit NB2 models with log annual eligible output as offset and a moment estimate of dispersion from Poisson residuals, and repeat adjustment for topics with at least 50 publications. These retrospective comparisons describe publication patterns and cannot establish causal changes in clinical practice.

## Review and reporting safeguards

Each of the 7,682 XML records carried print ISSN 0363-5465 or electronic ISSN 1552-3365. There were no repeated normalized titles or exact normalized abstracts in the final cohort. The later decade accounted for 3,830 of 6,664 articles (57.5%). Consider this background proportion when interpreting the 60% emerging threshold.

Use separate copies of [the blank worksheet](results/review_template.csv) for independent reviewers. It contains keywords and article links without suggested labels. Resolve differences before consulting trends, retain the original worksheets separately, and version the final mapping. Domain groupings are interpretive. No independent reviewer agreement has been measured.

Document NPMI is calculated over pairs of the top ten topic terms using document-level occurrence after the same vectorizer preprocessing. A pair with zero joint occurrence receives −1. This differs from sliding-window coherence. Silhouette uses Euclidean distances in five UMAP dimensions excluding noise. ARI includes noise as one label. Neither metric validates a clinical interpretation.
