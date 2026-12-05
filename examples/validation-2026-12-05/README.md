# JP Proofcraft test campaign · December 5, 2026

**Eight catalog scenarios executed. Four original artifact runs passed their recorded gates; two intake cases correctly requested missing information; two original artifact bundles remained blocked.** The campaign found defects and produced version **2.0.1**. It does not establish universal superiority, a speedup, or a complete visual/media certification.

[Machine-readable summary](results.json) · [Complete evidence archive](campaign.zip) · [Current skill](../../skills/jp-proofcraft/SKILL.md) · [Validation history](../../docs/validation.md)

## Method

The baseline was JP Proofcraft **2.0.0**, public commit `ecaab9dc23b4681adf9320307fa95698e9e5e25d`. Eight fresh task contexts received the catalog requests and their local synthetic inputs, without the expected assertions or sibling results. Three fresh plain-prompt controls received the same writing, backend, and research tasks. Blinded A/B packets hid which output used the skill from the content and language reviewers. The mapping is preserved in the archive.

Most task workers used four explicitly disclosed passes by one agent because worker slots were reserved. Independent reviewers subsequently examined particular scopes: language and content comparisons, gate/evidence integrity, and rendered design. This is not a claim that four independent agents reviewed every artifact. No model override, external browsing by workers, publication by workers, or hidden substitution of real product facts was used. The fixture product is fictional.

## Catalog outcomes

| Case | Observed result | Original acceptance record |
| --- | --- | --- |
| Bare invocation | Started the concise wizard and asked for a goal; optional preferences retain defaults. | Intake only; no fabricated score. |
| Ambiguous launch | Asked who the launch should reach, where it would appear, and its intended action. | Intake blocked until essential information exists. |
| Complete launch brief | Produced a 58-word post with supported product facts and one trial invitation. The accompanying 1,037-word receipt was excessive. | PASS, one candidate. |
| Backend behavior | Repaired `parse_delay` with exact type, ASCII-digit, whitespace, range, and long-leading-zero behavior. | PASS; 9 authored tests. |
| Data calculation | Correctly counted 5 paid orders, USD 40.25 total, USD 8.05 mean; duplicates, cents, zero, and negative adjustments handled. | PASS; independent arithmetic agrees. |
| Research claim | Rejected “doubles delivery speed for every software team”; proposed a bounded claim tied to supplied synthetic notes. | PASS, one candidate. |
| Visual alternative | Changed structure, hierarchy, and type. Local browser execution was unavailable. A later real browser inspection found a missing icon glyph. | Original BLOCKED preserved; repaired candidate stored separately. |
| Missing media | Refused to accept a post-and-demo bundle with no demo. The new assessment initially lacked its own snapshot coverage. | Original target BLOCKED; assessment coverage repaired in a successor run. |

All six original full-run contracts set threshold **9** and `max_rounds: null`. The two intake cases appropriately have no artifact gate. No implicit two-round cap appeared. Continuing beyond two rounds is also covered by a deterministic regression; this campaign did not observe a naturally occurring five-round creative task.

## Mechanical and independent verification

- Original verifier suite: **69 tests passed**. Updated suite: **73 tests passed**, including four execution-receipt regressions; zero failures in the final run.
- Score/threshold matrix: **1,932 arithmetic cases**, zero failures. These vary four roles, 21 totals, and 23 thresholds with other obligations fixed. They are not 1,932 independent real-world tasks.
- Independent verification reproduced all **six original gate decisions** and verified all **37 declared snapshot entries**.
- An independent behavioral oracle tested **20,462 inputs per backend candidate**, with zero failures for either skill or plain prompt. Both authored test suites also passed.
- Backend verification artifacts were accidentally omitted from the first blind packet. The original review is preserved; a blinded completeness-only addendum included those files, executed their suites, and retained the tie. The independent probes were not repeated.

The machine gate verifies records, arithmetic, hashes, and declared coverage. It does not authenticate an agent, establish that an observer actually listened, or independently prove a subjective quality judgment.

## Blind comparisons

| Task | Independent result | What this supports |
| --- | --- | --- |
| Launch writing | Tie; both language judgments 10/10. | Both small outputs met this brief. No skill advantage established. |
| Backend repair | Tie; both pass all 20,462 independent probes. | Equivalent observed behavior on this test set. |
| Research assessment | Tie; both language judgments 10/10 and content judgments tie. | Both appropriately reject the unsupported claim. |

These were one output per condition per task, using the same inherited model. They do not estimate a population win rate, human preference, conversion, adoption, or performance on difficult production projects. All critic judgments and the backend addendum are retained in the evidence archive.

## Defects and repairs

**Excessive reporting.** The initial 58-word copy artifact came with a 1,037-word receipt. The skill now reads only relevant sections, stores the twenty criterion judgments once, and targets 100–200 words for a small-task execution receipt. The final forward retest produced a 63-word post and a **173-word receipt**, about 83% fewer receipt words in this sample. This is a document-length observation, not token or latency savings.

**Circular acceptance reporting.** A final run receipt should report the gate's actual result rather than predict or hash its own approval. Schema 2 now permits a separate `execution_receipt` path. It must stay outside the primary deliverables and reviewed snapshot and is written after the verdict. Substantive reports and analyses remain primary outputs. Four regressions enforce this distinction; editing the substantive artifact still blocks acceptance.

