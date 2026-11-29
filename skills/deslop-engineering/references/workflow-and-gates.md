# Workflow and gates

Record evidence, PASS / FAIL / BLOCKED / NOT_APPLICABLE, and next action for each applicable gate. Combine records for light work. Identify prior failures and distinguish unexecuted work from completed checks.

| Stage | Work and exit evidence |
| --- | --- |
| S0 Discover | Identify project/worktree, exact revision or equivalent snapshot, dirty changes, rules, languages, entry points, dependencies, environment, scope, side-effect budget and tier. |
| S1 Baseline | Record feasible commands, versions, configuration, skips and existing failures. Capture observable contracts and performance baseline when relevant. Require a reproducible baseline for claims that depend on one. |
| S2 Audit | Combine applicable analyzers with code traces. Map dependency direction, responsibilities, contracts and relevant state/lifecycle. Rank evidenced findings. |
| S3 Design | Consider keeping current architecture and the simplest adequate change. Set target boundaries, preserved invariants, risks, migration constraints, rollback, test plan, acceptance and stop budget. Link each step to a finding. |
| S4 Transform | Work in small coherent changes, protect user edits, check behavior before and after, record rationale and isolate unexpected regressions. Distinguish authorized behavior changes from structural changes. |
| S5 Verify | Run targeted and full feasible checks plus relevant negative, differential, old-data, fault and performance checks. Record expected and observed, counts, exit and limits. |
| S6 Review | Where available, give a reviewer the exact baseline/candidate and neutral task in fresh context. Derive guarantees from diff and callers, attempt counterexamples and report dispositions. Label self-review and any missing independence explicitly. |
| S7 Accept | Reconcile agreed criteria to checked evidence and exact candidate, packaging and integration target as applicable. Reopen affected gates for critical new failures. |

Light needs a basic baseline, focused tests and diff review. Standard additionally needs a reproducible baseline, explicit contracts and stages, and the full feasible regression suite and review. High additionally needs relevant ownership and lifecycle maps, failure and compatibility evidence, resource budgets, separate review and release gates. Record independent-review or production limitations when applicable.

Assess actual complexity reduced against dependencies, cognitive and runtime cost and migration risk. Keep justified exceptions. Dismiss unsupported findings, and safely undo only your own changes if a transformation fails its purpose. Avoid universal thresholds and composite scores.

- **GO** when mandatory gates pass and remaining risks are accepted in the stated scope.
- **CONDITIONAL GO** for bounded conditions with owners and concrete evidence still due, without clearance for an unmet mandatory gate.
- **NO-GO** for blocking contractual failures or missing mandatory evidence.

Separate verdict from authorization to integrate, deploy or publish. If the baseline is blocked, safe investigation can still proceed. Record limits on the verification claim and reopen only the affected gate if conditions change.
