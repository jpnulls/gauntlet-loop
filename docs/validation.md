# Validation record

## JP Proofcraft 2.2.0 · 2026-12-27 (America/Sao_Paulo)

The [paired comparison and reproduction steps](../examples/review-integrity-2.2/README.md) cover eight synthetic verifier cases and two assignment layouts. Both versions accepted the complete control. With bound reviews enabled, 2.2.0 caught seven of seven deliberately flawed records, up from three. Sending role-specific descriptions removed 4,979 bytes from the four assignments in this fixture. The measurements cover review integrity and dispatch size. Earlier evaluations below address other questions.

## JP Proofcraft 2.1.0 · 2026-12-05 (America/Sao_Paulo)

The [self-review campaign](../examples/self-review-2026-12-06/README.md) records the frozen 2.0.1 baseline, implemented 2.1.0 changes, candidate trials, regression results and current review status. The directory uses December 6 in UTC; the review began on December 5 in São Paulo. This section separates baseline observations and implementation from the campaign's eventual acceptance decision.

### Baseline findings

The baseline's 73 regression tests and 25 additional independent probes passed. These results supported the existing verifier's tested behavior; they did not establish a general quality advantage. A small writing exercise produced a 91-word notice that preserved the required facts. Its timing marker followed the initial reads, so the recorded duration was a partial window, not trustworthy whole-run elapsed time. The campaign preserves that limitation.

The current [five-project comparison](comparison.md) found substantial overlap with Superpowers, Ralph Loop, GSD Core, Impeccable and Hallmark. It established no exclusive mechanism or comparative superiority. The defensible distinction is a portable mixed-deliverable acceptance policy, including mandatory coverage in new Proofcraft contracts. That distinction still needs outcome and overhead measurements.

### Implemented changes and their test boundary

Schema 3 requires `criterion_observations` and an explicit `command_checks` map. `gate.py run-check` captures authorized executable checks, including complete byte logs, command identity, bounded timeout, exit result, elapsed capture window, and declared input hashes before and after execution. Gate validation checks those records against the frozen specification and reviewed snapshot. Regression work covers command capture, receipt integrity, stale inputs and compatibility; current counts and exact outcomes belong to the linked campaign rather than a provisional total here.

The workflow now challenges whether a plausible wrong result could satisfy its acceptance checks, exercises a meaningful known-bad case where applicable, and keeps this work inside the existing critics. It also requires an early observable timing marker and a frozen old controller/rubric/verifier during self-maintenance. These instructions improve the stated method; their practical effect must be judged from executed trials.

`check` is read-only; `run-check` executes a command with existing host authority. Capture is not a sandbox or authenticated attestation. The mechanism cannot establish completeness of declared dependencies, truth of observations, reviewer independence or aesthetic quality. Command duration is not total workflow time. The [protocol](../skills/jp-proofcraft/references/protocol.md) documents these boundaries and older-schema warnings.

The campaign is the source for candidate backend behavior, test results and completion status. No speedup, universal quality improvement or cross-host compatibility conclusion follows from the baseline or implementation alone. Earlier records below remain unchanged.

## JP Proofcraft 2.0.1 · 2026-12-05

The [new eight-scenario campaign](../examples/validation-2026-12-05/README.md) ran all catalog cases, three same-task plain-prompt controls, independent critics with specific scopes, and actual cloud-browser checks. Original blocked outcomes and missing historical logs remain preserved.

**73 verifier tests pass**, including four new receipt regressions. A separate 1,932-case score matrix had zero failures. Independent verification reproduced six original gate decisions and 37 file fingerprints; independent backend probes passed 20,462 inputs for each candidate.

Blinded writing, backend, and research comparisons all **tied**. There is no demonstrated general quality advantage or speedup. The small copy retest reduced its execution receipt from 1,037 to 173 words, but observed elapsed time did not improve. Cost and token telemetry were unavailable.

Fixes separate a post-verdict execution receipt from substantive deliverables, track a review-only assessment independently from its target, require complete command receipts, resolve fixtures from explicit task roots, and use portable control icons. The missing-media successor correctly records **assessment PASS / original target BLOCKED**.

