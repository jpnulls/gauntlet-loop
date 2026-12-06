# JP Proofcraft 2.0.1 verifier and protocol audit

## Result

No material false-PASS, declared-coverage, freshness, budget, round-limit, termination, or usability defect was established within the verifier's stated responsibilities. No repair is recommended from this audit.

The installed verifier's **73 tests passed**. An independent CLI harness then exercised **25 cases**, and all 25 decisions and exit codes matched the documented contract. The harness uses its own canonical hashing and report construction rather than calling the verifier's internal functions. Its synthetic criterion judgments are parser fixtures, not claims of actual artifact quality or independent criticism.

This is a bounded audit, not a proof that the implementation has no defects. Read-only inspection covered `scripts/gate.py`, `scripts/test_gate.py`, `references/protocol.md`, and `SKILL.md`. Their SHA-256 hashes before and after testing are recorded in `summary.json` and were unchanged. The installed skill and public staging were not edited. Python bytecode output was disabled and temporary files were redirected inside this audit directory.

## Reproductions and observed behavior

Each fixture directory contains its `contract.json`, `report.json`, input files, the actual arithmetic check receipt, and `gate-receipt.json`. Receipts preserve command arguments, working directory, exit code, stdout, stderr, and observed elapsed time. The full independent results are in `summary.json`; the existing suite's command and complete output are in `existing-tests-receipt.json`.

| Probe | Observed decision | Exit | What it establishes |
| --- | --- | ---: | --- |
| `complete_v2` | PASS | 0 | A complete schema-2 fixture can pass on its first full review. |
| `primary_omitted` | BLOCKED | 1 | Receipts and reviews cannot replace a declared output missing from the snapshot. |
| `second_output_uncovered` | BLOCKED | 1 | Presence of a second deliverable does not excuse its missing coverage record. |
| `coverage_not_cited` | BLOCKED | 1 | All four required roles are blocked when none cites the obligation's evidence ID, even when that ID aliases an existing file. |
| `coverage_valid_plus_wrong_kind` | BLOCKED | 1 | A valid coverage reference cannot hide an additional wrong-kind reference. |
| `check_valid_plus_wrong_kind` | BLOCKED | 1 | A valid executable-check reference cannot hide a wrong-kind reference. |
| `post_review_artifact_change` | BLOCKED | 1 | A changed tracked deliverable invalidates the snapshot and nulls all four scores. |
| `cached_review` | VERIFY | 1 | Cached review cannot produce PASS. |
| `cap_valid_final_candidate` | PASS | 0 | The last permitted candidate may pass without an unnecessary confirmation round. |
| `cap_evidence_gap` | BLOCKED | 1 | An evidence gap at the final round is not converted to success or permission to build again. |
| `cap_quality_failure` | ROUND_LIMIT | 1 | A known failed candidate at the cap terminates further building. |
| `beyond_candidate_cap` | INVALID | 2 | Even perfect scores cannot validate a recorded candidate number beyond the cap. |
| `time_unknown` | BLOCKED | 1 | A time cap requires a measured total. |
| `time_exact_boundary` | PASS | 0 | An exactly-on-limit valid candidate may pass; `can_build_next` is false. |
| `time_overrun` | TIME_LIMIT | 1 | A late quality pass cannot hide elapsed-time overrun. |
| `cost_unknown` | BLOCKED | 1 | Unknown cost cannot establish capped compliance. |
| `cost_estimated` | BLOCKED | 1 | An estimate below the cap cannot establish metered compliance. |
| `cost_wrong_currency` | BLOCKED | 1 | Mismatched currency cannot establish capped compliance. |
| `cost_exact_boundary` | PASS | 0 | An exactly-on-limit valid candidate may pass; `can_build_next` is false. |
| `cost_overrun` | COST_LIMIT | 1 | Quality scores cannot hide a recorded metered-cost overrun. |
| `both_overruns` | TIME_LIMIT | 1 | Both overrun reasons remain visible, and time takes documented precedence. |
| `major_full_score_contradiction` | INVALID | 2 | A serious finding paired with full scores on all its affected criteria is contradictory. |
| `major_still_above_threshold` | REVISE | 1 | An unresolved major issue vetoes PASS even when the critic total still exceeds the threshold. |
| `execution_receipt_in_snapshot` | INVALID | 2 | Declared post-verdict metadata cannot enter the candidate snapshot. |
| `schema1_known_limitations` | PASS with warning | 0 | Compatibility behaves as documented; schema 1 explicitly warns that schema-2 obligations and budgets are not enforced. |

Run all independent fixtures with:

```bash
python3 /workspace/scratch/34def33d8d50/proofcraft-self-review-20261206/gate-audit/probe_gate.py
```

Every receipt also supplies an individual CLI reproduction using its fixture paths. The reported nonzero gate exit codes are expected test outcomes, not omitted failed attempts.

## What the current checks get right

The implementation recomputes all tracked file hashes and the full contract hash, validates canonical relative paths and confinement to the root, recomputes critic totals, enforces five unique criteria per role, rejects unknown and duplicated records, and fails closed on missing evidence. It requires all declared primary outputs and coverage obligations, validates every typed evidence reference, and requires the specified roles to cite the coverage evidence. Serious findings veto acceptance independently of totals. Full current reviews are required for PASS; incomplete/cached review records cannot inherit a pass. Explicit round, time, and cost limits keep their distinct meanings, including the exact-budget boundary and the possibility of finishing evidence on an unchanged final-round candidate.

The existing suite additionally checks duplicate JSON keys, non-finite numeric input, booleans in numeric fields, malformed types, invalid paths, symlink escape/swap behavior, contract and snapshot hash mismatches, omitted or unknown evidence, immutable template output, and same-candidate evidence completion at the round cap. Those checks passed in the preserved suite receipt.

## Trust boundaries reviewed, not misclassified as defects

The helper deliberately does not authenticate observation contents, reviewer identity/independence, whether a screenshot or receipt is truthful, or whether the declared dependency/acceptance scope is comprehensive. It also cannot infer an execution history from a single submitted report, meter a provider, or stop an in-flight tool call. The protocol assigns evidence relevance, truthful measurements, authorized contract changes, actual candidate counting, STALLED/STOPPED handling, and pre-call budget control to the coordinator.

Accordingly, changing recorded claims to say an unobserved item was reviewed, relabeling arbitrary bytes as an executed test, rewriting the contract hash after a changed requirement while pretending old reviews are current, or reusing a false round number would not establish an additional verifier defect. They would violate the documented input trust contract. Schema-1 PASS is also deliberately weaker and clearly warned; new runs are explicitly required to use schema 2.

The separate post-verdict receipt is a narrowly documented exception to snapshot inclusion, while substantive user-requested reports remain primary deliverables. I found no inconsistency between that rule, the code, and the tested behavior.

## Repairs

None proposed. The observed behavior supports retaining the current implementation and protocol rather than making speculative changes from this audit.
