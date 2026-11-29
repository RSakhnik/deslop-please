# Deslop Engineering 0.1.0 implementation report

**Release gate — NO-GO for full specification acceptance.** The pinned skill is installed and discoverable. Upstream test failures on Windows, independent validation and publication remain open.

## Revisions and architecture

- Implementation commit `abb05a27228d6011a4d6a287ebe192c24c7332f7`. The report is tracked separately, so the release identity remains the commit used to export the skill.
- Upstream baseline `deab9f15b9fb08e815b95a9c43c24220279a2cfe` (deslop-please 0.2.0). The local upstream tracking ref and initial feature branch HEAD agreed. The historical Rust v0.1.0 tag is `f36e6fa3e99233cde9e9d599f342f6e9767d4f21`. The supplied requirements assign 0.1.0 to the skill and also ask to keep the original Rust linter unchanged. This work preserves the existing branch's 0.2.0 analyzer, the version examined by the specification. If historical Rust v0.1.0 is a separate acceptance requirement, that compatibility has yet to be verified.
- Local branch `feature/deslop-engineering`. [Intended publication branch](https://github.com/RSakhnik/deslop-please/tree/feature/deslop-engineering).
- [Skill entry point](skills/deslop-engineering/SKILL.md) routes five modes and three risk levels to focused references and evidence templates. The portable directory has no runtime scripts. [Synthetic trial protocol](evals/README.md) and evaluator materials sit outside the distributed skill. The source lives under `skills/` and is explicitly exported to the documented user skill directory.

## Conformance and evidence

| Specification requirement | Status | Evidence |
| --- | --- | --- |
| Product scope, modes and risk adaptation (§1–2) | PASS | Core instructions cover default read-only audit, scoped changes and risk routing. |
| Lenses A01–A10 and evidence classification (§3) | PASS | Audit reference covers code evidence, lens applicability and analyzer reach. |
| S0–S7 and proportional acceptance (§4, §6) | PASS | Gate reference, mode boundaries and verdict templates. |
| Verification, weak baselines, SDKs and specialized checks (§5) | PASS | Verification and profile references include characterization versus normative checks, failure boundaries and equivalent-work comparisons. |
| Portable format and resolvable resources (§7, §9.1) | PASS | Bundled `quick_validate.py` reported valid. `python evals/validate.py` passed relative file link checks. |
| MIT and upstream preservation (§1, §7, §9.2) | PASS | The upstream license, analyzer source, tests, Cargo files and workflows match the pinned baseline. README adds an attributed extension section. |
| Full upstream tests (§9.2) | FAIL | `cargo test --locked --offline --no-fail-fast --quiet` on Windows reproduced both failures in a clean Git archive of the exact upstream 0.2.0 baseline. There were 221 unit passes and 25 integration passes. `path_attributes_and_cfg_gates_choose_files_and_mark_test_modules` and `the_gated_fixture_honours_the_target_and_features` expected lists that omit the Windows-gated console symbols. A Linux run was unavailable in this environment. |
| Historical upstream Rust v0.1.0 tests | BLOCKED | In a clean archive of the historical tag, `cargo test --locked --offline --quiet` passed all 59 unit tests and one integration test. Eight integration tests stopped at their rust-analyzer availability assertion. The installed rustup proxy returned that the toolchain did not contain the executable. |
| Evidence and privacy (§8) | PASS | Five templates support revision, claims and evidence traceability. Distributed examples are synthetic. |
| Ten isolated evaluation definitions (§9.3) | PASS | Ten inputs with neutral prompts and separate evaluator rubrics. |
| Deterministic fixture execution (§9.3) | PASS | `python evals/validate.py` passed all ten behavior probes in isolated copies. The unsupported-language case uses SQL and runs against SQLite through the Python standard library. |
| Independent paired behavioral evaluation (§9.4) | BLOCKED | No paired runs with fresh contexts and filesystem isolation from the rubrics were executed. Fixture checks demonstrate scenario behavior. Skill effectiveness awaits independent trials. |
| Pinned installation and discovery (§9.5 and goal) | PASS | Git archive export installed in `%USERPROFILE%/.agents/skills/deslop-engineering`. All ten skill files plus the REVISION marker matched the staged export by path and SHA-256. Codex app-server 0.171.0-alpha.13.2 returned one enabled user-scope entry from an unrelated temporary working directory with `skills/list` and forced reload. |
| Explicit invocation in a separate chat | BLOCKED | Local discovery was verified through the app-server. A fresh chat execution was not performed. |
| Publication in the fork (goal) | BLOCKED | Sandboxed Git could not connect to GitHub. Automatic approval review rejected the escalated push, citing potential external export and unverified destination authorization. |

## Invoke the pinned copy

Check that `%USERPROFILE%/.agents/skills/deslop-engineering/SKILL.md` declares version `0.1.0` and the adjacent `REVISION` contains `abb05a27228d6011a4d6a287ebe192c24c7332f7`. Open a fresh Codex chat in the target checkout, type `$`, select `deslop-engineering`, then submit:

> $deslop-engineering audit this repository at HEAD. Report the examined project SHA, skill version and skill revision, and trace each finding to evidence.

Compare the report's skill revision with the local marker. See the [installation and version check](docs/deslop-engineering/README.md) and [independent evaluation protocol](evals/README.md).
