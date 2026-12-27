# Proofcraft evidence protocol

## Contents

1. Contract and checkpoint
2. Verifier commands
3. Coverage and review records
4. Freshness and reuse
5. Decisions, budgets, and compatibility

## 1. Contract and checkpoint

Use `.proofcraft/<run-id>/` for new runs. Resume an existing `.gauntlet/<run-id>/` checkpoint as migration compatibility; do not duplicate or relabel its history merely because the skill was renamed. Keep evidence private unless deliberately sanitized for sharing.

Resolve the brief through the wizard, choose the relevant [task profile](task-profiles.md), and customize [the example contract](../assets/contract.example.json) before building. The example is a hypothetical rendered interface, not a universal task specification or evidence of success. Preserve `max_rounds: null` unless the user explicitly chooses a cap. Keep the configured score threshold fixed.

New contracts use **schema 3**. Freeze the primary outcome, audience/operator, format/channel, scope, caveats, success observations, likely failure examples, task-specific criteria, and acceptance conditions for **every requested deliverable**. The helper hashes these fields but cannot judge whether they are useful. A caption and its accompanying video need separate obligations. An attractive interface cannot compensate for a missing backend requirement.

For review-only work, the new substantive assessment belongs in `deliverables`; the inspected target inputs belong in evidence. Preserve a separate original target record if available and label its verdict explicitly. Completing a supported assessment of an incomplete target does not make that target complete. Do not gate only the inspected bundle while leaving the assessment outside the snapshot.

List primary output files in `deliverables`. Include all relevant source, configuration, dependency, data, and evidence files in the snapshot as well; dependencies and receipts are not substitutes for a primary output. A source file such as `src/page.tsx` may represent an interface only when the coordinator verifies that it produced the inspected runtime. For an external artifact, retain a faithful export or local representation plus a receipt identifying its exact remote revision and location. Do not represent an unobserved remote result with a receipt alone.

Use `visual_mode: "rendered"` when visual presentation must be inspected. Use `"text"` for nonvisual work, including code, research, calculations, and copy; select evidence for the actual task. Do not manufacture a visual deliverable to satisfy a critic. Mixed work keeps one contract and separate obligations for each output. The stable machine role `visual_qa` is displayed as Verification for nonvisual tasks.

The controller’s final execution receipt is process metadata. Set optional `execution_receipt` to its relative path (for example `run-report.md`), exclude it from `deliverables` and the candidate snapshot, and write it after the gate from the actual result. Include status, four scores, rounds, observed time, checks, and material gaps directly. This avoids a report trying to hash or predict its own final approval. The verifier rejects a declared execution receipt included in the reviewed artifact set. Only this controller receipt is exempt: a requested research report, analysis, document, or other substantive output remains a primary deliverable.

Before optional reads or research, retain the earliest observable start (or a trustworthy host task-start time). A late start measures a partial window; keep whole-run `elapsed_seconds: null` if the omitted time is unknown. Command duration is not run duration. Maintain a small `state.json` with that timing scope, the start time, elapsed time, current phase/round, best evaluated candidate, current candidate, open findings, capability decisions, and next action. Record selected integrations as `adapted`, `executed`, `skipped`, or `unavailable`, with a reason and actual execution receipt when applicable. Never store credentials. Respect existing project tracking policy.

## 2. Verifier commands

Python **3.10+**, standard library only. Resolve `SKILL_DIR` to the installed skill and `PROJECT_DIR` to the artifact/evidence root. Manifest paths are canonical relative POSIX file paths under that root. Replace the following example paths with real files:

```bash
python3 "$SKILL_DIR/scripts/gate.py" contract-hash "$PROJECT_DIR/.proofcraft/run/contract.json"

python3 "$SKILL_DIR/scripts/gate.py" snapshot \
  --root "$PROJECT_DIR" \
  --paths src/page.tsx src/theme.css package-lock.json \
    .proofcraft/run/evidence/mobile.png .proofcraft/run/evidence/desktop.png \
    .proofcraft/run/evidence/checks.txt \
  --out "$PROJECT_DIR/.proofcraft/run/snapshot-1.json"

python3 "$SKILL_DIR/scripts/gate.py" new-report \
  --contract "$PROJECT_DIR/.proofcraft/run/contract.json" \
  --snapshot "$PROJECT_DIR/.proofcraft/run/snapshot-1.json" \
  --round 1 --out "$PROJECT_DIR/.proofcraft/run/review-1.json"

python3 "$SKILL_DIR/scripts/gate.py" check \
  --root "$PROJECT_DIR" \
  --contract "$PROJECT_DIR/.proofcraft/run/contract.json" \
  --report "$PROJECT_DIR/.proofcraft/run/review-1.json"
```

