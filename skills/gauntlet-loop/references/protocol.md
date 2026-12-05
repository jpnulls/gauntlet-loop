# Evidence and execution protocol

## Contents

1. Contract and checkpoint
2. Verifier commands
3. Review records
4. Freshness and reuse
5. Decisions and limits

## 1. Contract and checkpoint

Keep one run directory inside the working project, normally `.gauntlet/<run-id>/`. Resolve the brief through the setup wizard and customize the contract example before the first build. Default to `max_rounds: null` and autonomous repair until every critic reaches the configured threshold. Set a numeric round cap only when the user chooses it. Store explicit elapsed-time/cost limits and the start time in run state; the coordinator enforces these budgets, not the helper.

Set `visual_mode: "rendered"` for UI, images, slides, and rendered documents. Use `"text"` only for a genuinely nonvisual text deliverable; the actual delivered text with evidence kind `source` is sufficient to inspect its presentation, without creating a redundant inspection receipt. Define mandatory checks for the actual outcome. At least one check is required. A failed or unavailable mandatory check cannot be removed merely to get PASS.

Freeze the entire contract, including the human acceptance conditions, caveats, evidence coverage, and rubric interpretations. Its hash must match each round report. Store user-requested changes as a revised contract and explain the effect on earlier reviews. The hash detects mismatched records; it does not prove the user authorized a contract revision.

Store a small `state.json` with the current round, phase, start/elapsed time, best evaluated candidate, current candidate, open findings, dependency changes, and next action. Do not put secrets in state or screenshots. Keep run evidence private by default. Include `.gauntlet/` in the project's ignore rules only when consistent with its existing policy; never change tracking policy without considering the project.

Also record capability decisions: source/version when known, `adapted`, `executed`, `skipped`, or `unavailable`, the reason, elapsed time, measured cost when available, and an execution receipt when applicable. Keep the canonical brief separate from any compact role packet. These records describe actual work and do not add scoring roles or imply that an upstream tool ran.

## 2. Verifier commands

Python **3.10+**, standard library only. Resolve `SKILL_DIR` to this skill's actual directory and `PROJECT_DIR` to the artifact/evidence root. Paths in a manifest are relative POSIX paths under `PROJECT_DIR`. Use your own actual filenames; the following are examples.

```bash
python3 "$SKILL_DIR/scripts/gate.py" contract-hash "$PROJECT_DIR/.gauntlet/run/contract.json"

python3 "$SKILL_DIR/scripts/gate.py" snapshot \
  --root "$PROJECT_DIR" \
  --paths src/page.tsx src/theme.css package-lock.json \
    .gauntlet/run/evidence/mobile.png .gauntlet/run/evidence/desktop.png \
    .gauntlet/run/evidence/checks.txt \
  --out "$PROJECT_DIR/.gauntlet/run/snapshot-1.json"

python3 "$SKILL_DIR/scripts/gate.py" new-report \
  --contract "$PROJECT_DIR/.gauntlet/run/contract.json" \
  --snapshot "$PROJECT_DIR/.gauntlet/run/snapshot-1.json" \
  --round 1 --out "$PROJECT_DIR/.gauntlet/run/review-1.json"

python3 "$SKILL_DIR/scripts/gate.py" check \
  --root "$PROJECT_DIR" \
  --contract "$PROJECT_DIR/.gauntlet/run/contract.json" \
  --report "$PROJECT_DIR/.gauntlet/run/review-1.json"
```

The generated report is intentionally unreviewed. Populate it with actual observations and evidence; do not fill it with assumed passing scores. The helper does not run models, launch browsers, execute project commands, or inspect image pixels. It verifies declared file bytes, arithmetic, evidence references, and the acceptance rule. It cannot establish that the manifest includes every relevant dependency or that a review is truthful.

Hash all relevant artifact files, rendering inputs, and evidence. Exclude mutable reports and state from the snapshot itself. For large projects, include a verified source revision, exact patch/dirty-file manifest, dependency lock/configuration, captured data fixtures, and evidence rather than hashing unrelated dependencies repeatedly. The coordinator must establish that these fingerprints cover the actual runtime. A Git commit alone does not cover uncommitted changes or live data.

## 3. Review records

The contract requires `schema_version`, `run_id`, `threshold`, `max_rounds`, `visual_mode`, `required_checks`, and exactly five criterion IDs for each of the four roles. Additional brief and budget keys are included in the hash.

A report contains the following fields:

| Field | Meaning |
| --- | --- |
| `schema_version` | `1`. |
| `round` | Positive integer, no larger than an explicit cap. |
| `contract_hash` | SHA-256 of the complete canonical contract. |
| `snapshot` | `{id, files}` returned by `snapshot`; immutable declared file hashes. |
| `evidence` | Map of stable evidence IDs to `{path, kind}`; paths must be in the snapshot. |
| `critics` | Exactly four reviews: `design`, `content`, `language`, `visual_qa`. |
| `checks` | One result for every mandatory check: `id`, `status`, `evidence`. |