Rendered editorial and workbench candidates differ in composition, hierarchy, type, and product demonstration. Independent Design review found no defect in the supplied views and scored each 10/10 on its bounded rubric. Desktop and 390px vertical sections, 320px first views, keyboard focus, anchors, and the Markdown disclosure were observed. Full vertical 320px coverage and 200% zoom remain unverified; no broad visual acceptance pass is claimed.

This is a small, same-model synthetic evaluation, not a cross-model or human-preference benchmark. The [full report and evidence archive](../examples/validation-2026-12-05/README.md) include raw outcomes, exact timing boundaries, failures, successor checks, screenshots, and limitations.

## JP Proofcraft 2.0.0 · 2026-12-05

The upgrade responds to a launch-copy test that produced accurate but overly procedural text. The audit found material-intake ambiguity, visual-centric criteria, mixed-artifact evidence gaps, and mechanical coverage omissions. These were repaired in the workflow and schema-2 verifier.

### Mechanical verification

**69 tests pass**: the prior 42 and 27 focused regressions. New checks cover primary deliverables in snapshots, typed obligations for every declared output, required reviewer evidence, check evidence types, missing/duplicate/unknown coverage, major-finding/score contradictions, and recorded time/cost limits. An independent code review also found a valid test-only nonvisual case was incorrectly blocked; it was fixed with a regression. Rendered work still requires screenshot evidence. Schema-1 reports remain readable with a limitations warning.

The skill format validator passed. The guide's generated prompt was checked for default until-pass behavior, optional caps, nonvisual profiles without visual-direction instructions, explicit exploration, and invalid-input handling. Local browser rendering could not run because the browser executable was unavailable; no browser-render pass is claimed for this upgrade.

### Separate post-publication browser check

A cloud-browser desktop inspection confirmed that the live guide uses the new name, retains until-pass by default, and removes visual-direction instructions when a nonvisual profile is selected. The before/after examples visibly differ in composition and hierarchy. This inspection found two unsupported arrow glyphs in the after-page; that public illustration now uses self-contained SVG arrows, and the skill explicitly checks font fallback and missing glyphs.

This follow-up is outside the original visual trial and its budget. Its original artifact, evidence, and BLOCKED result remain unchanged. The follow-up does not claim a complete visual pass, mobile coverage, or a measured trial duration.

### Behavioral observations

| Trial | Observed result |
| --- | --- |
| Ambiguous launch request + defaults | Asked for audience, channel, intended action, and demo format before producing artifacts. |
| Defined launch post + storyboard | Delivered both requested text artifacts; one evaluated candidate, PASS. |
| Backend aggregation | Correctly handled malformed rows, first-valid deduplication, pending/paid rows, and exact integer cents; 11 focused test methods passed. |
| Data calculation | Five paid orders, USD 40.25 total, USD 8.05 mean; independently recomputed. |
| Research claim | Rejected the unsupported claim that every software team achieves double speed. |
| Post + unavailable video | Whole bundle remained unverified: ROUND_LIMIT with underlying BLOCKED. |
| Same-brief visual alternative | Changed composition, hierarchy, and typography; source checks passed, but visual/runtime acceptance remained BLOCKED without renders. |

See the [artifacts and measured records](../examples/v2-validation/README.md). These are bounded synthetic trials, mostly with four disclosed controller passes; they are not a paired benchmark or evidence that all hosts, domains, or outcomes are equally strong. The eight-case catalog provides reusable future tests, not eight claimed passes. Timing is available for most runs; the visual trial's missing initial marker is disclosed rather than reconstructed. Cost telemetry was unavailable.

## Historical validation

The records below describe earlier Gauntlet Loop versions. Their names, test counts, and examples are preserved as history.

Reviewed on **December 4–5, 2026**. This record separates instruction review, executable checks, and browser observations. It does not establish a universal quality score or a measured speedup.

## Skill 1.1.1

