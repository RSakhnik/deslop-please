# Deslop Engineering 0.1.1 trial report

- Baseline skill 0.1.0 at `abb05a27228d6011a4d6a287ebe192c24c7332f7`.
- Trial implementation 0.1.1 at `5dd601753afbf86735b5ca4d7aece05d938f5d07`. This commit identifies the exported skill. Later report commits record release checks.
- [Trial branch](https://github.com/RSakhnik/deslop-please/tree/feature/deslop-engineering) and [skill at the pinned SHA](https://github.com/RSakhnik/deslop-please/blob/5dd601753afbf86735b5ca4d7aece05d938f5d07/skills/deslop-engineering/SKILL.md).

Four independent 0.1.0 audits on two projects returned 22 findings in 13m24s with the skill and 21 in 12m48s with standard Codex. The supplied aggregate is exploratory. It supports investigating missed mechanisms and evidence limits. It establishes no comparative advantage and gives no basis for attributing each omission to the runner.

## Requirements and checks

| ID | Prior gap and classification | Implementation and verification |
| --- | --- | --- |
| M01 | Clarification. The prior guidance covered local seams and ordinary entry points, with little guidance on allocating experimental effort. | Verification ranks decisive checks and prefers representative scenarios with external boundary substitutions. Case 11 checks the public path with real internal computation. |
| M02 | New rule. Prior reports captured general coverage gaps without recording actual lens coverage. | Audit lenses and template capture five coverage states for substantial High audits. Checked routing and scope in the text. |
| M03 | Clarification. Existing policy ownership guidance lacked a way to connect symptoms to an evidenced shared mechanism. | Audit reference retains separate IDs and regression scenarios. Case 12 independently exercises read, overwrite and clear. |
| M04 | New rule. Existing evidence status lacked a vocabulary for scope. | Verification distinguishes Static, Component, Scenario and Operational evidence from claim status and states direct guarantees and assumptions. Cases 11, 13 and 14 exercise the scope distinction. |
| M05 | Clarification. A04 had ownership and aliases but little on authority, identity and shared contexts. | A04 traces access contracts and conditions dependent on unavailable infrastructure. Case 12 covers local isolation, case 14 an unavailable external assurance. |
| M06 | Clarification. A03 and A08 covered duplicated rules and representation without tracing provenance through the whole affected path. | A03 traces real input and configuration to storage and display. Case 11 distinguishes wrong provenance and display rounding. |
| M07 | Clarification. A09 and the deployment profile covered resource and deployment evidence, with limited direction to inspect procedures. | A09 treats operational artifacts as architecture and limits execution to authorized checks. Case 13 compares recovery procedure with implementation. |
| M08 | New rule. Earlier guidance encouraged counterexamples without an explicit admissibility and reachability classification. | Verification traces guards and supported alternate paths, separates reachability from scope and preserves ambiguous domain semantics. Case 13 reaches the state through recovery. Case 14 demonstrates an artificial helper-only counterexample. |

These changes reuse the existing lenses, verification reference and audit template. The main entry point changes its version and verification trigger. Light work keeps its original sequence and gains no coverage artifact. Standard keeps its original stages and reads the verification reference when the claim warrants it. High keeps its stages and summarizes actual lens coverage when the audit is substantial. The scope and reachability rules help calibrate claims without imposing an experiment on every finding.

| Git blob bytes | 0.1.0 | 0.1.1 |
| --- | ---: | ---: |
| Files | 10 | 10 |
| Core and universally loaded instructions | 3,560 | 3,571 |
| References, conditionally loaded | 10,611 | 13,828 |
| Optional templates | 2,419 | 2,414 |
| Whole skill | 16,590 | 19,813 |

Counts come from `git ls-tree -rl` and exclude the generated revision marker. A tokenizer was unavailable. Growth is concentrated in the audit and verification references where the evidence distinctions are needed.

| Release requirement | Result |
| --- | --- |
| Format, metadata, links and consistency | PASS. Bundled skill validator, manifest review, relative link checks and review of mode, tier and evidence routing. |
| Existing and new synthetic fixtures | PASS. Fourteen isolated fixtures checked by `python evals/validate.py`. Cases 01–10 retain their original inputs and probes. New cases 11–14 cover quote provenance, workspace isolation, recovery and a bounded display counter. |
| Original Rust 0.2.0 and MIT attribution | PASS for preservation. Git comparison against `deab9f15b9fb08e815b95a9c43c24220279a2cfe` shows identical source, tests, Cargo configuration, workflows and license. |
| Upstream suite | NOT RUN for 0.1.1. Prior clean Windows baseline passed 221 unit tests and 25 integration tests with two known host-dependent failures. Linux acceptance remains deferred. |
| Confidential materials and patch hygiene | Reviewed publication delta for private project details and credential patterns. Fixtures are synthetic. `git diff --check` passed. |
| Publication | PASS. The ordinary fast-forward push published branch commit `71bf8d150021ae75d5db1bd4ac26e91c2b8d4585`. `git ls-remote` returned that exact SHA before installation. |
| User installation and discovery | PASS. Verified the prior 0.1.0 installation against a clean Git export and moved it to a temporary backup outside discovery paths. The installed 0.1.1 copy under `%USERPROFILE%/.agents/skills/deslop-engineering` matched all ten exported skill files and the REVISION marker by relative path and SHA-256. The version and marker matched the pinned implementation. Codex app-server returned exactly one enabled user-scope entry from an unrelated temporary directory. The export contains no evaluation or grader files. |
| Independent 0.1.1 behavior | NOT RUN. The user will organize independent chats. Fixture execution provides no performance or effectiveness result. |

## Invoke or restore

Technical acceptance and readiness for independently organized trials are established. Behavioral effectiveness and final product acceptance remain open.

In a fresh Codex chat in the target repository, select `$deslop-engineering` and submit **Audit this repository at HEAD. Report the skill version, its revision and the target Git SHA.** Verify version 0.1.1 and the implementation SHA above against the installed marker.

For recovery, use the [pinned installation procedure](docs/deslop-engineering/README.md) with the 0.1.0 commit above. Verify version 0.1.0, full REVISION and relative file checksums before trials.
