# Quality roadmap

This roadmap separates implemented controls from planned evaluation work. The [validation record](validation.md) and [2.1.0 self-review campaign](../examples/self-review-2026-12-06/README.md) describe what has actually been checked. Passing verifier tests and reviewing the instructions establish useful foundations; they do not establish superior results across projects, models, or hosts.

## Current groundwork in 2.2.0

Schema 3 teams can bind each critic to the contract, candidate and round. The [Factory adapter](../skills/jp-proofcraft/references/factory-adapter.md) describes how to check effects on a user journey. The benefit across models, providers and production workloads still needs paired measurements.

## Previous groundwork in 2.1.0

Version 2.1.0 implements structured criterion meanings, frozen executable-check specifications, captured command receipts and validation against declared inputs and logs. It also adds a plausible-wrong-result challenge before building, early timing-scope discipline and a frozen evaluator during self-maintenance. These are implemented controls, not evidence that generated work is faster or better. Regression and backend trial outcomes belong to the current campaign.

The [primary-source comparison](comparison.md) establishes no exclusive mechanism. Prioritize evidence that the existing policy earns its overhead rather than adding features to support a novelty claim. The next focused experiments should measure:

- **Check sensitivity:** seed a plausible incorrect result in code, a calculation and factual writing; verify that the acceptance observations detect it, and preserve false passes as failures. Use isolated known-bad fixtures when executable checks are meaningful. Do not replace semantic review with tests that only repeat preferred wording.
- **Stable completion and resume:** interrupt a run, resume the same candidate and contract, and confirm that valid completed work is not rebuilt. During self-maintenance, hold the old controller fixed while testing the proposed replacement; a changed judge must not silently approve itself.
- **Startup and record overhead:** compare a small task with ordinary agent work under the same budget. Measure from the earliest operation through delivery, count duplicate reads and records, and report partial timing windows and unknown costs honestly. Retain necessary evidence while removing demonstrated duplication.

These experiments extend the campaign; they are not claimed completed results. A captured receipt cannot by itself prove that a check detects the wrong answer or that its declared dependencies are complete.

## Earlier evidence and broader milestones

Version 2 adds seven task profiles, typed per-deliverable coverage, and explicit visual direction. The [December 5 campaign](../examples/validation-2026-12-05/README.md) executed all eight catalog scenarios, passed 73 verifier tests, and included three blind comparisons in writing, backend repair, and research. All three comparisons tied; no speed advantage was demonstrated. Actual browser inspections also compared distinct visual directions.

The next evidence milestones are repeated and harder tasks, additional models and hosts, and human assessment. Full vertical coverage at 320 pixels, 200% zoom, broader document/media checks, and independent listening remain outside the completed campaign. The interface pilot below is future work on different tasks. Broader claims should grow with new evidence.

## 1. Run a small paired pilot

Start with three public, reproducible tasks:

| Task | Observe |
| --- | --- |
| Improve a pricing page | Clear offer and copy, preserved prices, responsive layout, keyboard-operable pricing controls. |
| Repair a dashboard flow | Working filters, understandable loading/empty/error states, preserved data and interactions. |
| Improve technical onboarding | Accurate instructions, a successful first-use path, clear English, accessible rendered documentation. |

For each task, compare ordinary agent work with Proofcraft using the same starting revision, brief, model, tools, acceptance conditions, and whole-run budget. Use separate fresh contexts. Record exact host/model versions when available and disclose anything unknown. Do not tune the brief or acceptance conditions after seeing which output wins.

Preserve both artifacts, failures, elapsed time including setup/review, and measured tokens/cost when available. Unavailable telemetry stays unknown. Repeat ambiguous or variable cases before claiming a benefit. Publish pilot findings with their limits; expand coverage where the evidence calls for it.

[Anthropic's skill-creator](https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md) provides a useful reference: baseline comparisons, timing/token records, variance analysis, and human feedback. Its [blind comparator](https://github.com/anthropics/skills/blob/main/skills/skill-creator/agents/comparator.md) describes label-independent comparison.

## 2. Separate correctness from taste

Use executable or directly observed checks for factual requirements, preserved behavior, accessibility failures, and broken flows. Keep those results beside the actual artifacts.

For design and language, compare anonymized A/B outputs in varied order. Use independent reviewers and human feedback; record disagreements. Proofcraft's own four scores describe its run and should not serve as the sole external evidence that it improved the work. A beautiful output with a broken required interaction remains a failure.

Report task acceptance, unresolved defects, elapsed time, available cost, and blind preferences separately. Numerical speed or token-saving claims need equivalent coverage and measured baselines.

## 3. Verify compatibility and everyday behavior

Choose two hosts available for testing, such as Codex and Claude Code. Document each as **tested**, **partial**, or **untested**, with date/version, installation route, invocation, tool availability, critic independence, and observed outcome. An installation succeeds only when the host can invoke the skill and finish the starter task.

Exercise short intake, explicit defaults, one- and two-round limits, unchanged-candidate review, interruption/resume, unavailable tools, and hard cost limits without metering. Include positive and negative invocation cases so ordinary small edits do not acquire unnecessary orchestration. Check required media by actual playback or audition when the task depends on it, and disclose unavailable inspection. These are evaluation requirements, not claims that every case has passed.

## 4. Make improvements compound

Convert real failures into small regression cases. Keep a stable starter fixture and sanitized result records. Review whether an added capability improves an observed outcome enough to justify its time and complexity; retain selective loading and one controller.

Before stronger quality claims, publish the paired cases, compatibility evidence, known limitations, and a stable release reference. Before broader promotion, obtain external reproductions and permission to share them. The [adoption plan](adoption-plan.md) connects this evidence to a practical launch sequence.