Generated reports have null scores, unverified checks, empty coverage references, and unknown time/cost. Populate them from actual reviews and measurements. The `check` command is read-only: it validates declared bytes, references, arithmetic, coverage, captured receipts, and recorded budgets. `run-check` explicitly executes a frozen command as described below. Neither command runs a review model or establishes that a semantic observation is truthful.

Hash relevant artifact inputs and evidence; exclude mutable reports and state. For large projects, a verified source revision plus exact dirty-file/patch manifest, dependencies, fixtures, and evidence can avoid repeatedly hashing unrelated files. The coordinator must establish that these fingerprints cover the delivered runtime. A commit alone does not cover dirty changes or live data.

### Bound reviews

For a new delegated review, use the example contract with `"bind_reviews": true` and JP Proofcraft 2.2.0 or newer on the controller. Older verifiers do not enforce this field. Leaving it out preserves the existing report format. Do not add bindings to an old verdict after the fact.

After freezing the snapshot and creating the report, prepare one assignment per role. Save a JSON object mapping evidence IDs to their records in `evidence-1.json` and use the identical object for the report’s `evidence`. For example, `{"mobile":{"path":".proofcraft/run/evidence/mobile.png","kind":"screenshot"}}` describes a single entry. Include every other source, check receipt and evidence record you intend to cite. Freeze this map before dispatch. The paths below refer to the same files as the preceding example.

```bash
for role in design content language visual_qa
do
  python3 "$SKILL_DIR/scripts/gate.py" critic-packet \
    --contract "$PROJECT_DIR/.proofcraft/run/contract.json" \
    --snapshot "$PROJECT_DIR/.proofcraft/run/snapshot-1.json" \
    --evidence "$PROJECT_DIR/.proofcraft/run/evidence-1.json" \
    --round 1 --role "$role" \
    --out "$PROJECT_DIR/.proofcraft/run/$role-1.json" || exit 1
done
```

The command prepares JSON locally. It neither calls a model nor reads the underlying artifact. Share one verified snapshot, its files and an evidence ID map alongside the assignment. Include project limits, relevant dependencies and applicable check receipts. Keep previous verdicts and expected scores out of shared material. The packet selects one rubric, leaves scores empty and omits the controller’s threshold and command definitions. Inspect the brief before sharing it.

Each critic returns the complete `response` object. Replace the matching entry in `critics` with that object verbatim. Never copy points into a fresh template or reconstruct missing identifiers. For a bound contract, `check` requires each response to carry its original `contract_hash`, integer `round`, `snapshot_id` and, for scored reviews, `evidence_hash`. Changing which file a citation names invalidates the response. Replace the default reason with an actual observation for every scored criterion. Run the normal full check with current files, evidence, coverage and receipts. A change to the brief invalidates all bound responses even when the artifact is unchanged. A delta or cached review still cannot establish final acceptance.

These fields catch accidental mix-ups. They cannot authenticate a reviewer, prevent deliberate relabeling, or demonstrate that a reviewer ran a tool.

## 3. Coverage and review records

Both contract and report use the same `schema_version`. The contract retains `run_id`, `threshold`, explicit `max_rounds`, `visual_mode`, `required_checks`, and exactly five unique criterion IDs for each of `design`, `content`, `language`, and `visual_qa`.

Schemas 2 and 3 additionally require:

| Contract field | Requirement |
| --- | --- |
| `deliverables` | Nonempty list of primary output file paths. Every path must appear in the snapshot. |
| `required_coverage` | Nonempty array of obligations, each with a unique `id`, declared `deliverable`, concrete `description`, allowed `evidence_kinds`, and required `review_roles`. Every primary output needs at least one obligation. |
| `check_evidence_kinds` | Map from every required check ID to its nonempty allowed evidence-kind list, with no unknown check IDs. |

Schema 3 also requires `criterion_observations`: exactly the four roles, each mapping its five criterion IDs to nonempty observable meanings. `command_checks` must be an object, empty for tasks without executable checks. Its keys name required checks, and those checks must permit `test` or `trace` evidence.

Use stable, explicit coverage IDs such as `page-mobile-error-en`, `api-retry-idempotency`, or `report-total-reconciliation`. The description identifies the relevant route, viewport, state, data case, locale, output, or operation. The helper enforces declared obligations; it cannot infer omitted requirements. Freeze the meaningful coverage before work, then record authorized changes rather than deleting failed obligations.

A report contains:

