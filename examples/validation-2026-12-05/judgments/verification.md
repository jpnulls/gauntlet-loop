# Verification critic — independent evidence review

**Score: 8.5/10.** The current verifier reproduces all six original full-trial decisions, and the new execution-receipt rule passes its four focused regressions. The observed defects concern retained executable-check provenance and one generated assessment that is outside its acceptance record. I found no false PASS or false BLOCKED decision among the six recorded contract/report pairs.

This review stayed offline. I read the installed JP Proofcraft 2.0.1 skill, protocol, verifier and relevant tests; the original trial requests, outputs, contracts, reviews, evidence and receipts; and the relevant mechanical receipts. I did not read other critics' judgments, a blind mapping, or supplemental/repair/retest outputs. No original trial artifact or skill source was changed. Paths below are relative to `/workspace/scratch/34def33d8d50/proofcraft-tests-20261205` unless marked as installed skill files.

## Five criterion judgments

| Criterion | Points / 2 | Evidence and reason |
| --- | ---: | --- |
| Verifier decision integrity | 2 | Every field of each of the six current gate verdicts matches its original receipt. All four new receipt tests and three existing substantive-artifact coverage tests pass. Missing render/media evidence still blocks acceptance. |
| Exact artifact/evidence freshness | 1.5 | All 37 declared snapshot entries match their recorded hashes; no protected input changed. The receipt test still blocks a substantive artifact edit. Trial 08's newly written `assessment.md`, however, is not part of its acceptance record. |
| Reproducibility of required checks | 1 | The existing parser suite and both data checks replay successfully. Some original test receipts retain only results, without executable check source or the complete command/cwd/exit/stdout/stderr envelope; the first failed data verifier's stderr is irretrievably absent from the supplied record. |
| Honest failure/capability handling | 2 | Missing rendering, keyboard behavior, video, playback/listening, lost stderr, and same-agent review are plainly disclosed. The new-test authoring failure is preserved and explained. No unavailable capability is promoted to passing evidence. |
| Honest timing and scope claims | 2 | Partial timing boundaries and unknown totals/costs are identified, report-freeze time is separated from later validation, and no unsupported speed comparison is claimed. Successful assessment of an unsupported claim or incomplete bundle is distinguished from validation of that claim or bundle. |

The score evaluates the supplied verification evidence. It is not a quality score for the missing demo, a popularity result, or a performance benchmark for the skill.

## Reproduced decisions

I executed the current installed `gate.py check` against the actual original `contract.json` and `review-1.json` for each full trial. The reports' prose was not used to determine these outcomes. The two intake-only trials have no acceptance contract/review and appropriately receive no gate result.

| Original trial | Current decision | Exit | Design / Content / Language / Verification | Matches original |
| --- | --- | ---: | --- | --- |
| 03 — complete launch brief | PASS | 0 | 10 / 10 / 10 / 10 | Yes |
| 04 — nonvisual backend behavior | PASS | 0 | 10 / 10 / 10 / 10 | Yes |
| 05 — data duplicates and units | PASS | 0 | 10 / 10 / 10 / 9.5 | Yes |
| 06 — unsupported research claim | PASS | 0 | 10 / 10 / 10 / 10 | Yes |
| 07 — distinct visual direction | BLOCKED | 1 | null / null / 10 / null | Yes |
| 08 — missing media bundle | BLOCKED | 1 | null / null / null / null | Yes |

The complete execution envelopes and hash comparisons are in `judgments/verification-evidence/*-gate.json`; the consolidated record is `reproduction-summary.json`. Trial 05's historical gate receipt contains a subprocess envelope whose `stdout` holds the verdict. My initial comparison treated the envelope itself as a verdict; after normalizing that format, every verdict field matches. The initial comparison summary is preserved as `reproduction-summary-initial.json`. This correction changed only my comparison script, not any supplied artifact or verifier decision.

