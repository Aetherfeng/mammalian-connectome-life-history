# Project-wide instructions for Codex and contributors

## Project identity
This repository studies cross-species mammalian structural connectomes from MaMI and their associations with life-history, ageing, metabolic and ecological traits from AnAge and other documented public sources.

The project is exploratory but must remain scientifically auditable. Do not silently narrow, redefine, or replace the research question.

## Non-negotiable scope protections
1. Do not silently drop research dimensions (life-history, longevity, body size, metabolism, ecology, phylogeny, network topology, robustness, or TDA). If a dimension is infeasible, document the evidence and propose alternatives in `docs/DECISIONS.md`.
2. Do not silently reduce the species cohort, scan cohort, feature set, or planned analyses to make code run. Report the exact attrition at every stage and preserve an auditable exclusion table.
3. Do not replace species-level inference with scan-level pseudo-replication. Repeated scans are nested within species; the primary comparative unit is the species unless a justified hierarchical model is used.
4. Do not treat K-means parcels as named anatomical regions or infer functional labels from parcel IDs. They are data-driven connectivity parcels unless independent spatial registration and validation are performed.
5. Do not claim causality from cross-species observational associations.
6. Do not claim novelty before checking the literature and related datasets. In particular, MaMI-specific TDA analyses have been publicly reported (Zenodo record 23338764, October 2026); any TDA contribution must be differentiated from that work.
7. Do not upload third-party raw datasets to GitHub unless their license and redistribution terms explicitly permit it. Prefer download scripts, checksums, provenance metadata, and small derived examples where permitted.
8. Never fabricate missing values, taxonomic matches, scan metadata, citations, or results.

## Scientific Discovery Principle — Do Not Confuse Uncertainty with Worthlessness

This exploratory comparative neuroscience project seeks to discover, characterize and explain potentially meaningful biological patterns. For every candidate, make three independent judgments in the [research findings ledger](docs/RESEARCH_FINDINGS.md).

1. **Statistical support.** How strongly does the current dataset support the specific observation or association?
2. **Scientific interest.** What biological, methodological or evolutionary question does it raise?
3. **Publication readiness.** What precise manuscript claim can the evidence defend today? What would a stronger claim require?

Assign both grades separately and explain each in words.

- **A. Evidence grade** — Strong statistical support / Preliminary statistical support / Exploratory observation / Currently unsupported.
- **B. Scientific-interest grade** — High / Medium / Low.

High scientific interest can coexist with preliminary or absent statistical support. Publication readiness requires its own statement. Never derive one judgment mechanically from another.

### Mandatory rules

- Failure to pass global FDR never automatically implies low scientific interest. Report the full multiplicity context and preserve null findings.
- A change under sensitivity analysis triggers an investigation. Compare the affected estimates, populations and assumptions. Investigate influential species, taxonomic composition, measurement quality, scan resolution, covariate collinearity, model specification and alternative biological explanations. Record what each check shows, including unresolved questions. Merely calling the result unstable is insufficient.
- Investigate clusters enriched for a distinctive taxonomic group even when technical confounding remains plausible. Examine biological and acquisition explanations side by side.
- Retain nonlinear effects and interactions as candidate hypotheses. Report sample sizes by stratum or predictor level, leverage, range overlap and sparse regions.
- Require external validation for strong confirmatory claims. Keep exploratory observations eligible for investigation without it.
- Never present correlated indicators, overlapping cohorts or repeated scans as independent replications.
- Never silently discard a candidate. Preserve evidence, uncertainty, alternative explanations and the next discriminating experiment in the ledger. Append dated revisions with reasons when assessments change. Keep the full test record alongside the ledger.

## Required workflow
- At session start, read the project charter, decisions, progress, workflow and research findings ledger under docs/. Before closing an analysis, update the ledger for every new or changed candidate.

- Inspect the actual files and record their schemas before writing analysis code.
- Maintain a data inventory and provenance record in `data/README.md`.
- Preserve raw data unchanged; derived data go to ignored `data/processed/` or `results/`.
- Make scripts deterministic where possible; set and record random seeds.
- Every analysis must record: input versions/checksums, cohort definition, exclusions, parameters, software versions, and output paths.
- Keep a simple baseline before advanced methods.
- Compare weighted and binary network treatments only when scientifically justified; document thresholding and normalization.
- Handle missingness explicitly. Report variable-specific matched N, not only total N.
- Account for phylogenetic non-independence in comparative inference (e.g. PGLS or justified alternatives).
- Correct for multiple testing when conducting families of association tests.
- Separate confirmatory hypotheses from exploratory screens.

## Codex execution behavior
- Before changing project scope, inspect this file, `docs/PROJECT_CHARTER.md`, `docs/DECISIONS.md`, and the current Git history.
- Prefer additive, reversible changes. Do not delete or overwrite user work without explicit approval.
- Do not substitute toy data for real data without clearly labeling it as a test fixture.
- Do not report a task as complete unless the relevant files, tests, and outputs actually exist.
- If a download fails, record the error and provide a reproducible retry command; do not create placeholder data pretending to be downloaded.
- At the end of each work session, update `docs/PROGRESS.md` with completed work, evidence, blockers, and next actions.
- When a request is ambiguous, ask one focused question rather than making a consequential scope decision.

## Definition of done
A task is complete only when:
1. the implementation exists;
2. it has been tested or the untested status is explicit;
3. outputs and exclusions are traceable;
4. documentation is updated;
5. no protected scope was silently removed.