| Field | Meaning |
| --- | --- |
| `round` | Positive candidate number, within any explicit cap. |
| `contract_hash` | Hash of the complete current contract. |
| `snapshot` | `{id, files}` returned by `snapshot`. |
| `evidence` | Stable IDs mapped to `{path, kind}`; each path is covered by the snapshot. |
| `coverage` | Array of `{id, evidence: [evidence IDs]}` for the declared obligations. |
| `critics` | Exactly four current reviews, each naming its role and snapshot. |
| `checks` | One `{id, status, evidence}` record per required check; add `command_receipt: "evidence-ID"` when a command spec exists. |
| `elapsed_seconds` | Nonnegative measured total elapsed time, or `null` when unknown. |
| `cost` | `null`, or `{amount, currency, measurement}` as described below. |

Evidence kinds are `screenshot`, `trace`, `test`, `source`, and `inspection`. Record actual route/state/viewport, command result, source provenance, remote revision, reviewer observations, and applicable timestamps in the referenced files. For required commands, retain the command, task root, exit code, stdout, and stderr for both failed and successful attempts. Keep review judgments in one structured record; a compact delivery receipt can reference it without reproducing all twenty criteria. Never relabel source text as a screenshot or a planned command as an executed test.

Every coverage obligation needs tracked references of the allowed kinds. Its required reviewing roles must actually cite at least one of those references in their criterion evidence. Missing obligations or unavailable/wrong-kind evidence block acceptance; malformed, duplicate, or unknown obligation IDs are invalid. **Every reference** supplied for a typed coverage obligation or check must use an allowed kind; include supporting source material in the check's allowed kinds only when appropriate before the run. Do not weaken a test-only obligation to accept source inspection after a test fails.

Each critic provides `role`, `snapshot_id`, `review` (`full`, `delta`, or `cached`), five `criteria`, and `findings`. Each criterion has `id`, `points`, `evidence`, and `reason`. Use `null` for unknown points. A finding includes `severity` (`blocker`, `major`, `minor`), `location`, `problem`, and the affected `criteria` IDs; include `user_impact` and `repair_check` for execution. A major/blocker finding alongside full points on every affected criterion is an invalid contradiction. Do not reduce scores mechanically: reconcile the observed defect and the criterion judgment.

Checks use `pass`, `fail`, or `unverified`; there is no skipped-pass state. Rendered work requires screenshot evidence for Design and Visual QA as well as its declared coverage. Screenshots do not establish behavior. Nonvisual work uses source, test, trace, or inspection evidence according to its obligations. Review the actual contents; file existence is insufficient.

### Captured executable checks

Declare the actual command before execution. For example, a local Python behavior check could use:

```json
"command_checks": {
  "parser_behavior": {
    "argv": ["python3", "test_parser.py"],
    "cwd": ".",
    "inputs": ["parser.py", "test_parser.py"],
    "timeout_seconds": 30
  }
}
```

The check ID must also exist in `required_checks` and `check_evidence_kinds`. Use canonical root-relative paths for `cwd` and input files; `cwd: "."` means the project root. Include relevant code, tests, fixtures, configuration, and lockfiles. An undeclared dependency remains an unverified freshness risk. Choose a timeout within the remaining run budget. The example is illustrative; select commands meaningful for the actual project.

Create the output parent directory, then capture an attempt:

```bash
python3 "$SKILL_DIR/scripts/gate.py" run-check \
  --root "$PROJECT_DIR" \
  --contract "$PROJECT_DIR/.proofcraft/run/contract.json" \
  --check parser_behavior --out .proofcraft/run/parser-1.json
```

`--out` is relative to the root. It creates three exclusive files: the JSON receipt, `.stdout`, and `.stderr`. If any already exists, the command does not run. Retry with another path; never overwrite a failed attempt. Missing inputs or invalid paths fail before execution. A completed attempt records the frozen command/spec hash, run/check IDs, UTC start, elapsed capture window, exit code, timeout/launch error, and hashes of both complete byte logs and every declared input before/after execution. Duration includes capture setup and cleanup through post-hashing, sampled before the final receipt write; it is not total workflow time.

Add the receipt as `test` or `trace` evidence, cite its ID in both that check's `evidence` list and `command_receipt`, and snapshot the receipt, both logs, and all inputs. Failed, timed-out, launch-error, or input-mutating attempts cannot satisfy the command gate. Replacing an input and making a new snapshot does not make an old passing receipt current. The declared inputs must match before execution, after execution, and the candidate snapshot. The gate also checks the exact spec and run/check identity. Nonzero exit returns 1 from `run-check`; invalid/preflight input returns 2; a captured passing command returns 0.

Execution uses an argument list without a shell and the host's current permissions. It is **not a sandbox**: an authorized command may access resources beyond the declared root. On POSIX, timeout termination targets the initial process group; detached processes are not a general containment guarantee. Other platforms terminate the direct process. Output files are not truncated; choose commands with bounded output and appropriate host resource controls. Inherited environment, toolchain versions, external services, concurrent changes, and undeclared inputs are not automatically fingerprinted. Record relevant versions and provenance separately. The receipt is locally generated evidence, not a signature or authenticated attestation; coherent forgery remains outside the verifier's trust boundary.

