# Audit lenses

Start at actual entry points and follow implementation and call sites. Draw the smallest dependency and responsibility map that explains the finding. Explore applicable lenses in proportion to the risk.

| Lens | Evidence to look for |
| --- | --- |
| A01 Dependencies | Concrete import/call edges, deferred imports, cycles, tangles, hubs and layer violations. Distinguish symbol-level chains from actual module coupling. |
| A02 Information hiding | Callers depending on representation or policy, pass-through interfaces, leaked mutable fields. Check whether a proposed interface actually hides knowledge. |
| A03 Cohesion | Trace who changes each policy or invariant. For duplicated rules, follow a minimal input through relevant validation, normalization, calculation, storage and presentation. Check that persisted or displayed provenance reflects the actual input, settings version, identity and units used. Similar code can encode different compatibility obligations. |
| A04 State ownership | List sources of truth, writers, aliases, locks, transactions, snapshots and transfers. Where trust matters, map subjects, scopes and permitted operations. An object ID conveys identity. Authority comes from the access contract. Check isolation across users, sessions, jobs or tenants, adapter state retained across calls, shared resources and sensitive data in caches, logs or other supporting paths. If a guarantee depends on unavailable infrastructure, record the conditional risk, assumptions and an authorized integration check. |
| A05 Contracts | Read public APIs, old data and callers for explicit and implicit defaults, formats, order, identity, errors, caching, recovery and side effects. |
| A06 Lifecycle | For material resources and state, trace relevant preconditions and transitions from creation and normal use through reuse, context change, reinitialization, termination, partial failure and recovery. Check acknowledgement, durable barriers, cancellation, retries, stale results and cleanup where relevant. Try short sequences of repeated actions when one execution cannot expose an invariant violation. |
| A07 Error boundaries | Locate where storage, transport and application errors originate and translate. Trace whether observation changes results and whether eviction corrupts aggregates. |
| A08 Semantics | Trace units, missing values, Unicode, numeric precision, equivalent representations and cross-language identity at both ends. |
| A09 Operations | Inspect time, memory, I/O, contention and operator effort against equivalent work. Trace relevant configuration, packaging, deployment, migrations, service lifecycle, scheduled jobs, resource limits, backup, restore and rollback. Compare documented procedures with scripts and implementation. Check invariants through startup, shutdown, upgrade, recovery and partial failure with static or authorized local checks. |
| A10 Verifiability | Inspect reproducible setup, test oracles, external dependencies, local reasoning and review/release evidence. |

Give each finding an ID, lens, impact severity, contract, consequence, revision and source location, evidence, and disposition. Classify the claim as confirmed, supported risk, hypothesis or not applicable. For important findings record the performed check or the concrete reason it was omitted. A lint hit is a lead.

Before confirming a material static claim, trace the full execution path relevant to the claim. Look for later mutations, callees, alternative branches, early exits, exceptions, finally blocks, compensation and guarantees provided elsewhere. For absence claims, search beyond the initial code span for the missing mechanism. For complex paths, use a minimal state trace or a proportionate local experiment. Withdraw refuted claims or narrow them to what survives. Focus on paths that could change the conclusion.

Distinguish the symptom, immediate defect, violated invariant and architectural mechanism. Link findings with an evidenced common cause while retaining their IDs and separate regression scenarios. Design around the shared broken mechanism when that preserves the affected contracts.

For a substantial High audit, summarize actual A01–A10 coverage compactly by scope, evidence and material limits. Use reviewed with findings, reviewed without material findings, partial, blocked or not applicable. Cover a lens without manufacturing a finding. Light audits need no additional coverage record.

Before finalizing a substantial High audit, cross-check claimed coverage against the critical paths actually traced. Look for important unexamined scenarios, weak findings and unread code that might overturn a conclusion. Run available local checks when their expected engineering value justifies the effort. Fold any remaining gaps into the existing coverage summary. Keep this pass focused on decisions it can change.

## Optional deslop-please analyzer

Use the installed tool when available and applicable. Check `--version` and `--help` and run from the verified project root using supported language and configuration flags. Prefer raw diagnostic capture where appropriate. Upstream 0.2.0 supports Rust, TypeScript/JavaScript, Go and Python. Older versions may differ. Inspect scoped packages, ignore rules, suppressed diagnostics, nested roots and Rust target/features. Confirm actual parser and resolver coverage of generated sources, notebooks, runtime imports and aliases where relevant.

Interpret module-cycle and tangle through concrete dependency edges, field-leak through actual callers, and shallow-module through knowledge exposed. Wide-directory and long-file can direct inspection. File size and warning counts cannot establish architectural harm. Preserve existing allowlists and verify the meaning of exit status. On unavailable or unsupported coverage, state the limitation, use project-native tools and trace the source. Empty output alone supports no architecture verdict.
