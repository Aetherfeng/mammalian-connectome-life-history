# Decision Log

Record consequential methodological and scope decisions here. Do not silently change the charter.

## D-001 — Species-level comparative unit
- Status: accepted
- Decision: species is the primary unit for cross-species life-history association.
- Reason: repeated scans within a species are not independent life-history observations.
- Consequence: scan-level measurements must be aggregated or modeled hierarchically.

## D-002 — No anatomical labels inferred from parcel IDs
- Status: accepted
- Decision: MaMI K-means connectivity parcels remain unlabeled data-driven parcels unless validated spatial registration is available.
- Reason: parcel index is not an anatomical identity or cross-species homology claim.

## D-003 — TDA novelty positioning
- Status: pending literature review
- Evidence: a MaMI TDA results dataset was published on Zenodo in October 2026: https://zenodo.org/records/23338764.
- Decision: do not claim first TDA application to MaMI. Review its methods, data products, and papers before defining a distinct contribution.

## D-004 — Raw data distribution
- Status: accepted
- Decision: raw archives remain local and git-ignored; repository contains scripts, metadata, checksums, and citations unless redistribution terms explicitly permit more.
