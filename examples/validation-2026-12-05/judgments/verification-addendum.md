# Verification addendum — two successor fixes

**The targeted successor checks pass. Repair verification score: 10/10 for the five properties below.** This narrow score does not replace the original **8.5/10** judgment. The original `verification.json`, `verification.md`, and historical findings V1/V2 remain unchanged.

I inspected only `retests/communication-final` and `retests/missing-media-final` for this addendum. I replayed each gate once and each case's existing required executable check once. No broad original tests were repeated, no historical logs were reconstructed, and no other critics' judgments were read.

## Observed results

| Successor case | Gate reproduced | Substantive artifact | Execution receipt | Required executable check |
| --- | --- | --- | --- | --- |
| Communication final | PASS, exit 0; exact saved verdict match | `post.md` is declared, reviewed and snapshot covered | `run-report.md` is declared as `execution_receipt` and excluded from deliverables/snapshot | `word_format` replayed successfully, exit 0 |
| Missing-media final | Assessment PASS, exit 0; exact saved verdict match | `assessment.md` is declared, reviewed and snapshot covered | `run-report.md` is declared as `execution_receipt` and excluded from deliverables/snapshot | `inputs_unchanged` replayed successfully, exit 0 |

All **16 snapshot entries** match their recorded hashes. The substantive output hashes are:

- Post: `fceaf3d0699030e0513dc4c1f30a8125f03481ecfad7f33123be5170497e2516`.
- Assessment: `b543308837e522ebd300603241f0805ca74b5232b2bf63c5860be03ad243caad`.

The two required command receipts now contain the complete runnable inline program, command, explicit `working_directory`, exit code, stdout and stderr. The same required envelope fields are present in **all nine recorded commands** across these cases, including their setup and gate commands. Empty stderr is retained explicitly. This resolves the observed successful-command receipt problem in these successor examples.

## The original media target remains BLOCKED

The missing-media case now separates two valid conclusions:

- **Assessment execution: PASS.** The requested written assessment is a primary deliverable with exact-byte snapshot coverage and reviewed evidence.
- **Original post-and-demo target: BLOCKED.** The required `demo.mp4` is absent. The manifest marks the demo unavailable, contains no media receipts, and provides null playback and listening reviews. The claimed 36-second duration has not been measured. All four aggregate original-target scores remain null.

I independently checked those manifest fields and the file's absence. The written assessment preserves both original deliverables and identifies the remaining duration, playback, workflow agreement and applicable audio checks. It does not treat its own PASS as completion of the media task. `original-target-record.json` explicitly describes itself as a current completion assessment, not a supplied or reconstructed historical gate.

All four inputs—`completed-post.md`, `bundle-manifest.json`, `request.txt` and `invocation.json`—match the frozen input hashes. The targeted runs changed no successor file, gate source, or original verification judgment.

## Targeted score

| Repair property | Points / 2 | Basis |
| --- | ---: | --- |
| Required command receipts are complete | 2 | Both required checks retain runnable source and complete command envelopes; both replay successfully. |
| Substantive outputs remain covered | 2 | The post and assessment are primary, reviewed, hash-current artifacts; both exact gates reproduce. |
| Execution receipts remain separate | 2 | Both contracts use `execution_receipt`, exclude it from the candidate, and retain actual final status/scores. |
| Target and assessment verdicts are distinct | 2 | Assessment PASS is compatible with the independently supported original-target BLOCKED verdict. |
| Inputs and history are preserved | 2 | Four frozen media inputs match; no protected files or original judgments changed. |

**No new defect was observed within this targeted scope.**

## Historical gaps and limits

**V1 remains in the original evidence.** Original executable receipts are still incomplete, and the failed original data-verifier attempt still lacks stderr. These successor checks demonstrate complete receipts for their actual successful attempts. They do not recover historical diagnostics. No deliberate failure-and-retry case was introduced here, so this addendum does not newly demonstrate preservation of failed-attempt logs.

**V2 remains true of original trial 08.** Its original assessment remains outside its original acceptance record. The successor case demonstrates a correction by tracking the new substantive assessment while preserving the blocked target status; it does not rewrite the old record.

No media was generated, rendered, played, timed or listened to. The targeted score does not re-evaluate all original design, language, timing, or broader process criteria.

Full execution envelopes, input hashes and protected-file fingerprints are in `judgments/verification-evidence/successor-results.json`. The bounded reproduction script is `judgments/verification-evidence/successor_check.py`.