## 4. Freshness and reuse

Freeze the candidate and shared evidence before review. An artifact edit creates a new candidate; an additional receipt for the same unchanged artifact can complete its coverage without inventing a round. Redistribute updated evidence and review affected criteria before acceptance.

Intermediate reuse requires a matching dependency fingerprint and explicit `delta` or `cached` labeling. Keep original review/evidence IDs and explain changed dependencies. The helper checks the current snapshot identity and schema-3 captured input bindings; the coordinator must establish completeness of those inputs and relevance of other reused evidence. A timestamp does not establish freshness.

Visible copy, fonts, global styles, assets, shared components, fixtures, and locale can invalidate several visual surfaces. Logic, configuration, and data changes invalidate affected behavioral checks. Recheck when impact is uncertain.

One fresh full four-critic review of the current candidate already is its final review, even in round one. Stop after a valid pass. Do not resample an unchanged candidate until a more generous judge approves it. A delta/cached review needs a current full review before PASS; give fresh contexts the artifact and fixed rubric without prior numeric scores.

## 5. Decisions, budgets, and compatibility

| Helper decision | Action |
| --- | --- |
| `PASS` | Deliver the reviewed candidate if the coordinator's remaining semantic and execution obligations also hold. |
| `REVISE` | Repair concrete findings and evaluate the next permitted candidate. |
| `VERIFY` | Complete a current full review; do not rebuild solely to confirm a pass. |
| `BLOCKED` | Resolve missing evidence, coverage, measurement, or a concrete capability/integrity gap. |
| `ROUND_LIMIT` | Deliver the best evaluated result with remaining issues. |
| `TIME_LIMIT` / `COST_LIMIT` | Recorded usage exceeds the respective limit; a quality pass cannot hide that overrun. |
| `INVALID` | Correct malformed or contradictory records; never translate this to PASS. |

The helper exits **0** for PASS, **1** for a valid nonpass, and **2** for invalid input. Template/hash/snapshot commands exit zero on success. `underlying_decision` retains the quality/evidence decision before budget overrides. A round cap limits evaluated candidates, not attempts to complete evidence on an unchanged candidate. Such completion must still fit the time/cost budget; it never authorizes an unreviewed artifact edit. The coordinator also enforces `STALLED` and `STOPPED`.

### Time

`time_limit_minutes` is optional: absent or `null` means no time cap; otherwise it is a finite positive number. With a cap, a schema 2 or 3 report needs measured `elapsed_seconds`, including intake, tool use, waiting, building, and review. Missing elapsed time blocks acceptance. An overrun returns `TIME_LIMIT` even when quality passed. A result completed exactly at the limit may pass, but `can_build_next` is false at an exhausted boundary.

The coordinator must track elapsed time from the first operation and bound upcoming calls; the helper only checks the submitted measurement. It cannot stop a tool call or verify that a reported duration is truthful. Preserve an unverified checkpoint if time ends before review.

### Cost

An optional `cost_limit` is `{amount: nonnegative number, currency: "USD"}`; use the actual uppercase three-letter currency code. Report `cost` as `{amount, currency, measurement}`, where measurement is `metered`, `estimated`, or `unknown`; unknown amount is `null`. Under a cost cap, only a known metered amount in the same currency can establish recorded compliance. Estimates, unknown totals, and currency mismatches block acceptance. An overrun returns `COST_LIMIT`; when both time and cost overrun, both reasons appear and `TIME_LIMIT` takes precedence.

This is **post-run record validation**, not provider spend enforcement. Before undertaking work with a hard cost cap, the coordinator needs reliable metering with pre-call reservation or a provider-enforced ceiling. If unavailable, resolve a supported route or budget with the user before spending. Do not substitute an estimate or quietly replace a cost cap with a round cap. Unknown capped measurements set `can_build_next` false; establish measurement before authorizing more work.

### Legacy records and honest claims

Schema 1 remains readable with a warning that primary-output inclusion, declared coverage, typed check evidence, and recorded budgets are not enforced. Schema 2 preserves those checks. Both older schemas warn that criterion meanings and captured command receipts are not enforced. New runs use schema 3; migrating an active run requires a deliberate revised contract, required capture, and fresh affected reviews. Changing the version field alone does not upgrade its evidence.

The verifier cannot establish source truth, artistic quality, actual listening, agent independence, completeness of undeclared requirements, or comprehensive dependency coverage. Keep those duties in the coordinator and relevant critics. For speed claims, compare equivalent tasks and accepted coverage, measure build/evidence/review/repair/total time, and include failures and blocked runs.
