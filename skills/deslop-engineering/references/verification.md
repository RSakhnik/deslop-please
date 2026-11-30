# Verification

## Select and qualify evidence

Prioritize checks for consequential claims with uncertainty that could change the design decision. Weigh time, safety, representativeness and ability to disprove the claim. Prefer normal public entry points and real internal components for user scenarios. Substitute unavailable external dependencies at their boundary using local services, temporary stores, synthetic data or controlled stand-ins. Component checks remain useful for local algorithms and invariants. Use sufficient static proof directly and explain omitted experiments when cost or safety prevents meaningful execution.

Label the scope of material evidence as **Static** (direct proof from source), **Component** (isolated mechanism), **Scenario** (observable behavior through relevant entry points), or **Operational** (target environment). Scope describes what was exercised. State direct guarantees and assumptions separately. Distinguish characterization of observed behavior, normative checks derived from the contract, and experimental proof of a contract violation. A component mismatch supports only the mechanism until the user scenario is established.

For a consequential counterexample, trace admissible inputs, normalization and guard checks from supported entry points. Check whether another component enforces the invariant. Where relevant, trace alternate paths through migration, restore, concurrency or partial failure. Record reachability as admissible and reachable, conditional, invalid input requiring rejection, artificial state that bypasses guarantees, or unestablished. Assess priority from impact and reachability separately from evidence scope. If the domain rule is ambiguous, record plausible interpretations and what evidence would resolve them. Preserve existing domain semantics during structural changes.

## Projects with missing or weak tests

Inspect CI, manifests, test directories, runner configuration, discovery, skips and setup instructions. Establish whether the baseline can build or run with pinned dependencies, known input and a repeatable environment. Record missing runtime, dependencies, licenses, data, credentials or infrastructure. For a dirty tree capture the relevant diff or snapshot alongside its revision.

Trace ordinary entry points and select high-impact observable behaviors covering output, side effects, failure and recovery. Write characterization checks against a reproducible existing version and label them descriptive. Write normative checks from independently justified contracts and label known defects or ambiguous observations separately. For numerical or data processing code use analytical cases, independent calculations and historical fixtures. Isolate external SDKs at an existing seam where feasible. Use synthetic stand-ins to check the local protocol and document vendor behavior, deployment conditions and timing excluded by the stand-in. Avoid structural rewrites undertaken solely for test setup.

If execution remains blocked, collect static evidence, propose reproducible checks and name what would unblock them. Limit conclusions to what was observed and defer verified behavior-preserving readiness.

## Comparing changes

Hold workload, inputs, configuration and observation points constant. Compare versions at normal entry points and include historical fixtures and negative paths. Record command, environment, baseline/candidate, expected/observed, exit status, counts and raw output location. For a new defect regression check, show the relevant broken version fails and the fix passes, or explain the practical constraint. Characterization tests can legitimately pass on both. Retain original assertions and show skips and pre-existing failures.

For larger evidence packages keep an index mapping findings and criteria to sanitized logs, fixture identities and command records. Record checksums and verify archive contents before sharing. Keep private paths, source, hostnames, credentials and data out of exports. Retain stable anonymous correlation labels.