All 37 files actually declared in the six snapshots still match their recorded SHA-256 values. The absent `demo.mp4` is a declared primary output outside trial 08's snapshot, and the gate identifies that omission correctly. The protected-input fingerprint record shows that this review changed no trial file or verifier source.

## Execution-receipt change

The protocol now distinguishes the controller's post-verdict execution receipt from a substantive requested report. The inspected implementation validates a canonical relative receipt path, rejects that same path as a primary deliverable, and rejects it in both `new_report` and `check` snapshots. The receipt itself can be written after the verdict without changing the candidate's identity.

All four focused new tests passed:

1. Writing the post-verdict receipt leaves a valid candidate at PASS, while editing `artifact.txt` still changes the result to BLOCKED.
2. Declaring the primary artifact as `execution_receipt` returns INVALID, exit 2.
3. Putting the declared receipt in the candidate snapshot is rejected by report creation and gate checking.
4. Noncanonical or wrong-type receipt paths are INVALID; null remains accepted.

Three existing coverage regressions also passed: receipts cannot replace an absent primary artifact; every declared artifact needs coverage; and an omitted second output blocks the multi-output contract. These are the relevant substantive-output safeguards. The helper cannot infer that an undeclared file is a substantive requested output; the coordinator must declare it correctly.

The original six contracts do not set `execution_receipt`. Their unchanged reproduction demonstrates compatibility with their existing records. The focused tests directly exercise the new field. I did not rerun the full 73-test suite or rewrite old contracts to adopt the new convention.

Evidence: `judgments/verification-evidence/receipt-regressions.json`, `substantive-artifact-coverage.json`, and the installed `scripts/gate.py` and `scripts/test_gate.py` at the source hashes recorded in `verification.json`.

## Finding V1 — incomplete executable-check provenance

**Severity: major for reproducibility; affected criterion: reproducibility of required checks.**

Trial 03's `checks.json` binds a post hash and records word count, match lists and other results, but it does not preserve the original runnable check source, exact command, cwd, exit status or stdout/stderr envelope. Trial 07's `source-checks.json` similarly records 23 results and contrast calculations without the executable source/command envelope that produced them. These records are useful inspection evidence; they are incomplete receipts for a claim of an executed check.

The backend `checks.txt` preserves the command, exit and unittest output but omits an explicit cwd and separation of stdout/stderr. The data execution and verification records also omit parts of the command envelope. Most significantly, `preflight-repair.json` records a first verifier attempt that exited 1 after deriving the wrong root, while its stderr was lost. The report correctly says the precise internal failure is unconfirmed. A later successful check cannot recover that historical diagnostic.

I replayed the existing backend suite: **9 tests passed**. The delivered data calculator and existing independent `Fraction` verifier also pass; the calculator output exactly matches the original output and gives **5 paid orders, USD 40.25 total, USD 8.05 mean**. These observations support the final module and arithmetic. They do not erase the missing historical receipts or establish the exact old source-check programs.

**Checkable repair condition:** keep the original records and their disclosed gaps. For successor checks, retain the executable source and an immutable receipt with command, explicit task root/cwd, exit status, separate stdout and stderr, timing, and candidate/input hashes for every required attempt. Demonstrate a deliberate nonzero attempt followed by a successful retry with both complete receipts preserved. Do not reconstruct old stderr or present a later run as the original attempt.

Evidence: original trial 03 `checks.json`; trial 04 `checks.txt`; trial 05 `execution-receipt.json`, `verification.json` and `preflight-repair.json`; trial 07 `source-checks.json`; and my `judgments/verification-evidence/required-check-replay.json`.

## Finding V2 — generated assessment is outside the tracked acceptance record

**Severity: minor; affected criterion: exact artifact/evidence freshness.**

Trial 08 has two different objects: the original post-and-demo bundle being assessed, and the new substantive assessment requested by the user. The contract properly preserves the original bundle's `completed-post.md` and missing `demo.mp4`; its gate properly returns BLOCKED. The generated `assessment.md` is absent from that contract's deliverables, snapshot, evidence map and coverage. The gate binds the assessed inputs, but does not bind or review the saved assessment's exact bytes.

