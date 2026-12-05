# Visual direction

Use this reference inside JP Proofcraft when the deliverable has a visual surface.
Derive its character from the subject, audience, content, and intended action.
Distinctiveness must improve the work; it is not a substitute for usefulness.
For nonvisual tasks, skip this reference and its exploration steps.

## 1. Choose the appropriate mode

Infer the mode from the brief and existing artifact; record it with the direction.
Ask only when an unresolved choice would materially change the requested outcome.

| Mode | Use when | Preserve or change |
| --- | --- | --- |
| `preserve` | Repairing or extending an established artifact or design system. | Keep its identity and familiar behavior; correct the actual defects. |
| `evolve` | Improving an existing direction or performing a scoped redesign. | Retain the recognizable elements and deliberately improve selected weaknesses. |
| `explore` | Creating independent visual work or explicitly requesting alternatives. | Find a direction specific to this brief; compare with available relevant prior work. |

An additional screen in the same product normally uses `preserve`, not a new theme.
A request for a different concept uses `explore` while honoring fixed brand constraints.
The user's explicit direction wins, including a request for a familiar visual style.
Never replace a working design system merely to increase apparent variety.

## 2. Ground the direction before building

Identify the subject, audience, primary action or understanding, and available content.
Use the subject's actual materials, imagery, vocabulary, data, and working conditions.
If essentials are absent, resolve them through the existing intake; do not invent a business.
State a concise visual premise and the one element that should be memorable.
That element can be a useful interaction, photograph, typographic treatment, or data view.
It must have a role in the user's experience rather than provide decoration alone.

For fresh exploratory work, consider two or three compact concepts before implementation.
Describe each in one or two sentences: its structure, defining treatment, and task fit.
Compare them against the brief, choose one, and build one candidate.
Do this within the current planning pass; do not dispatch another brainstorming agent.
Do not build multiple complete alternatives unless the user requested those deliverables.
Skip this exploration for localized repairs, an exact supplied direction, or established systems.
Present a choice to the user only when their preference is necessary to resolve the brief.

Review the chosen plan for generic convergence before writing the implementation.
Would the same structure and treatment be proposed for an unrelated product with new labels?
If so, identify the task-specific reason for it or revise the weakest choice.
Do not give every project the same hero, card grid, type pairing, or transition sequence.
Do not replace one repeated look with another compulsory palette or editorial template.
Unslop, Emil, Apple, and Hairline are useful lenses, not a mandatory house style.

## 3. Record a compact structural signature

Keep this in `direction.json` inside the current run checkpoint, or its equivalent.
Use concrete descriptions of the intended result; palette and font names alone are insufficient.

```json
{
  "mode": "explore",
  "subject": "Museum collection",
  "audience_job": "Find an object and understand its context",
  "premise": "A collection-led experience that makes browsing the primary action",
  "structure": "Browsable object index followed by interpretive context",
  "first_view": "Collection objects and filtering controls",
  "narrative": "Discovery first, explanation on demand",
  "type_roles": "Editorial headings with restrained interface labels",
  "imagery": "Consistently photographed collection objects",
  "density": "Compact browsing with generous interpretive sections",
  "geometry": "Image-led groups with quiet controls",
  "palette_role": "Neutral reading surface; accent reserved for selection",
  "motion_role": "Explain filtering and preserve spatial context",
  "comparison": "No accessible prior design history"
}
```

Adapt these fields to slides, documents, illustration, video, and other visual surfaces.
For example, `first_view` may describe a cover or opening scene; `structure` may describe pacing.
Record the chosen direction, not an extensive transcript of concept exploration.

## 4. Compare meaningful alternatives

Use supplied examples and accessible, authorized prior artifacts as comparison evidence.
Prefer the current project's most recent relevant directions; a few records are sufficient.
For an explicit alternative, identify at least two meaningful differences from the reference.
At least one must concern structure, narrative, or dominant imagery, within fixed constraints.
Changes to color, font names, corner radius, or decorative animation alone do not qualify.
Explain briefly how the differences serve the same audience or a changed purpose.
If the user's fixed constraints leave insufficient freedom, disclose that conflict instead of cheating it.

This comparison is a review heuristic, not a numerical originality score or novelty guarantee.
New independent work should receive the same scrutiny when it repeats an available prior recipe.
Intentional consistency within a brand is a valid decision; record the reason rather than penalizing it.
Do not use arbitrary random seeds, dates, or palette roulette as evidence of creativity.

Keep reusable direction history inside the authorized project or its existing checkpoint area.
Each entry needs the signature, artifact location, evaluation state, and brief context.
Reuse evaluated results as references; do not present an abandoned plan as a delivered design.
If history is unavailable, proceed from the current brief and record `comparison: unavailable`.
Never pretend to remember prior sessions or compare against artifacts you cannot access.
Cross-project history is opt-in and limited to authorized material; do not assume account-wide access.
Exclude private content from public examples and sanitize any deliberately shared history.

## 5. Check the delivered surface

Inspect the actual rendered candidate, not only the direction statement or source code.
Check that its structure, hierarchy, imagery, and dominant treatment implement the chosen premise.
When comparison is required, inspect the relevant views together where possible.
The Design critic must identify observable, task-specific choices and any unexplained convergence.
A claimed difference in `direction.json` earns no credit if the rendered result repeats the old structure.
Keep usable navigation, readable content, accessibility, responsiveness, and brand fidelity as requirements.
Preserve familiar control behavior even when the composition is distinctive.

Give motion a purpose: feedback, spatial continuity, explanation, or appropriate occasional delight.
Consider interaction frequency; repeated work usually benefits from restrained, fast responses.
Respect reduced-motion preferences and avoid blocking the primary action for a cinematic entrance.
When motion adds no value, omit it. Static work does not need animation to qualify as crafted.
After a repair, revisit only affected direction decisions and evidence; do not restart concept exploration.

## 6. Keep the cost proportional

Resolve direction once before the first substantial build and reuse it across the repair loop.
Use existing content and references first; visual exploration does not require fresh web research.
When references help, extract complementary principles such as composition and imagery treatment.
Avoid copying another product's branding or inheriting an entire template from one reference.
Use one shared rendering/evidence bundle for the four critics.
Stop improving visual novelty when the agreed direction, purpose, and acceptance criteria are met.

## Sources and scope

Original JP Proofcraft synthesis; upstream instructions and assets are not reproduced.
The signature and comparison thresholds are practical heuristics that require outcome testing.

- [Anthropic frontend-design](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md): subject-specific direction, planning, and critique of repeated defaults.
- [Vercel: How to prompt v0](https://vercel.com/blog/how-to-prompt-v0): product surface, context of use, and constraints. Its reported performance figures do not establish this skill's speed.
- [Apple HIG: Branding](https://developer.apple.com/design/human-interface-guidelines/branding): recognizable identity alongside familiar, usable components and content priority.
- [Emil Kowalski: You Don't Need Animations](https://emilkowal.ski/ui/you-dont-need-animations): purposeful motion, interaction frequency, and perceived responsiveness.
- [Wadinambiarachchi et al., CHI 2024](https://arxiv.org/abs/2403.11164): design fixation observed in a specific visual-ideation experiment; not a universal claim about AI design or proof of this policy's effectiveness.
