# Verification

## Projects with missing or weak tests

Inspect CI, manifests, test directories, runner configuration, discovery, skips and setup instructions. Establish whether the baseline can build or run with pinned dependencies, known input and a repeatable environment. Record missing runtime, dependencies, licenses, data, credentials or infrastructure. For a dirty tree capture the relevant diff or snapshot alongside its revision.

Trace ordinary entry points and select high-impact observable behaviors covering output, side effects, failure and recovery. Write characterization checks against a reproducible existing version and label them descriptive. Write normative checks from independently justified contracts and label known defects or ambiguous observations separately. For numerical or data processing code use analytical cases, independent calculations and historical fixtures. Isolate external SDKs at an existing seam where feasible. Use synthetic stand-ins to check the local protocol and document vendor behavior, deployment conditions and timing excluded by the stand-in. Avoid structural rewrites undertaken solely for test setup.

If execution remains blocked, collect static evidence, propose reproducible checks and name what would unblock them. Limit conclusions to what was observed and defer verified behavior-preserving readiness.

## Comparing changes

Hold workload, inputs, configuration and observation points constant. Compare versions at normal entry points and include historical fixtures and negative paths. Record command, environment, baseline/candidate, expected/observed, exit status, counts and raw output location. For a new defect regression check, show the relevant broken version fails and the fix passes, or explain the practical constraint. Characterization tests can legitimately pass on both. Retain original assertions and show skips and pre-existing failures.

For larger evidence packages keep an index mapping findings and criteria to sanitized logs, fixture identities and command records. Record checksums and verify archive contents before sharing. Keep private paths, source, hostnames, credentials and data out of exports. Retain stable anonymous correlation labels.