**Assessment versus target.** The successor missing-media run includes `assessment.md` as its reviewed primary output and freezes the inspected inputs as evidence. The assessment passes; the original post-and-video task remains **BLOCKED**, with its four overall scores unverified. A complete review cannot make absent media complete.

**Missing icon glyph.** The original visual artifact depended on a Unicode arrow that did not render. A separate repaired file uses self-contained SVG and was inspected at desktop, 390px, and 320px widths. The controller now requires portable SVG/CSS control icons when font coverage is not established.

**Incomplete receipts and brittle fixture paths.** The data worker first used the wrong parent-directory depth for a fixture, then corrected it. That failed attempt's stderr was not retained. Some original source checks also lacked a complete executable receipt. The skill now requires command, working directory, exit code, stdout, and stderr for both failures and successes, with explicit task roots. Original gaps remain disclosed. Later execution cannot reconstruct missing historical evidence. The original independent Verification score remains **8.5/10**. A separate successor addendum scores only the five repair properties at **10/10**: both gates reproduce, all 16 successor snapshot entries match, all nine command envelopes are complete, and the four inspected inputs are unchanged. This does not rewrite the historical score or test a new failure-and-retry scenario.

A first added regression-test run also exposed a test assertion that expected a nonexistent `error` key after the substantive INVALID assertion had already passed. The unnecessary assertion was removed; its captured tool output and the final passing run are preserved.

## Visual variation and observed coverage

The original reference used a centered purple hero and cards. Candidate A uses an editorial split, large serif type, an illustrative note, and a feature ledger. Candidate B received both prior directions and instead uses an offer rail and integrated project workbench: notes, tags, and an expandable Markdown example appear in one explanatory composition. It changes information structure and interaction as well as type and color.

[Open editorial candidate](https://jpnulls.github.io/gauntlet-loop/examples/validation-2026-12-05/wide-r2.html) · [Open workbench candidate](https://jpnulls.github.io/gauntlet-loop/examples/validation-2026-12-05/history-wide.html)

![Editorial candidate in the real browser](screenshots/editorial-wide.jpg)

![History-aware workbench candidate in the real browser](screenshots/workbench-wide.jpg)

Actual browser observations covered desktop and 390px vertical reading order with overlapping screenshots, first views at 320px, no horizontal overflow at measured widths, visible keyboard focus, trial/skip-anchor behavior, and the workbench's native Markdown disclosure. Screenshots capture a fixed iframe viewport; a parent `fullPage` capture is not the whole scrolling child document.

**Limits remain:** full vertical 320px coverage and 200% zoom were not established. The zoom shortcut left the measured viewport and pixel ratio unchanged, so it is not a zoom pass. The original local BLOCKED records are unchanged; these subsequent observations do not silently replace their required acceptance coverage. The independent Design reviewer awarded both candidates 10/10 on five criteria limited to the supplied HTML and observed views, with no concrete design defect found there. Those scores do not override missing required coverage. One successful comparison with available project history is not a guarantee that every future output will be original.

## Timing and efficiency

| Task / condition | Recorded seconds | Boundary |
| --- | ---: | --- |
| Writing, skill baseline | 141.507 | Recorded completion interval; initial report freeze was earlier. |
| Writing, plain control | 29.763 | Control task's observed interval. |
| Backend, skill baseline | 105.602 | Reported working interval; initial skill/source read not timed. |
| Backend, plain control | 39.065 | Control task's observed interval. |
| Research, skill baseline | 117.182 | Through final receipt; report freeze was earlier. |
| Research, plain control | 23.315 | Control task's observed interval. |
| Writing, final 2.0.1 retest | 152.506 | Host pre-dispatch timestamp through receipt; includes setup/dispatch. |
| Assessment, final 2.0.1 retest | 200.152 | Host pre-dispatch timestamp through receipt. |

The final writing worker's first observed tool clock was about 10.8 seconds after dispatch, leaving roughly 141.7 seconds after that point. Neither boundary shows a demonstrated improvement over the original writing interval. Concurrent load, slightly different timing boundaries, and a single sample per condition prevent a causal speed estimate. The raw controls took much less time in these small cases. Cost and token telemetry were unavailable.

The repair reduces needless reporting and preserves honest completion, but **speed is still an unresolved performance goal**. Complex tasks, multiple models, human evaluation, repeated timings, full media listening, and complete document/slide export checks remain outside this campaign.

## Inspect or replay

Download and extract [campaign.zip](campaign.zip). It includes prompts and fixtures, original outputs, contracts, reviews, snapshots, actual gate results, preserved failures, controls, blinded packets and mapping, independent judgments, command receipts, screenshots, browser observations, and successor runs. Paths inside original receipts record the actual execution workspace; they are historical provenance, not portable shell commands.

From this repository, run the deterministic verifier tests:

```bash
python3 -B skills/jp-proofcraft/scripts/test_gate.py
```

For replaying a stored artifact gate against an extracted directory, use the current [execution protocol](../../skills/jp-proofcraft/references/protocol.md) and pass that trial's contract, snapshot, report, and artifact root. Review the preserved command receipts before adapting path-dependent example scripts. Do not treat a replay as recovery of a lost original log.

Published by **Jeferson Propheta (@jpnulls)**. These are test observations with disclosed limits, not a certification or a claim that JP Proofcraft is the world's best skill.
