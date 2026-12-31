# Codex workflow: prevent silent scope reduction

Use this checklist at the beginning and end of every substantial Codex task.

## Before coding
- Read `AGENTS.md`, `docs/PROJECT_CHARTER.md`, `docs/DECISIONS.md`, and `docs/PROGRESS.md`.
- State the requested task in one sentence.
- List the required inputs and outputs.
- Identify which protected research dimensions are affected.
- Inspect existing files and tests before proposing replacements.

- Read [the findings ledger](RESEARCH_FINDINGS.md) and identify candidate IDs affected by this task.

## During coding
- Implement the requested scope first; do not substitute a smaller task because it is easier.
- If the full task is blocked, implement separable parts and preserve a blocker list.
- Never silently change the cohort, endpoints, feature list, or model family.
- Keep a machine-readable record of exclusions and unmatched records.
- Distinguish exploratory analyses from pre-specified tests.
- Use synthetic data only for software tests, never as a substitute for study data.

## Reviewing findings
- Apply the discovery rules in AGENTS.md. Keep every test and exclusion, including nulls. Link related tests to a candidate without counting dependent results as replications.
- Investigate sensitivity changes and distinctive clusters. Separate changes in sample composition from changes in model or measurement by comparing specifications on common species where possible. Document all seven diagnostic domains in AGENTS.md, with evidence or explicit gaps.
- For nonlinear or interaction findings, inspect stratum sizes, support and influential species before interpreting shapes or differences.
- Update [RESEARCH_FINDINGS.md](RESEARCH_FINDINGS.md) with both justified grades, a separate publication judgment and next experiment. Carry unresolved diagnostics into PROGRESS.md. Preserve prior assessments.

## When proposing a scope change
Create a decision-log entry containing:
1. original scope;
2. proposed change;
3. evidence that the original scope is infeasible or invalid;
4. scientific consequences;
5. alternatives considered;
6. what is lost and what is preserved;
7. explicit user approval status.

Do not implement a consequential scope reduction until the user approves it.

## End-of-task report
Report:
- files created or changed;
- commands executed;
- tests passed / failed / not run;
- data actually downloaded and verified;
- exact sample counts and exclusions, if available;
- unresolved blockers;
- next actions.

Never say "downloaded", "validated", "reproduced", or "completed" unless that action actually happened and its evidence is recorded.
