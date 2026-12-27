# JP Proofcraft

**By [Jeferson Propheta](https://github.com/jpnulls) · Version 2.2.0**

A multipurpose agent skill that builds, reviews, and repairs work against a concrete definition of done.

**Design · Content · Language · Verification**

Start with your goal. A short wizard resolves the essential context, selects the relevant task profile, and starts the work. Each critic must reach **9/10 by default**, with passing checks, current evidence, and no unresolved major or blocking issue. The default is **until pass**. Round and time limits are optional.

[Open the visual usage guide](https://jpnulls.github.io/gauntlet-loop/) · [Read the skill](skills/jp-proofcraft/SKILL.md) · [Release notes](CHANGELOG.md) · [Comparison and usage boundaries](docs/comparison.md)

## A distinctive name, the same project

**JP Proofcraft replaces the Gauntlet Loop invocation name.** Use **`jp-proofcraft`** to distinguish this skill from other gauntlet workflows. The repository remains `jpnulls/gauntlet-loop` so existing project links continue to work. The canonical package is now [skills/jp-proofcraft](skills/jp-proofcraft).

If your client still has a separately installed `gauntlet-loop` package, update or replace that installation using your client's skill manager. A public repository update does not automatically update every local installation.

## Install

With the [Agent Skills CLI](https://github.com/vercel-labs/skills):

```bash
npx skills add jpnulls/gauntlet-loop --skill jp-proofcraft
```

Select your supported agent in the installer. Alternatively, copy the complete [skills/jp-proofcraft](skills/jp-proofcraft) directory into your client's skill directory. Keep its references, templates, licenses, and scripts together.

Then send:

```text
Use JP Proofcraft. Start the setup wizard.
```

Or provide a brief directly:

```text
Use JP Proofcraft to improve this product page.
Audience: small business owners.
Goal: help visitors understand the offer and start a trial.
Requirements: preserve pricing, existing features, and the brand.
Use defaults. Ask only for missing essentials.
```

The installed name is `jp-proofcraft`. Use `@jp-proofcraft`, `$jp-proofcraft`, or `/jp-proofcraft` only where your client supports that invocation style; a plain-language request also works. Installing a skill does not add unsupported commands to a host's interface.

The wizard collects the outcome and context, task-appropriate quality preferences, and optional limits or caveats. It reuses supplied information and does not ask for approval between ordinary repair rounds. Use the requested language for the conversation and keep the existing product locale unless the brief asks for a change.

**New in 2.2.0.** A team can send each critic a [separate assignment](skills/jp-proofcraft/references/protocol.md#bound-reviews) and reject a response from a different contract, evidence map or round, even when the files are identical. The [Factory adapter](skills/jp-proofcraft/references/factory-adapter.md) shows how to apply this to planning, generation, repair and release without giving reviewers deployment authority.

## Seven task profiles

The controller selects a profile from the task. You can name one explicitly, and hybrid requests combine the relevant obligations without adding more critics.

| Profile | What good work must establish |
| --- | --- |
| **Interfaces and visual design** | A usable primary action, coherent identity, readable content, responsive layouts, and relevant states. |
| **Code, backend, and automation** | Correct behavior, clear boundaries, compatibility, data integrity, and relevant failure handling. |
| **Research and decision support** | Supported claims, comparable options, counterevidence, calibrated uncertainty, and a useful decision. |
| **Data, calculations, and spreadsheets** | Defined metrics, sound transformations, correct units, traceable formulas, and meaningful reconciliation. |
| **Communication and marketing** | A recognizable reader problem, useful benefit, supported claims, fitting voice, and a clear intended action. |
| **Documents, presentations, and operational plans** | Useful structure, complete information, feasible actions, dependencies, and a working delivered format. |
| **Video, audio, and explanatory media** | A clear message, appropriate pacing and sound, accurate captions, playback, and honest proof status. |

A backend repair does not need a cinematic treatment. A launch caption does not verify its accompanying film. Every requested deliverable has its own acceptance obligations. See [task profiles](skills/jp-proofcraft/references/task-profiles.md).

## Four critics, adapted to the task

| Critic | Evaluates |
| --- | --- |
| **Design** | The solution's structure and fitness for its purpose: architecture for code, reasoning structure for analysis, or composition and interaction for visual work. |
| **Content** | Correctness, completeness, useful outcomes, and support for consequential claims. |
| **Language** | Clear and faithful communication: prose, terminology, interface labels, code names, or errors as relevant. |
| **Verification** | The delivered result's behavior, calculations, sources, format, or visual integrity. This is Visual QA on rendered work. |

Each role has five task-specific criteria scored from 0–2. Freeze their concrete meaning before building. Positive scores and deductions require evidence; an average cannot hide a failed category. A serious unresolved defect prevents PASS even when the scores reach nine.

Before building, map material requirements to observations and ask what plausible wrong result could still pass. Close the exposed gap. Where an executable check can reveal a real blind spot, exercise a relevant known-bad case in an isolated fixture. Content and Verification assess this mapping within their existing reviews; this does not add another mandatory critic or approval round.

Independent critics run concurrently when supported, or in waves when slots are limited. A host without subagents uses four separate passes and discloses that limitation. Four headings alone are not independent review.

The machine role `visual_qa` is retained for compatibility; its user-facing role is **Verification** or **Visual QA**, according to the task. The [rubric](skills/jp-proofcraft/references/rubric.md) explains the scoring anchors.

## Different visual briefs deserve different directions

Visual work uses a small direction step before the first substantial build:

- **Preserve:** repair or extend an established identity and design system.
- **Evolve:** improve a direction while retaining what makes it recognizable.
- **Explore:** develop independent work or an explicitly different concept.

Fresh exploratory work considers two or three concise concepts, chooses one, and builds one candidate. The choice comes from the subject, audience, content, and intended action. It does not require an extra brainstorming agent or multiple complete builds.

The run records a compact signature of structure, narrative, imagery, type roles, density, and meaningful interaction. Explicit alternatives are compared with the supplied or accessible prior result. Changed colors alone do not establish a new direction. Available project history helps reveal repetition; absent history is reported honestly, and cross-project reuse is opt-in.

A rendered review checks whether the implemented result follows the direction. Brand consistency, familiar controls, accessibility, and usefulness remain requirements. No novelty guarantee or automatic global memory is claimed. See [visual direction](skills/jp-proofcraft/references/visual-direction.md).

## How the loop works

```mermaid
flowchart TD
  A["Resolve the goal and acceptance conditions"] --> B["Build or repair one candidate"]
  B --> C["Check required outcomes and freeze evidence"]
  C --> D["Review four task-specific dimensions"]
  D --> E{"All acceptance conditions met?"}
  E -->|Yes| F["Deliver the passing candidate"]
  E -->|No| G{"Useful repair within budget?"}
  G -->|Yes| H["Combine findings into one repair"]
  H --> B
  G -->|No| I["Deliver the best evaluated candidate and gaps"]
```

One writer applies coordinated repairs. Critics inspect the same frozen candidate. A complete current four-critic review already counts as the final review, including in round one; it is not repeated merely to confirm a pass.

### Choose a limit only when you need one

| Mode | Behavior |
| --- | --- |
| **Until pass — default** | Continue useful repairs until the agreed acceptance conditions hold. No implicit two-round cap. |
| **1 round** | Build or refine and evaluate one candidate. |
| **2 rounds** | Evaluate a candidate, repair once if needed, and evaluate the changed result. |
| **N rounds** | Evaluate at most N candidate versions. |
| **Time limit** | Apply an explicit deadline to the whole run, including intake, building, tools, and review. |
| **Hard cost limit** | Requires reliable metering with pre-call reservation or a provider-enforced ceiling. |

For a bounded run, add:

```text
Use at most 2 rounds and 15 minutes for the entire run.
If the target is not reached, return the best evaluated result and remaining issues.
```

One round is one evaluated candidate. A changed artifact needs fresh affected evidence; completing missing evidence for the same unchanged candidate does not create another round. A budget stop is not PASS. Unknown costs remain unknown, and a hard cost cap cannot be promised without the required host capability.

The terminal states are **PASS**, **ROUND_LIMIT**, **TIME_LIMIT**, **COST_LIMIT**, **BLOCKED**, **STALLED**, and **STOPPED**. Only PASS means the agreed acceptance conditions were met. The skill saves a checkpoint when possible; it does not create an always-running background service.

## Evidence that matches the deliverable

New contracts use **schema 3**. They declare primary deliverables, required coverage, permitted evidence kinds, and an observable meaning for every criterion in `criterion_observations`. Every contract also has `command_checks`: a map of required executable checks, or an empty object when the task needs no commands. The verifier checks declared coverage and required reviewer references. A source file cannot silently stand in for a required rendered view or behavioral test.

For executable checks, freeze the argument list, working directory, relevant input files and timeout before running `gate.py run-check`. It captures the attempt's exit result, complete stdout/stderr byte logs, elapsed capture window and input hashes before and after execution. Failed attempts remain available; retries use new paths. The gate validates the receipt against the frozen command and run identity, then checks the declared inputs and logs against the reviewed snapshot. Missing, failed, input-mutating or stale attempts cannot satisfy that command gate.

`gate.py check` is read-only. **`run-check` executes the authorized command with the host's existing permissions; it is not a sandbox or authenticated attestation.** It uses an argument list without a shell. Undeclared inputs, inherited environment and external services are not automatically fingerprinted. Include dependencies that affect the result and inspect the actual evidence. The helper cannot establish that an observer listened, a source supports a claim, or an artistic judgment is correct. Missing evidence remains **unverified**.

For media, technical decoding and audio levels do not establish musical fit or intelligibility. Required listening must actually occur. Hybrid deliverables retain separate coverage obligations, so a passing post cannot conceal an unreviewed video.

Run the deterministic checks:

```bash
python3 -m unittest discover -s skills/jp-proofcraft/scripts -p 'test_*.py' -v
```

Python 3.10+ enables the verifier and command capture. Without it, the coordinator applies the acceptance conditions explicitly and discloses the unavailable deterministic check; it must not claim that the schema-3 executable gate passed. Schema-1 and schema-2 records remain readable with explicit warnings about controls they do not enforce. See the [execution protocol](skills/jp-proofcraft/references/protocol.md) for commands, receipt inclusion and compatibility behavior.

## What improved in 2.2.0

**Four review errors that passed in 2.1.0 were caught in 2.2.0.** In a [reproducible comparison](examples/review-integrity-2.2/README.md), both versions accepted the complete control. With bound reviews enabled, 2.2.0 prevented all seven deliberately flawed records from passing. The earlier verifier caught three.

The difference matters when the files stay the same but the task changes. A reviewer can approve a translation into Spanish, for example. If the brief changes to Portuguese, that review no longer applies. The new verifier also detects a reused round, reassigned evidence IDs and a score paired with the default “Not reviewed yet.” message.

**Four reviewer assignments used 39.9% fewer bytes** when each critic received only its own rubric. The [measurement](examples/review-integrity-2.2/README.md#how-much-context-goes-to-reviewers) compares two ways of sending the same task, from 12,465 to 7,486 bytes of compact JSON. It measures the messages themselves. Whole-task time, cost and output quality require separate measurements.

[Run the comparison](examples/review-integrity-2.2/compare.py) · [113 passing tests](https://github.com/jpnulls/gauntlet-loop/actions/runs/52174980264) · [Earlier evaluations and limits](docs/validation.md) · [Related approaches](docs/comparison.md)

## Keep the loop efficient

Share one evidence bundle across critics, combine repairs by root cause, and recheck affected dependencies. Load only the applicable task profile and references. Reuse valid evidence on intermediate rounds, then complete the required full review on the final frozen candidate. Stop after a valid pass.

Use concise records for small tasks. Do not manufacture visual work, extra frameworks, repeated interviews, or new speculative features to make a simple task look substantial. For a speed comparison, keep the task and acceptance checks fixed. Include setup, waiting, repairs and final review in elapsed time, and record the cost when available.

Record the earliest observable start before optional reading or research. If timing began late, label that measured window and leave unknown whole-run time unknown. A captured command's duration is not the complete workflow duration. For self-maintenance, freeze the active controller, rubric and verifier before editing them, judge the update under those rules, and separately exercise its new behavior.

## Craft references and optional capabilities

Bundled adapters apply **Emil Design Engineering**, **Emil's Apple Design interpretation**, **Unslop**, **Humanizer**, and **Ponytail** when they fit the task. **Hallmark** adds relevant usability checks; **Agent-Reach** fills necessary research-access gaps; **Hairline** adds a useful visual explanation; **Anatomy** explains a necessary mechanism; **Caveman compression** keeps internal role packets concise.

These are selective tools and lenses inside one controller. Their names do not prove execution, and they do not introduce another review loop. Actual external operations require the appropriate installed capability and authorization. See [integrations](skills/jp-proofcraft/references/integrations.md) and [sources and attribution](skills/jp-proofcraft/references/sources.md). No affiliation with upstream authors or Apple is implied.

## Watch the workflow illustration

[![JP Proofcraft workflow illustration](docs/assets/jp-proofcraft-demo-poster.jpg)](https://jpnulls.github.io/gauntlet-loop/#demo)

[Watch the 40-second film](https://jpnulls.github.io/gauntlet-loop/#demo) · [Download MP4](docs/assets/jp-proofcraft-demo.mp4) · [Source and credits](demo/README.md)

The film uses the current **JP Proofcraft** name and installation command. It illustrates the default until-pass workflow, optional limits, four task-specific critics, and honest stop conditions with a fictional example. It is not a recording of a live run or evidence of achieved scores or speed. The existing cinematic soundtrack is preserved.

The film was made with Lemo-Opuscar's production workflow, original motion design, and original music. English captions are included.

## Package and contribution

| File | Purpose |
| --- | --- |
| [SKILL.md](skills/jp-proofcraft/SKILL.md) | Controller, wizard, acceptance rules, and delivery. |
| [Task profiles](skills/jp-proofcraft/references/task-profiles.md) | Domain-specific criteria and evidence. |
| [Visual direction](skills/jp-proofcraft/references/visual-direction.md) | Meaningful exploration and deliberate consistency. |
| [Intake](skills/jp-proofcraft/references/intake.md) | Essential questions, defaults, and caveats. |
| [Engineering](skills/jp-proofcraft/references/engineering.md) | Ponytail adapter and behavior checks. |
| [Distribution](skills/jp-proofcraft/references/distribution.md) | Documentation and launch work when requested. |
| [Contract template](skills/jp-proofcraft/assets/contract.example.json) | Machine-readable starting configuration. |
| [Verifier](skills/jp-proofcraft/scripts/gate.py) | Deterministic record validation. |

Report a reproducible issue or share an evaluated result using the [contribution guide](CONTRIBUTING.md). The [quality roadmap](docs/quality-roadmap.md) and [adoption plan](docs/adoption-plan.md) identify further evidence milestones. Credit **JP Proofcraft by Jeferson Propheta** and link to this repository. Citation metadata is in [CITATION.cff](CITATION.cff).

## License

Copyright © 2026 **Jeferson Propheta**. Documentation and skill instructions: **CC BY 4.0**. Original code, tests, and JSON templates: **MIT**. The original demo film, cover, and captions are **CC BY 4.0**; its included font retains the [SIL Open Font License](demo/fonts/OFL.txt). See [LICENSE](LICENSE) and [source attribution](skills/jp-proofcraft/references/sources.md). Retain upstream credits when sharing adaptations.
