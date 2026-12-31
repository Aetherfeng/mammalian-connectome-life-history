# Project Charter

## Working title
Mammalian Connectome Organization and Life-History Traits

## Main research question
Across mammalian species represented in MaMI, are structural connectome organization features associated with longevity and other life-history traits after accounting for body/brain size, phylogenetic relatedness, data quality, and repeated scans?

## Scientific discovery
Discover, characterize and explain potentially meaningful patterns across species. Follow the [Scientific Discovery Principle](../AGENTS.md#scientific-discovery-principle--do-not-confuse-uncertainty-with-worthlessness). Assess evidence, scientific interest and publication readiness independently. Preserve null results, competing explanations and unresolved candidates in the [research findings ledger](RESEARCH_FINDINGS.md). Require external validation before strong confirmatory claims.

## Research dimensions to preserve
- Longevity and ageing (maximum recorded lifespan, ageing-rate variables where available)
- Body size and brain size
- Metabolic traits
- Reproductive and developmental life history
- Ecological traits (only after data provenance and overlap are verified)
- Network organization: integration, segregation, hubs, modularity, path structure, spectral descriptors
- Network robustness and perturbation response
- TDA / higher-order topology, positioned against existing MaMI TDA work
- Sensitivity to scan replication, preprocessing, thresholds, and species matching

These are research dimensions, not a promise that every variable will be analyzable. Feasibility decisions must be explicit and evidence-based.

## Primary unit and cohort
The primary comparative unit is species. MaMI contains 225 scans from 124 species, so repeated scans must be identified and handled. The project must publish:
- scan-level inventory;
- species-level inventory;
- exact matching crosswalk;
- exclusion/ambiguity log;
- variable-specific analysis N.

## Core hypotheses (provisional)
H1. Connectome integration/segregation features vary with mammalian life-history traits.
H2. Some associations remain after controlling for body/brain size and phylogeny.
H3. Network robustness profiles may contain information not captured by static global graph metrics.
H4. Higher-order topology may add reproducible information beyond conventional graph metrics, but novelty must be evaluated against the 2026 MaMI TDA dataset and related publications.

## Expanded discovery scope

The project is not restricted to longevity. Phase 3 will systematically evaluate candidate associations across four biological domains: (1) life history and ageing, (2) physiology and metabolism, (3) ecology and behavior, and (4) taxonomy/evolutionary context. Candidate sources include AnAge, EltonTraits and PanTHERIA, subject to field-definition, licensing, taxonomic matching and coverage audits. See [BROAD_DISCOVERY_PLAN.md](BROAD_DISCOVERY_PLAN.md) for the full trait-feature matrix and statistical workflow.

The discovery screen must retain null results and report variable-specific N, effect sizes, uncertainty and multiple-testing correction. Exploratory screens must be distinguished from confirmatory hypotheses. Coverage and measurement quality are part of prioritization; a high unadjusted correlation alone is not sufficient.

## Analysis hierarchy
1. Data audit and descriptive analysis.
2. Reproduction of selected published MaMI network metrics.
3. Species-level association baselines.
4. Phylogenetically informed comparative models.
5. Robustness / perturbation analysis.
6. TDA and other advanced features, with explicit novelty review.
7. Sensitivity and replication analyses.

## Guardrails
- No causal language for observational comparative associations.
- No anatomical naming of K-means parcels without validated spatial mapping.
- No unreported sample attrition or silent cohort narrowing.
- No claims of first-ever TDA on MaMI.
- No fabricated or inferred species matches.
- No raw-data redistribution through GitHub without license verification.

## Success criteria
The project succeeds at the initial stage if it produces a verified inventory, reproducible download and extraction process, transparent species crosswalk, and a defensible estimate of the analyzable cohort. A null or infeasible result is acceptable if documented rigorously.
