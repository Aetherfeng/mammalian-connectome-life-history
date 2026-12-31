# Phase 4 · Deep Discovery

Phase 3 retained unchanged. All tests are exploratory. See phase4/manifest.json for hashes, versions and outputs, phase4/logs for run records, docs/RESEARCH_FINDINGS.md for interpretation. Public figures and aggregate tables are in phase4/summary. Detailed per-species outputs stay local in results/p4.

## Reproduction

After reproducing Phase 3, use the Phase 2 environment plus igraph 1.0.0, texttable, scikit-learn and threadpoolctl. See manifest for versions. Set MKL_NUM_THREADS and OPENBLAS_NUM_THREADS to 1. From the repository root make results/p4, then run these Python commands. First four jobs can run concurrently.

~~~text
python phase4/nulls.py full
python phase4/topology.py
python phase4/damage.py
python phase4/thin.py
python phase4/predict.py
python phase4/diagnose.py
python phase4/analysis.py
python phase4/checks.py
python phase4/figures.py
python phase4/verify.py
python phase4/package.py
~~~

Seed 41031 plus alphabetical scan index for A, plus 1000 for E, plus 3000 for thinning. Independent processes per scan. Biological inference uses scan averages within the Phase 3 binomial. All 225 scans contribute scan outputs, 92 matched taxa are eligible. No cross-scan inference. No outcome-dependent resampling. Exploratory menu chosen during this phase, not preregistered.

## Estimation

Network responses standardized on the available cohort. Same log transformations, trait eligibility (minimum 15 and binary minority 5), mass and BR adjustments with self-control exceptions and Brownian covariance as Phase 3. For B the focal traits are metabolic W, basal oxygen use, temperature and bat status. The bat contrast in C has separate controls. Two-sided classical t intervals. models.csv preserves 3026 rows with exclusions, including unestimated rows. q_phase4 is BH over all 2578 estimable regression tests together, q_family within each route, never pooled with Phase 3. The 332 global flags include dependent comparisons and unadjusted bat contrasts. Do not count them as independent discoveries. Equivalent tests may recur across routes. Follow-up thinning, influence, clustering, attack summaries and prediction comparisons are descriptive, with no new P values.

## A · Null networks

100 independent draws per scan per model after a five-draw pilot. Density uses uniform simple G(n,m). Degree uses igraph simple rewiring from the observed graph with 5m attempted switches, asserting exact degrees. Mixing is not proven. Weight shuffles the observed positive weights on fixed edges. Measure global and mean local clustering and degree assortativity on the first two, strength CV, maximum strength and degree-strength correlation on the third. nulls.csv records observed minus simulated mean, simulation SD, Z and empirical midrank. A percentile of 1 is finite simulation resolution. Nine Z scores per scan, 342 estimable trait tests. No per-draw graph archives. Seeded reconstruction is available.

## B · Topology

100/200/300 nodes have 216/225/216 exact scan matches. Nine unmatched names at each side resolution stay unresolved. Positive edges enter a flag complex with tied descending maximum rank divided by positive edge count or 1 − log(1+w)/log(1+max w). GUDHI edge collapse, expansion to triangles, F2. Keep positive persistence bars including infinite endpoints. Descriptors cap open intervals at 1, with no absent edge insertion. Entropy uses natural logs of normalized capped lengths. Keep 101 Betti samples per dimension. These endpoints differ from Phase 3. The post hoc 200-node control samples 4000 integer edge-weight units without replacement ten times per scan using multivariate hypergeometric draws. It matches total edge weight, not spatial sampling or preprocessing. Compare rank H1 maximum on 216 common scans. All diagnostic slopes use log mass and log BR, with separate leave-one-taxon, joint quality/density and strict-key checks. Strict-key diagnostics retain original aggregation.

## C and D · Bats and latent organization

Contrast bats against other taxa on each feature. OLS separately with no controls, density, BR, or DTI resolution, then joint log mass, log BR, density, SNR and resolution. Also raw and joint Brownian PGLS. No self-adjustment for density. Ward k=3 partitions compare original 28 nonduplicate Phase 3 features, residualized features after joint controls, alternative edge threshold and expanded space. Within-bat cluster differences are scaled by all-species SD. A single bat clade cannot identify independent evolutionary transitions.

Spearman matrix of all 154 columns including the 29 originals. PCA retains 140 nonconstant columns, mean fills missing standardized entries only for ordination. SVD axes 1–5 screened against all eligible traits. Bootstrap species 200 times with fixed scaling, recenter, match absolute loading cosines to first ten axes by optimal assignment. Descriptive stability, no phylogenetic resampling. Secondary check greedily removes absolute Pearson correlations >=0.995 in input order. Correlated TDA families remain overrepresented. PCA never enters prediction.

## E · Damage

21 steps from 0 to 100%, recompute initial degrees of each 5% batch. Remove highest-degree nodes or edges ranked by endpoint degree product, ties randomized. Compare one targeted trajectory and three random permutations per attack type. Undirected binary efficiency divides by original 200 × 199 including failed nodes as zero. Giant and second component fractions divide by 200. Per trajectory normalize AUC by baseline. First half-loss grid point and first maximum of second component are operational breakpoints, not exact percolation thresholds. Curves and summaries average random runs then scans. Random repeats and 5% steps limit precision.

## F · Prediction

11 continuous outcomes, natural log except Kelvin. Compare log mass, log BR and order indicators against adding the 18 traditional graph features, eight Phase 3 TDA plus 12 new 200-node descriptors, or nine null Z features separately. Ridge penalty chosen from 0.1, 1, 10, 100, 1000 by summed inner squared error. Five shuffled outer and four shuffled inner folds by species, separately leave one order out with four disjoint inner order groups. Fit category dictionary, centering, mean filling, constant removal and scaling within training folds. Unknown orders use all-zero dummy inputs before scaling. Pooled out-of-fold R² relative to overall outcome mean, MAE on modeled scale, Spearman rank score. Positive MAE gain means improvement. Not external validation. Split indices 0–3 denote inner folds, 4 outer. No hyperparameter selection using outer performance.