Evidence kinds are `screenshot`, `trace`, `test`, `source`, and `inspection`. Store details such as route, viewport, browser, state, locale, theme, timestamp, revision, command, exit result, and reviewer observations in the referenced receipt or additional record fields. Label a controlled test environment honestly. Never rename text to a screenshot kind to satisfy a gate.

Each critic supplies `role`, `snapshot_id`, `review` (`full`, `delta`, or `cached`), five `criteria`, and `findings`. A criterion has `id`, `points`, `evidence`, and `reason`. Missing points use `null`; unknown evidence stays unverified. A finding has `severity`, `location`, and `problem`; add `user_impact` and `repair_check` for useful execution. Checks use `pass`, `fail`, or `unverified`; there is no automatic skipped-pass status.

Rendered mode requires screenshot evidence for both Design and Visual QA. Critic context must also cover the agreed routes, viewports and states; one arbitrary screenshot is not sufficient just because the structural verifier accepts its ID. Test receipts must contain actual results, not the planned command. Evidence from a link-only environment may be recorded in a local receipt, but a text receipt cannot substitute for missing visual inspection.

## 4. Freshness and reuse

Freeze source and evidence before dispatching reviewers. An edit after freezing creates a new candidate. A newly collected receipt for the same unchanged artifact may extend the same candidate's evidence bundle; redistribute the updated bundle and rerun affected reviews before accepting it.

On intermediate rounds, retain unchanged criterion observations only after checking their dependency fingerprint. Label the aggregate review `delta` or `cached`, include original evidence/review IDs in its receipt, and identify what changed. Do not relabel an old review `full`. The verifier requires reviews to reference the current manifest; the coordinator is responsible for validating any carried-forward evidence before that reassociation.

Visible text affects wrapping and layout. Global styles, fonts, shared components, locale, data fixtures, and assets affect every dependent surface. Behavioral logic changes invalidate corresponding integration checks. Unknown dependency impact means recheck, not assume.

A fresh full four-critic review of the current frozen candidate already is the final review, including in round one; do not repeat it just to confirm PASS. When a changed candidate or earlier delta/cached review needs a full review, give fresh critic contexts the current artifact and fixed criteria, without previous numeric conclusions. Demonstrably current screenshots and receipts may be reused. Complete missing coverage on the same unchanged candidate without inventing another round.

## 5. Decisions and limits

| Helper decision | Action |
| --- | --- |
| `PASS` | Deliver this exact candidate if the coordinator's coverage and budget rules also hold. |
| `REVISE` | Repair the reported defects, then evaluate the next candidate. |
| `VERIFY` | Scores and checks are sufficient, but a current full review remains. |
| `BLOCKED` | Obtain missing evidence or resolve a concrete capability/integrity gap. |
| `ROUND_LIMIT` | Return the best evaluated candidate with its real result; do not append an unreviewed fix. |
| `INVALID` | Correct malformed records or mismatched identities; never translate this to PASS. |

`check` exits **0** for PASS, **1** for a valid nonpassing decision, and **2** for invalid input. Snapshot/hash/template commands exit zero on success. The last permitted candidate may pass; a report beyond the cap is invalid.

At the round cap, `can_build_next` is false. A `REVISE` decision that requires another candidate becomes `ROUND_LIMIT`. Recoverable `BLOCKED` evidence collection and `VERIFY` full reviews may still be completed on the same unchanged artifact within the remaining time/cost budget. Inspect `underlying_decision` and the reasons; no additional candidate or artifact edit is authorized by this exception. If completing the evidence would require editing the artifact, deliver the current result at the cap. Missing tools do not authorize an endless retry.

The coordinator additionally enforces `TIME_LIMIT`, `COST_LIMIT`, `STALLED`, and `STOPPED`, and checks whether evidence coverage and practical independence are adequate. If time expires before review, deliver an unverified checkpoint with no invented scores. A passing report from after a hard deadline does not mean the deadline was met.

Check a requested hard cost cap before work subject to that cap. Reliable metering with pre-call reservation or a provider-enforced ceiling must cover the charged work. If neither is available, disclose that hard-cost enforcement is unavailable and resolve a supported budget or route with the user before spending. An unknown total or estimate cannot prove compliance. A round/time limit does not silently replace a cost cap.

For a benchmark of loop speed, compare equivalent tasks, coverage and quality thresholds. Record build, evidence, review, repair, and total time separately. Include failed and blocked runs; do not claim a speed percentage based only on successful examples.
