# Self-review of JP Proofcraft 2.1.0

Review date: **December 5, 2026, America/Sao_Paulo**. Raw records and this directory use December 6 UTC. Author: **Jeferson Propheta**.

This campaign used Proofcraft's existing process to inspect its own implementation, find useful improvements, and evaluate the proposed update. It found no exclusive quality-control mechanism among the five close alternatives inspected. It did find a practical enforcement gap: schema 2 recorded executable-check evidence but did not bind a captured command result to the inputs it had tested. Version 2.1.0 adds that binding and automatic capture. This extends the old documented contract; it is not evidence that the previous verifier violated its promises.

The acceptance rules for this update were frozen before editing: four roles, five criteria each, a target of 9 per role, and no round cap. The outer review uses the preserved **2.0.1** controller, rubric and verifier. The new schema-3 implementation is tested separately. Final judgments and publication checks belong in the [execution receipt](execution-receipt.md), written after the gate; they are not predicted here.

## What was observed and changed

| Observation | Change | Evidence |
| --- | --- | --- |
| The baseline passed its 73 verifier tests and all 25 independent CLI probes. No material false pass or false block was established within its documented trust boundary. | Preserve prior decisions; add an explicit schema rather than silently changing old record semantics. | [Baseline audit](evidence/baseline-AUDIT.md), [summary](evidence/baseline-summary.json), [original test receipt](evidence/baseline-existing-tests-receipt.json). |
| A new snapshot could contain changed input bytes alongside an old manually accepted test receipt. Schema 2 did not mechanically connect them. | Schema 3 binds executable checks to a frozen command specification, run/check identity, before/after input hashes, and actual receipt/log bytes. | [Controlled demonstration](evidence/receipt-binding-demo.json), [runnable script](demonstrate_receipt_binding.py). |
| Criterion meanings were required in prose but not validated as structured fields. | Schema 3 requires all 20 observable criterion meanings and an explicit command-check map. | [Gate integration tests](../../skills/jp-proofcraft/scripts/test_command_gate.py). |
| A fresh writing task produced a faithful 91-word notice, but its timer began after initial reads. | Record the earliest observable start; identify partial windows and leave unobserved total time unknown. Command duration cannot replace run duration. | [Source brief](baseline-communication/source-notes.md), [notice](baseline-communication/notice.txt), [baseline receipt](baseline-communication/execution-receipt.md). |
| Good scores cannot reveal a missing requirement or an insensitive test by themselves. | Challenge one plausible wrong result before building; use a relevant isolated known-bad fixture where an executable check can reveal a blind spot. Existing Content and Verification roles review this mapping. | Backend forward trial and its preserved negative-control results, described below. |
| A self-edit could change the evaluator while it judges its own update. | Freeze the active controller, rubric and verifier during self-maintenance. | [Frozen contract](contract.json), [controller](frozen-controller/controller.txt), [rubric](frozen-controller/rubric.txt), [verifier](frozen-controller/gate.py). |
| The fresh backend worker found an intake reference still saying schema 2 during the update. | Correct that reference and align the finding-format guidance with schemas 2 and 3. | [Updated intake](../../skills/jp-proofcraft/references/intake.md). |

## Executed checks

**103 tests passed** in the integrated Python suite: 73 existing acceptance tests, 12 real-process capture tests, and 18 command-gate integration tests. The schema-2 warning expectation changed because the newer format adds checks; prior decision behavior remains covered. The captured suite completed in about two seconds on this host; that is test duration, not a measured speedup in the user workflow. [Receipt](evidence/unit-suite-1.json) · [complete test output](evidence/unit-suite-1.json.stderr).

The capture tests execute actual successful, failing, timed-out and missing commands. They cover output preservation, inherited output pipes, input changes/deletions, exclusive output creation, paths and working directories. The gate tests reject stale receipts after either source or test edits, changed logs, incorrect command/run bindings, and missing input coverage. Failed and successful attempts remain separate files.

The independent 25-case CLI harness also passed against the candidate. Its cases include missing output/coverage, wrong evidence kinds, changed bytes, cached review, round boundaries, unknown and exceeded budgets, score/finding contradictions and legacy limitations. [Candidate receipt](evidence/candidate-adversarial-receipt.json) · [full results](evidence/candidate-adversarial-summary.json).

