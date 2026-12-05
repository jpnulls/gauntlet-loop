# Gauntlet Loop

**By [Jeferson Propheta](https://github.com/jpnulls)**

**[Open the visual usage guide](https://jpnulls.github.io/gauntlet-loop/)** to install the skill, choose a run length, and copy a prompt for your project.

[![Gauntlet Loop visual usage guide](docs/assets/guide-preview.jpg)](https://jpnulls.github.io/gauntlet-loop/)

An agent skill that builds, reviews, and repairs a deliverable until four critics meet the agreed quality bar—or a real execution limit is reached.

**Design · Content · Language · Visual QA**

The package and its workflow are **100% English**: instructions, intake questions, examples, reviews, reports, code comments, and generated deliverable text.

The default is **at least 9/10 in every category**, with working behavior and current evidence. Pick one round for a fast assessed version, two rounds for one repair opportunity, or keep going until it passes.

## Watch the workflow

[![Gauntlet Loop — 40-second workflow walkthrough](docs/assets/demo-poster.jpg)](https://jpnulls.github.io/gauntlet-loop/#demo)

**[Watch the 40-second demo](https://jpnulls.github.io/gauntlet-loop/#demo)** · [Download MP4](docs/assets/gauntlet-loop-demo.mp4) · [Source and credits](demo/README.md)

Made with Lemo-Opuscar's production workflow, original motion design, and original music. English captions are included. This is a workflow explanation with an example budget and quality target; it does not present invented execution results.

## Install

With the [Agent Skills CLI](https://github.com/vercel-labs/skills):

```bash
npx skills add jpnulls/gauntlet-loop --skill gauntlet-loop
```

The CLI lets you select a supported agent and installs to the current project by default. Its current Node.js requirement is documented upstream. Alternatively, copy the complete [skills/gauntlet-loop](skills/gauntlet-loop) directory into your client's skill directory. Keep its references, templates, license, and scripts together.

Use `$gauntlet-loop` in clients that support dollar-prefixed skill invocation, `/gauntlet-loop` where slash invocation is supported, or ask your agent to use Gauntlet Loop explicitly. Subagents, browser access, and tool execution depend on the host. Python 3.10+ enables the optional deterministic verifier; the skill itself is Markdown instructions.

## Start with a goal

Start with `Use $gauntlet-loop.` The skill opens a short setup wizard for your goal, style/quality, and optional limits/caveats. It then works autonomously. **The default is until every critic reaches the target; there is no two-round cap unless you choose one.**

```text
Use $gauntlet-loop to improve this product page.
Audience: small business owners. Goal: explain the offer and start a trial.
Design: AAA, editorial, warm, restrained motion.
Budget: 2 rounds and at most 15 minutes.
Caveats: preserve pricing, existing features, brand colors, and accessibility.
```

Or simply:

```text
Use $gauntlet-loop. Improve this project until all four critics pass.
Use the defaults and ask only what is missing.
```

For a quick pass:

```text
Use $gauntlet-loop on this project. Aim for AAA craftsmanship and natural English.
Use at most 2 rounds. Preserve the existing features and prices.
```

The skill asks about the outcome, audience/context, design/voice, budget, and caveats in one short batch. It reuses information already supplied. A sufficiently clear request or an instruction to use defaults starts execution immediately.

## What the four critics evaluate

| Critic | Evaluates |
| --- | --- |
| Design | Direction, composition, identity, interaction craft, consistency. |
| Content | Usefulness, completeness, accuracy, information structure, coherence. |
| Language | Clarity, voice, specificity, faithful meaning, idiomatic locale. |
| Visual QA | Layout, adaptation, legibility, states, delivery integrity. |

Each critic rates five criteria from 0–2. The controller adds them to a 0–10 score. Positive scores and deductions require evidence. An average cannot hide a failed category, and a serious defect blocks approval even when a total reaches nine.

Missing evidence is **unverified**, not an assumed pass. For rendered work, Design and Visual QA must inspect actual screenshots or rendered pages. For plain text, the contract explicitly maps these roles to presentation and output integrity.

Relevant engineering checks sit beside the four scores: build/type checks, meaningful behavior tests, critical user flows, and applicable security, accessibility, and performance checks. Ponytail guides the smallest complete implementation of the agreed requirements.

## How the loop works

```mermaid
flowchart TD
  A["Agree on the brief and budget"] --> B["Build or repair one candidate"]
  B --> C["Check behavior and freeze evidence"]
  C --> D["Review four dimensions"]
  D --> E{"All acceptance conditions met?"}
  E -->|Yes| F["Deliver the approved candidate"]
  E -->|No| G{"Useful repair within budget?"}
  G -->|Yes| H["Merge findings by root cause"]
  H --> B
  G -->|No| I["Deliver the best evaluated candidate and gaps"]
```

Critics inspect the same frozen version. The writer applies one coordinated repair batch. The loop preserves evaluated candidates, so a worse final experiment does not erase a better result.

### Choose the duration

| Mode | What it permits |
| --- | --- |
| **Until pass — default** | Continue while useful repairs remain. Diagnose stagnation instead of repeating the same edits forever. |
| **1 round** | Build/refine and evaluate one candidate. No hidden second build after the review. |
| **2 rounds** | Evaluate the first candidate, repair once, evaluate again. |
| **N rounds** | Evaluate at most N candidate versions. |
| **Time or cost limit** | Bound the whole run, including setup and review; combine with a round cap if desired. |

One round means one candidate assessed. Completing evidence or a full review of the same unchanged candidate does not spend another round. A changed artifact does. A budget can end with unmet criteria; the result is reported honestly.

## Designed to avoid repeated work

- Run independent critics concurrently where the host supports it; use waves when slots are limited.
- Collect one shared evidence bundle instead of rendering separately for each critic.
- Fix obvious build failures before expensive review.
- Repair shared causes together, then recheck affected dependencies.
- Reuse valid evidence on intermediate rounds; visible-copy and style changes invalidate affected visual checks.
- Require one full review of all four dimensions on the final candidate, then stop.
- Load references as needed and keep critic reports compact.
- Keep a small resumable checkpoint instead of restarting the interview after an interruption.

No measured speedup is claimed. Elapsed time depends on the artifact, scope, host model, tools, and evidence coverage. A skill does not create an always-running background service.

## Craft references

The bundled adapters incorporate **Emil Design Engineering**, **Emil's Apple Design interpretation**, **Unslop**, **Humanizer**, and **Ponytail**. Cinematic quality means deliberate visual direction and pacing where appropriate. Frequent operational work should remain immediate.

Version 1.1 adds selective capabilities without changing the four critics:

| Capability | Its job in Gauntlet |
| --- | --- |
| **Agent-Reach** | Retrieve missing source material when native tools are insufficient. Content still checks the claims. |
| **Hallmark** | Add relevant interface and visual-audit checks inside Design and Visual QA. |
| **Hairline** | Add a restrained line illustration only when it provides useful meaning or character. |
| **Anatomy** | Explain a necessary mechanism when a simpler explanation is insufficient and the work fits the budget. |
| **Caveman compression** | Keep internal role packets concise while preserving exact constraints, uncertainty, and evidence. |

The default compression adapter works during normal dispatch. The actual `caveman-compress` operation requires an installed capability, an explicitly scoped file, and a provider authorized to receive that content. The package distinguishes **adapted guidance** from **actual tool execution**. It does not claim that upstream tools ran merely because their principles were applied.

The package keeps one controller. External plugins and their global hooks are not required. [Selective integrations](skills/gauntlet-loop/references/integrations.md) explain triggers and boundaries. [Sources and attribution](skills/gauntlet-loop/references/sources.md) identify authors, licenses, adaptations, and primary engineering references. No affiliation with upstream authors or Apple is implied.

## Verification and limits

The Python helper verifies report structure, criterion arithmetic, round limits, evidence references, and content fingerprints. It rejects stale files, missing proof, invalid numbers, and partial/cached review as grounds for approval. It does not determine artistic truth, inspect pixels, authenticate reviewers, or prove dependency coverage. The coordinator and critics are responsible for those judgments.

The initial release was checked with 39 deterministic tests and a one-round plain-text task using four separate critic contexts. That exercise also identified and corrected unnecessary evidence-record overhead for plain text. This is functional validation, not a cross-model design benchmark or a measured speed comparison.

The [1.1.0 validation record](docs/validation.md) adds four independent reviews of the instruction package, ten adversarial workflow cases, and browser checks of the visual guide. The [guide case study](examples/visual-guide/README.md) preserves its original source and three concrete review findings.

A [one-round pricing-card example](examples/pricing-card/README.md) includes source facts, the delivered copy, actual timing, and an explicit disclosure of the same-agent fallback used when worker slots were full.

Run the included tests:

```bash
python3 skills/gauntlet-loop/scripts/test_gate.py
```

See the [execution protocol](skills/gauntlet-loop/references/protocol.md) for `snapshot`, `new-report`, `contract-hash`, and `check` commands. New report templates start with unknown scores and unverified checks.

The final result reports **PASS**, **ROUND_LIMIT**, **TIME_LIMIT**, **COST_LIMIT**, **BLOCKED**, **STALLED**, or **STOPPED**, along with the four actual scores, elapsed time, completed checks, and any remaining issue. Only PASS means the agreed acceptance conditions were met.

## Package

| File | Purpose |
| --- | --- |
| [SKILL.md](skills/gauntlet-loop/SKILL.md) | The operating workflow. |
| [Intake](skills/gauntlet-loop/references/intake.md) | Brief, defaults, and English intake questions. |
| [Rubric](skills/gauntlet-loop/references/rubric.md) | Twenty criteria and anchored scoring. |
| [Craft lenses](skills/gauntlet-loop/references/craft.md) | Design, content, language, and visual checks. |
| [Engineering](skills/gauntlet-loop/references/engineering.md) | Ponytail adapter and behavior gates. |
| [Selective integrations](skills/gauntlet-loop/references/integrations.md) | Research, audits, useful visual explanations, and internal compression. |
| [Public distribution](skills/gauntlet-loop/references/distribution.md) | Documentation and launch work when the user requests it. |
| [Protocol](skills/gauntlet-loop/references/protocol.md) | Evidence records, commands, and recovery. |
| [Contract template](skills/gauntlet-loop/assets/contract.example.json) | Machine-readable starting configuration. |
| [Verifier](skills/gauntlet-loop/scripts/gate.py) | Deterministic acceptance checks. |

## Share a useful example

The [creator kit](docs/creator-kit.md) includes a demo outline, a copyable prompt, attribution, and claim boundaries. The [contribution guide](CONTRIBUTING.md) explains how to report a defect or share a reproducible run. [Release notes](CHANGELOG.md) record changes.

If Gauntlet helps your workflow, star the repository and share a small example of what it improved. Credit **Gauntlet Loop by Jeferson Propheta** and link to this repository. Citation metadata is available in [CITATION.cff](CITATION.cff).

## License

Copyright © 2026 **Jeferson Propheta**. Documentation and skill instructions: **CC BY 4.0**. Original code, tests, and JSON templates: **MIT**. The original demo film, cover, and captions are **CC BY 4.0**; its included font retains the [SIL Open Font License](demo/fonts/OFL.txt). See [LICENSE](LICENSE) and the [source attribution](skills/gauntlet-loop/references/sources.md). Retain upstream credits when sharing adaptations.

## Next evidence milestones

The [quality roadmap](docs/quality-roadmap.md) describes the paired evaluation pilot and compatibility checks still needed. The [adoption plan](docs/adoption-plan.md) connects those results to creator demonstrations and genuine user adoption. The [wizard example](examples/wizard/README.md) records the default setup-to-execution flow.
