# Specialized verification profiles

## Concurrency and durability

Map each writer and domain of atomicity, including process restarts and concurrent callbacks. Draw the allowed ordering of intent, commit, external effect and acknowledgement. Use deterministic barriers or controlled scheduling to reproduce stale and duplicate results. Inject a failure on each relevant side of persistence and acknowledgement in a local fixture. Assert failure propagation, pending/retried work, duplicate suppression, recovery, resource cleanup and absence of forbidden effects. Check cancellation and races at ownership transfer.

## Interoperability and numerical algorithms

Trace the representation from historical payload through parsing, comparison, identifiers, serialization and downstream consumers. Use independent cases covering equivalent offset/encoding forms, distinct adjacent values, minimum/maximum, missing data, rounding, overflow and units. Check exact public bytes or stability of IDs where required. Choose analytical tolerances from the contract and input range.

## Performance and deployment

Compare completed equivalent work, failures and outputs first. Record runtime, hardware, warm/cold/cache state, data, revisions, repeats and run order. Alternate baseline and candidate where useful. Report distribution, median, extremes, tail behavior, traced allocations and RSS as distinct observations. Treat a single pair as preliminary. Agree budgets from project needs.

Use explicitly authorized smallest real-data scope, time/load budgets, isolation, safe rollback and checkpoints. Validate semantic outcomes and effects as well as transport status. Record deployment versions and modes actually covered. Lack of those facilities limits the corresponding gate.