The controlled receipt demonstration first runs a check against `value.txt = 4`, then changes the file to `5` while retaining the old receipt and creating a new snapshot. With deliberately synthetic review scores, schema 2 returns PASS; schema 3 returns BLOCKED because the command inputs are stale. The fresh schema-3 record passes. This isolates a record-format enforcement improvement. It does not measure critic quality, authentic reviews, or resistance to coherent fabrication.

## Fresh forward use

The baseline communication task used the installed 2.0.1 skill in a fresh task-local agent. It preserved the fictional source facts, uncertainty, next-update time, and administrator action in 91 words. Its four review passes came from one context because reviewer slots were occupied. Its 69.8-second measurement excluded initial reads; total time and cost are unknown. This is one task, not comparative evidence of writing quality.

The updated skill was then used by a fresh worker to repair the supplied `parse_delay` module. The worker received the raw task and fixture, without evaluator assertions or expected answers. It exercised the code with the new capture flow and checked an isolated original implementation to establish that the suite detects meaningful defects. The [module](candidate-backend/parse_delay.py), [test suite](candidate-backend/test_parse_delay.py), [contract](candidate-backend/.proofcraft/parse-delay-20261206/contract.json), [reviews](candidate-backend/.proofcraft/parse-delay-20261206/review-1.json) and [execution receipt](candidate-backend/.proofcraft/parse-delay-20261206/execution-receipt.md) are retained. All seven test methods passed, including 3,601 canonical in-range inputs and targeted syntax, type, boundary and long-string cases. The original fixture produced 24 failures and two errors under the same suite, confirming sensitivity to its defects. Four fresh independent roles scored Design 9.5, Content 10, Language 10 and Verification 10; the schema-3 gate passed one evaluated candidate. The remaining minor Design note concerns a frozen criterion's conversion-order wording, not a functional failure. The measured window was 237.87 seconds; initial reads were untimed, so whole-run time and cost remain unknown. Different tasks and reviewer availability prevent a valid speed comparison with the baseline notice.

The catalog's backend scenario was expanded to assess schema-3 capture, known-bad sensitivity and honest timing. This campaign reruns that changed scenario; it does not claim to have rerun all eight behavioral scenarios, all seven domains, or the visual/media evaluations from the earlier campaign.

## Comparison and limits

The [five-project comparison](../../docs/comparison.md) examines current primary documentation for Superpowers, Ralph Loop, GSD Core, Impeccable and Hallmark. Review loops, fresh evidence, independent criticism, visual direction, content fingerprints and typed deliverable coverage already exist elsewhere. Proofcraft's useful product choice is one portable acceptance policy across mixed deliverables. No competitor was installed or benchmarked in this campaign, and no exclusive capability or superiority was demonstrated.

The update does not establish that four critics outperform fewer, that 9/10 predicts human preference, or that the loop improves speed or cost. A larger acceptance record may be unnecessary for a small edit. The supplied code and writing exercises establish limited nonvisual behavior; they do not certify every task type.

`run-check` uses the host's ordinary authority without a shell; it is not a sandbox. Its receipts are local records, not authenticated attestations. They cover declared input bytes before and after execution; undeclared dependencies, transient changes, the environment, external state and semantic truth remain outside the guarantee. The controller must establish relevant coverage. Capture was executed on Linux; Windows and macOS behavior was not tested in this campaign. Required artistic/media observations still need actual inspection or listening. [Runtime](evidence/runtime.json) · [protocol](../../skills/jp-proofcraft/references/protocol.md).

## Reproduce the mechanical checks

From the repository root, with Python 3.10 or later:

```bash
python3 -m unittest discover -s skills/jp-proofcraft/scripts -p 'test_*.py' -v

python3 examples/self-review-2026-12-06/probe_gate.py

python3 examples/self-review-2026-12-06/demonstrate_receipt_binding.py \
  --repo . --out receipt-binding-result.json
```

The independent probe harness writes a new `proofcraft-probe-output` directory by default. Set `PROOFCRAFT_AUDIT_DIR` and `PROOFCRAFT_SKILL_DIR` to use explicit alternate locations. The receipt demonstration refuses to overwrite its output. Repeated execution is a local reproduction, not a new performance benchmark. The raw command paths in retained receipts identify the original test environment; they are historical provenance, not portable installation paths.
