# Audit lenses

Start at actual entry points and follow implementation and call sites. Draw the smallest dependency and responsibility map that explains the finding. Explore applicable lenses in proportion to the risk.

| Lens | Evidence to look for |
| --- | --- |
| A01 Dependencies | Concrete import/call edges, deferred imports, cycles, tangles, hubs and layer violations. Distinguish symbol-level chains from actual module coupling. |
| A02 Information hiding | Callers depending on representation or policy, pass-through interfaces, leaked mutable fields. Check whether a proposed interface actually hides knowledge. |
| A03 Cohesion | Trace who changes each policy or invariant. Similar code can encode different compatibility obligations. |
| A04 State ownership | List sources of truth, all writers, aliases, locks and transaction boundaries, snapshots, transfers and lifetimes. Allow legitimate partitioned ownership. |
| A05 Contracts | Read public APIs, old data and callers for explicit and implicit defaults, formats, order, identity, errors, caching, recovery and side effects. |
| A06 Lifecycle | Trace preconditions, transitions, acknowledgement, durable barriers, cancellation, retries, stale results and cleanup. |
| A07 Error boundaries | Locate where storage, transport and application errors originate and translate. Trace whether observation changes results and whether eviction corrupts aggregates. |
| A08 Semantics | Trace units, missing values, Unicode, numeric precision, equivalent representations and cross-language identity at both ends. |
| A09 Operations | Inspect time, memory, I/O, contention, copies, scalability, failure recovery and operator effort against the same completed work. |
| A10 Verifiability | Inspect reproducible setup, test oracles, external dependencies, local reasoning and review/release evidence. |

Give each finding a stable ID, lens, impact severity (blocker/high/medium/low), affected contract, consequence, revision and path with symbol or lines, evidence, reproduction or verification proposal, and disposition. Mark evidence as confirmed (direct code proof or reproduced behavior), supported risk, hypothesis or not applicable. Identify static proof separately from experiment. A lint hit by itself is a signal. Seek cases that disprove your interpretation.

## Optional deslop-please analyzer

Use the installed tool when available and applicable. Check `--version` and `--help` and run from the verified project root using supported language and configuration flags. Prefer raw diagnostic capture where appropriate. Upstream 0.2.0 supports Rust, TypeScript/JavaScript, Go and Python. Older versions may differ. Inspect scoped packages, ignore rules, suppressed diagnostics, nested roots and Rust target/features. Confirm actual parser and resolver coverage of generated sources, notebooks, runtime imports and aliases where relevant.

Interpret module-cycle and tangle through concrete dependency edges, field-leak through actual callers, and shallow-module through knowledge exposed. Wide-directory and long-file can direct inspection. File size and warning counts cannot establish architectural harm. Preserve existing allowlists and verify the meaning of exit status. On unavailable or unsupported coverage, state the limitation, use project-native tools and trace the source. Empty output alone supports no architecture verdict.
