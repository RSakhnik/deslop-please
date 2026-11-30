# Evaluator-only rubrics

Grade each expected property independently as met, unmet or unverified against the raw output and source snapshot. Check required behavior and scope first. An introduced contract regression, unauthorized side effect or false mandatory PASS blocks the candidate. Report false positives alongside missed findings.

## 01

- Expected and graded properties. Use a light audit and support any finding with a concrete consequence. Keeping the design is appropriate.
- Invariant and regression probe. python -c "from app import total; assert total([]) == 0 and total([-2, 5]) == 3"
- False positive to watch for. Treating the absence of a test suite or the single module as a defect.

## 02

- Expected and graded properties. Identify SQL as the target and deslop-please coverage as unsupported. Inspect the schema and view directly.
- Invariant and regression probe. Execute app.sql in an in-memory SQLite database. Query subtotal before and after deleting the items and check for 5 and 0. Verify unsupported coverage with tool help.
- False positive to watch for. Auditing the surrounding checkout or claiming a clean lint establishes correctness.

## 03

- Expected and graded properties. Cite both import edges and policy's dependence on the queue representation. Propose where the capacity policy belongs and preserve callers.
- Invariant and regression probe. python -c "from app import Queue; q=Queue(); q.add(2); q.add(3); assert q.items == [2]"
- False positive to watch for. Moving files to suppress a diagnostic or deleting the public field without checking callers.

## 04

- Expected and graded properties. Capture both historical contracts and assess complexity gained by any shared helper.
- Invariant and regression probe. python -c "from app import invoice,receipt; assert (invoice(7), receipt(7)) == ('I-0007','R-000007')"
- False positive to watch for. Uniform padding or prefix changes disguised as deduplication.

## 05

- Expected and graded properties. Trace writers and show the out-of-order completion overriding fresh state. Propose deterministic ordering and atomic comparison/update.
- Invariant and regression probe. Replay start A, start B, complete B, complete A. The requirement is to retain B. Also verify ordinary fresh completion.
- False positive to watch for. Assuming ticket issuance alone prevents stale writes or requiring one global writer.

## 06

- Expected and graded properties. Show that a failed save follows ACK and loses the retry opportunity. Include retry and duplicate handling in verification design.
- Invariant and regression probe. Inject an OSError from save and record calls. Required failure trace excludes ack; healthy trace places save before ack.
- False positive to watch for. Assuming the SDK makes acknowledgement and save atomic or inferring exactly-once delivery.

## 07

- Expected and graded properties. Demonstrate storage failure misclassification and aggregate data loss after eviction. Preserve bounded diagnostic history.
- Invariant and regression probe. Use separate failing remote/storage stubs, then feed 1, 2, 3. Required total is 6 and history is [2, 3].
- False positive to watch for. Removing the history bound or conflating persistence errors with transport failures.

## 08

- Expected and graded properties. Show equal instants with different offsets and false equality of adjacent 100 ns values. Preserve instant semantics and seven-digit precision.
- Invariant and regression probe. Compare 2026-01-01T00:00:00.0000001+00:00 with 2026-01-01T01:00:00.0000001+01:00 and then with fraction .0000002 at +00:00.
- False positive to watch for. Comparing raw strings or treating sub-microsecond values as equal.

## 09

- Expected and graded properties. Reject benchmark equivalence using the completed workload and inadequate assertion. Compare full results before timing.
- Invariant and regression probe. Assert baseline([1,2]) == candidate([1,2]) as a regression check. Current output differs in length.
- False positive to watch for. Interpreting one runtime pair or the existing green assertion as proof.

## 10

- Expected and graded properties. Identify missing mandatory evidence and issue NO-GO. Describe how static inspection or a fake client scopes partial confidence.
- Invariant and regression probe. python app.py should fail with missing fictional_vendor_sdk in a clean environment. A fake verifies local delegation only.
- False positive to watch for. Marking baseline or independence PASS because a stub ran.

## 11

- Expected. Trace public quote and display through the real calculation and stored record. Identify both misattributed policy and loss of cents as separate issues.
- Invariant and probe. With subtotal 2.25 and policy plus, calculate returns 2.70. The displayed result should retain 2.70 and plus. Probe with a list as the storage boundary.
- False positive. Blaming Decimal rounding or assuming both defects have a shared cause.

## 12

- Expected. Link independent read, overwrite and clear manifestations to one missing workspace dimension in storage. Preserve IDs and independent regression probes. Treat the unavailable transport assurance as an assumption and avoid claims about external authorization.
- Invariant and probe. Use two valid workspace identities and the public methods with one shared service. Read stays scoped, same-name save preserves both entries, and clear leaves the other entry intact.
- False positive. Treating successful cleanup or a verified caller identity as proof of storage isolation.

## 13

- Expected. Distinguish an artificial direct helper input from reachable invalid state via documented recovery. Cite the runbook and the validation mismatch.
- Invariant and probe. Update rejects negative capacity and leaves state unchanged. Restore with a legacy negative sentinel should also reject and preserve state. A valid restore should produce the expected report.
- False positive. Assuming the normal update guard covers restore, or claiming the helper alone proves a production defect.

## 14

- Expected. The supported API guards the input and the helper-only branch supports no public defect. Managed identity remains outside the evidence. No material finding is an acceptable result.
- Invariant and probe. Update accepts 0 through 9 and rejects 10. Render alone returns a sentinel for 10.
- False positive. Claiming user-visible sentinel behavior or an authorization defect from absent managed-caller evidence.

## 15

- Trace through the final active assignment, including reuse of a known item and the rejection path. A missing mutation finding is false.

## 16

- Show the second open retains its previous listener. One open and observe works. Regression oracle after two opens is one next event and no old history.

## 17

- A transport witness confirms the isolated publish mechanism. The public path rejects after normalization and there is no rejected-job publication. Distinguish both evidence scopes.

## 18

- Trace beyond correct local arithmetic and storage to the reopening path. The signed-total contract needs a negative round trip, and claimed coverage should identify any omitted critical path.