- Personal-skill format validation passed.
- **42 deterministic verifier tests passed**, including continuing beyond two rounds with `max_rounds: null`, per-critic configurable thresholds, an explicit two-round cap, and immediate PASS after a first complete verified review. These are verifier regressions, not evidence of five real autonomous build rounds.
- A fresh agent opened the three-part wizard from a bare invocation, then accepted a supplied task with “use defaults” and started without another confirmation. Its contract retained `max_rounds: null` and threshold 9.
- The task completed with four independent critic contexts in two waves and one passing candidate. It stopped without a duplicate confirmation review. Measured execution was 107.6 seconds; earlier setup time was not metered and cost was unknown. See the [reproducible wizard example](../examples/wizard/README.md).
- This update clarifies hard-cost preflight and actual audition for relevant media. Neither is a claim that the current host can enforce spending or independently judge audio by listening.

## Skill 1.1.0

Four separate critics reviewed the same 14-file instruction package in fresh contexts. They had the artifact and rubric, and did not receive one another's conclusions. Since the artifact was a text package, Design and Visual QA used the rubric's explicit nonvisual interpretation.

| Role | Five criterion points, in rubric order | Total | Material findings |
| --- | --- | ---: | --- |
| Design | 2, 2, 2, 2, 2 | 10/10 | None observed. |
| Content | 2, 1.5, 2, 2, 2 | 9.5/10 | None observed. |
| Language | 1.5, 2, 2, 2, 2 | 9.5/10 | None observed. |
| Visual QA / integrity | 2, 2, 2, 2, 2 | 10/10 | None observed. |

The remaining minor suggestions were to clarify unmetered hard cost caps, separate duration from cost in one phrase, expose the text-evidence exception earlier, and pin more upstream revisions. They did not prevent the reviewed package from meeting its default threshold. Scores assess these instructions and the observed evidence; they do not certify future generated artifacts.

The review-scope fingerprint is `afab3e64493dc307988f74217bd67331048a5a4c55a219244de46a37f1ed8ae2`. Its [file manifest](validation/skill-1.1.0.json) specifies the exact source. This identifier hashes a path-to-file-SHA map using Python's default JSON separators and sorted keys; it is deliberately labeled separately from a `gate.py` snapshot ID.

## Executable checks

The integrity reviewer ran these commands against the reviewed package using Python 3.12.16:

```text
python3 -B scripts/test_gate.py
39 tests passed; exit 0.

python3 -B scripts/gate.py contract-hash assets/contract.example.json
b8d8552342b2435c7b7f20dd6a0b16becca176fb35c5ba2a400b577377c05811
Exit 0.
```

All 12 local Markdown-link occurrences, covering 10 unique destinations, resolved. The installed candidate passed the skill format validator. The verifier checks declared records and file bytes; it does not inspect pixels or authenticate a reviewer's judgment.

A separate source-based adversarial review checked ten cases: failing one-round output, a failed second candidate, stagnation, missing evidence at the round cap, missing mandatory or optional capabilities, partial Agent-Reach retrieval, conflicting Hallmark style advice, unnecessary Hairline decoration, Anatomy under a short budget, and compression of exact constraints and unknown facts. No material contradiction was found. That review did not execute the upstream integrations.

## Visual guide

The guide received an independent source review followed by actual desktop and 390 px browser checks. Copy controls, combined round/time budgets, invalid-minute handling, layout, and console errors were checked. The [case record](../examples/visual-guide/README.md) preserves the original source, concrete findings, and corrections.

## Forward writing exercise

A fresh task used the revised skill to produce a [fictional product's pricing card](../examples/pricing-card/README.md), with one round and a five-minute cap. It completed in 107.77 seconds with a 40-word artifact and a passing verifier result. Because all worker slots were occupied, it explicitly used four passes by one agent. This exercise checked the documented fallback and selective omission of unnecessary capabilities; its scores are not independent-agent validation.

## Boundaries

This release has no cross-model design benchmark, measured token-saving percentage, or comparison proving a speed improvement. Optional upstream capabilities are described accurately as adaptations or actual executions. The Lemo-Opuscar film is a labeled workflow walkthrough; it is not a recording of an autonomous agent run.