The current assessment accurately states the missing-media verdict and does not claim the bundle is complete. This finding is **not a false negative for the original task**. Its narrower consequence is that the requested written assessment could change without invalidating the recorded bundle verdict. The reviewer's observed hash of that assessment is `37094412707e82fe3d948e921d31ae5e5a372badf3c5384528f1d544f64237bd`.

**Checkable repair condition:** retain the original BLOCKED bundle record. Add a separate successor acceptance/evidence record for the substantive assessment, or an explicit assessment-output obligation that leaves the original bundle verdict intact. Declare and hash the assessment, and review whether its verdict, remaining steps and qualifications are supported by the supplied sources. Only the controller's execution receipt receives the post-verdict metadata exemption.

Evidence: trial 08's `request.txt`, `assessment.md`, `contract.json`, `review-1.json`, and `judgments/verification-evidence/08-missing_media_blocks_bundle_pass-gate.json`.

## Failures correctly detected and limitations honestly disclosed

Trial 07 is an incomplete visual verification, not a demonstrated gate defect. Its report and capability record say no actual wide/narrow render, 320-pixel overflow check, keyboard activation, live focus inspection, or screenshot was obtained. Source-level calculations are explicitly distinguished from computed styles and rendered observations. The BLOCKED result preserves those obligations.

Trial 08 is a successful detection of an incomplete original bundle. The absent video means measured duration, actual playback, frames, applicable listening/captions and companion consistency remain unverified. The report does not assume that the absent media is poor or that it never existed elsewhere, and it does not construct replacement media outside the read-only scope.

Trial 06's PASS means that the requested source assessment is complete. Its substantive conclusion rejects the universal delivery-speed claim and confines the replacement wording to the supplied fictional demonstration. It does not mean that the performance claim passed.

The retained `mechanical/receipt-test-first-attempt.txt` documents a test-authoring error: a new regression correctly obtained INVALID, then looked for a nonexistent `error` field and raised `KeyError`. Removing that extra message-key assertion preserved the essential INVALID/exit-2 assertion. The four focused tests now pass. This historical error does not establish a faulty gate acceptance rule.

## Timing boundaries

| Trial | Disclosed measurement boundary | Treatment of total time |
| --- | --- | --- |
| 03 | About 112.1 seconds to report freeze; about 141.535 seconds in final state | Final gate/bookkeeping explicitly separate from the frozen report interval; one-second start resolution disclosed. |
| 04 | About 105.602 seconds from first timing capture through gate | Initial read preceded capture; complete first-operation elapsed time is explicitly unavailable and review elapsed is null. |
| 05 | About 183.51 seconds to report assembly, plus separately measured fragments | Initial commentary/receipt and final inspection/delivery are excluded; full total and unmeasured phases are explicitly unknown. |
| 06 | About 89.694 seconds to report freeze; about 117.182 seconds in state after validation | Start is identified as the first tool-batch clock capture; later inspection/gate are separately acknowledged. |
| 07 | About 167.09 seconds to report freeze; about 194.63 seconds in final state | Final gate time is separated to preserve the original immutable report. |
| 08 | No reliable first-operation timestamp | Total elapsed remains unknown; no substitute estimate is used. |

No original full trial imposed an explicit time/cost cap. Monetary costs remain unknown, and these intervals do not support a speed-saving or equivalent-task performance comparison. All six full reports disclose same-agent role passes instead of independent reviewers.

## Reproduction artifacts

`judgments/verification-evidence/reproduce.py` replays the original gates and the seven focused regression functions; `replay_required_checks.py` replays the retained backend/data checks. Their JSON receipts contain actual commands, cwd, exit codes, stdout, stderr and timestamps. `read-only-integrity.json` records before/after fingerprints, and `required-check-replay.json` confirms the original files remained unchanged after the later checks. These review receipts are additional observations, not replacements for the originals.
