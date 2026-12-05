# Quality roadmap

This is planned evaluation work. The [validation record](validation.md) describes what has actually been checked. Passing verifier tests and reviewing the instructions establish useful foundations; they do not establish superior results across projects, models, or hosts.

Version 2 adds seven task profiles, typed per-deliverable coverage, and explicit visual direction. Small backend, data, research, communication, and negative-evidence trials are recorded. The next goal is paired outcome evaluation across these domains, with actual visual rendering and human taste review where relevant. Broader claims should grow with that evidence.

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
