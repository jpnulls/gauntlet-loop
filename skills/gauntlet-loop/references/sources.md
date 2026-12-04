# Sources, attribution, and boundaries

Gauntlet Loop is an original orchestration skill authored by **Jeferson Propheta**. Sources were reviewed on **2026-12-04**. The bundled lenses are concise, newly worded adaptations; they do not install or reproduce entire upstream skills. Upstream projects may change after this date. No affiliation or endorsement is implied.

## Specialist sources

| Source | Author / license | Use in this package |
| --- | --- | --- |
| [Emil Design Engineering](https://github.com/emilkowalski/skills/blob/main/skills/emil-design-eng/SKILL.md) | Emil Kowalski; [MIT](https://github.com/emilkowalski/skills/blob/main/LICENSE) | Interaction craft and appropriate motion, summarized in `craft.md`. |
| [Apple Design](https://github.com/emilkowalski/skills/blob/main/skills/apple-design/SKILL.md) | Emil Kowalski; MIT as above | Immediate feedback and interruptible movement. This is Emil's interpretation of Apple talks. |
| [Designing Fluid Interfaces](https://developer.apple.com/videos/play/wwdc2018/803/) | Apple, WWDC 2018 | Primary conceptual reference, linked rather than redistributed. |
| [Unslop](https://github.com/heydamir/unslop) | Damir Sokolovsky; [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) | Product-specific visual direction and refinement. Adapted into the Design lens; the original multi-pass workflow is replaced by the shared Gauntlet controller. |
| [Humanizer](https://github.com/blader/humanizer) | Siqi Chen; [MIT](https://github.com/blader/humanizer/blob/main/LICENSE) | Natural editorial voice and preservation of supported meaning. Condensed into the Language lens. |
| [Ponytail](https://github.com/DietrichGebert/ponytail) | DietrichGebert; [MIT](https://github.com/DietrichGebert/ponytail/blob/main/LICENSE) | Minimal complete implementations and meaningful checks. Adapted in `engineering.md`; no global hooks or persistent plugin state. |
| [Gauntlet Loop reference](https://github.com/robonuggets/gauntlet-loop) | Jay E at RoboNuggets; CC BY 4.0; technique credits Matt Shumer | Reference-based criticism and concern about score inflation. This package executes its own four-critic loop and adds fixed criteria, evidence verification, budgets, and state. |

Retain these credits and indicate changes when redistributing adaptations. Own authorship of this controller does not transfer ownership of upstream contributions. Upstream MIT notices apply to any upstream text/code later copied substantially; this package links upstream projects and supplies original paraphrases, not their implementations.

## Primary engineering references

- [Building effective agents](https://www.anthropic.com/research/building-effective-agents), Anthropic, 2024-12-19: simple orchestration patterns, parallel evaluation, and evaluator–optimizer loops. Use architectural ideas; the page notes that tooling has since changed.
- [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents), Anthropic, 2026-01-09: outcomes and actual tool evidence matter more than an agent's claim of success.
- [Harness design for long-running application development](https://www.anthropic.com/research/harness-design-long-running-apps), Anthropic, 2026-03-24: independent evaluation, practical design criteria, and the possibility of plateauing or regressing results.
- [Building strong safety evaluations](https://www.anthropic.com/research/building-strong-safety-evaluations), Anthropic, 2026-11-13: measurement validity and documented grading. Applying these measurement disciplines to creative review is our engineering inference, not a claim that this article validates artistic scores.
- [Agent Skills specification](https://agentskills.io/specification): portable `SKILL.md` packaging and progressive disclosure.

## What is original here

The four-role rubric, compact intake, round definition, dependency-aware review policy, acceptance predicate, stopping rules, record protocol, Python verifier, and tests were written for this package. The default threshold of nine and the stagnation policy are configurable product choices, not scientifically proven universal constants.

Do not describe this skill as proven to produce a particular speedup, guaranteed AAA results, human authorship, or AI-detector evasion. It makes quality requirements inspectable and repeated work more selective. Its real performance depends on the host model, available tools, artifact, and chosen scope.
