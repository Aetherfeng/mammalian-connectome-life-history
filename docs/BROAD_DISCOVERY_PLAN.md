# Phase 3 — Broad Discovery Across Mammalian Connectomes and Traits

## Purpose

Expand the project from a narrow lifespan-focused screen into a broad, auditable comparative atlas of mammalian connectome organization and biological traits.

This is a discovery framework, not a license to search indefinitely for small p-values. All planned variables, endpoints, sample sizes, exclusions, and test families must be recorded. Exploratory findings must be labeled as exploratory and independently checked before being presented as confirmatory.

## Core question

How do mammalian structural connectome features covary with life history, physiology, ecology, and evolutionary history?

## A. Biological trait domains

### A1. Life history and ageing
Candidate traits (subject to source coverage and definition audit):
- Maximum recorded longevity
- Age at sexual maturity
- Gestation length
- Weaning age
- Litter size
- Birth mass
- Adult mass
- Reproductive interval / generation time where available
- Ageing-rate measures such as mortality-rate doubling time, only where coverage supports meaningful inference

Primary source: AnAge. Record field definitions, data-quality codes, sample sizes, and source versions. Do not treat maximum recorded lifespan as average life expectancy.

### A2. Physiology and metabolism
Candidate traits:
- Basal metabolic rate
- Body mass
- Brain mass / brain volume where independently available and comparable
- Body temperature where coverage and measurement comparability are adequate
- Other well-defined physiological measures from traceable sources

### A3. Ecology and behavior
Candidate traits:
- Activity timing: diurnal, nocturnal, crepuscular, cathemeral
- Diet composition and dietary breadth
- Habitat / substrate use: terrestrial, arboreal, aquatic, fossorial, etc.
- Social group size or social-system proxies
- Home-range / geographic-range measures
- Migratory behavior where reliable data exist
- Foraging and trophic traits

Candidate sources include EltonTraits and PanTHERIA. Add other databases only after checking their provenance, taxonomic coverage, licenses, and definitions. Avoid combining superficially similar fields with incompatible definitions.

### A4. Evolution and taxonomy
- Taxonomic order/family as descriptive grouping variables
- A dated, versioned mammalian phylogeny
- Posterior-tree uncertainty where available
- Domestication status and wild/domestic taxonomic distinctions, with explicit rules

Phylogenetic relatedness is a dependence structure to model, not merely another ordinary trait.

## B. Connectome feature domains

Preserve and extend the existing feature families:
- Integration: global efficiency, path length and related measures
- Segregation: clustering, modularity and community structure
- Hubs: degree/strength distributions, centralization, betweenness
- Spectral structure: Laplacian eigenvalues, spectral gap and spectral entropy
- Higher-order topology: H0/H1 persistence summaries and curves
- Robustness: random failure and multiple targeted attack strategies
- Network density and weight distribution
- Scan-to-scan reliability and resolution/preprocessing sensitivity

Do not add metrics merely to inflate the feature count. Each feature needs a definition, implementation, parameter record, and interpretation note. Distinguish node attacks from edge attacks and report the attack ordering rule.

## C. Discovery matrix

Build a machine-readable trait-by-feature matrix. For every pair, record:
- Trait and feature names, definitions, units and sources
- Available species N and missingness
- Scan-to-species aggregation rule
- Expected confounders
- Model family and test family
- Whether the pair is pre-specified or exploratory
- Whether the pair is eligible for formal inference or descriptive screening only

Do not assume all combinations are equally meaningful. Rank hypotheses by biological rationale, coverage, measurement quality, and feasibility before interpreting results.

## D. Statistical workflow

For continuous traits:
1. Descriptive plots and distributions
2. Spearman or other robust unadjusted association as a descriptive screen
3. Covariate-adjusted regression with justified transformations
4. PGLS / phylogenetic mixed model, with model diagnostics
5. Sensitivity to alternative phylogenetic trees, where available
6. Influence analysis and leave-one-clade-out checks
7. Multiple-testing correction within predeclared families and a clearly labeled global exploratory family

For categorical traits:
1. Report group sizes and imbalance
2. Use suitable regression or permutation procedures
3. Account for phylogenetic dependence
4. Avoid group comparisons with very small or highly unbalanced groups unless explicitly descriptive

For all models:
- Report effect sizes, confidence intervals, exact N, and adjusted p/q values.
- Inspect residuals, leverage, collinearity, and influential species.
- Do not interpret a change in coefficient after PGLS as proof that phylogeny alone caused the original association; covariate sets, sample changes, and model assumptions can also matter.
- Do not describe non-significance as proof of no relationship.

## E. Candidate biological questions

These are hypotheses to test, not established findings:
1. Is longevity associated with network robustness under random and targeted node/edge damage?
2. Does longevity covary with higher-order topology beyond conventional graph metrics?
3. Are metabolic traits associated with network integration or connection density?
4. Do activity-time categories differ in network segregation or spectral organization?
5. Is dietary breadth associated with network integration, modularity, or hub distribution?
6. Are sociality proxies associated with network modularity or hub organization?
7. Do reproductive pace and developmental timing covary with network organization?
8. Do aquatic, arboreal, fossorial, and terrestrial lineages show different network organization after phylogenetic adjustment?
9. Are associations consistent across clades, or driven by one major lineage?
10. Do TDA features add reproducible information beyond conventional graph metrics and existing MaMI TDA work?

Do not assume a directional effect when the biological mechanism is ambiguous. For each hypothesis, record plausible alternative explanations.

## F. Prioritization

Prioritize candidate analyses using four independent dimensions:
- Biological rationale
- Number of matched species and group balance
- Trait measurement quality
- Robustness to phylogeny, body/brain size, scan replication and preprocessing

A candidate with a high unadjusted correlation but poor coverage or unstable model behavior should not automatically outrank a modest but well-supported association.

## G. Required outputs

- `trait_inventory.csv`: every candidate trait, source, definition, unit, coverage and quality notes
- `feature_dictionary.csv`: feature definitions, parameters and implementation references
- `trait_feature_matrix.csv`: all candidate pairs and analysis status
- `coverage_report.md`: variable-specific species N, missingness and group balance
- `discovery_results.csv`: complete results, including null results and adjusted p/q values
- `model_diagnostics/`: residual, influence, collinearity and phylogenetic diagnostics
- `figures/`: coverage maps, distributions, association heatmaps and selected diagnostic plots
- `discovery_report.md`: methods, results, caveats and prioritized follow-up hypotheses

## H. Guardrails

- Species remains the primary comparative unit; repeated scans are nested within species.
- Never silently drop species, traits, feature families, clades, or analysis branches.
- Do not select only significant pairs for reporting.
- Keep confirmatory and exploratory families separate.
- Do not infer causation, adaptation, cognition, or functional brain-region labels from these observational network associations.
- Treat data-driven MaMI parcels as unlabeled connectivity parcels unless independently registered to validated anatomical atlases.
- Review the existing MaMI TDA dataset and papers before claiming novelty.
- Do not upload raw third-party data to GitHub without explicit redistribution permission.
- All scope reductions require a documented decision and user approval.

## I. Execution order

1. Complete Phase 2 scientific audit (TDA filtration, robustness endpoints, scan reliability, phylogenetic-tree uncertainty).
2. Build the trait inventory and source provenance.
3. Match all trait sources to the frozen MaMI species crosswalk; retain ambiguous and unmatched taxa in audit outputs.
4. Produce the coverage report before modeling.
5. Extract/validate any additional network features.
6. Run the predeclared broad discovery matrix.
7. Perform phylogenetic and sensitivity analyses.
8. Rank candidate findings for independent validation and focused follow-up studies.
