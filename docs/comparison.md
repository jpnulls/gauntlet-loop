# JP Proofcraft and adjacent workflows

Research date: **2026-12-05 (America/Sao_Paulo; December 6 UTC)**. Proofcraft baseline: **2.0.1**; implementation at the time: **2.1.0**.

## Conclusion

**No exclusive quality-control mechanism or comparative superiority was demonstrated.** Proofcraft combines acceptance criteria, separate criticism, repair loops, evidence records and deterministic record validation. Close alternatives already implement substantial parts of that approach. A different name, four reviewers or a particular combination of features does not establish novelty or better results.

Proofcraft's defensible distinction is a **portable acceptance policy for mixed deliverables**: one contract can cover code, calculations, research, documents, interfaces and media, with separate evidence obligations for every primary output. That can be useful without replacing a specialist workflow. Whether this breadth improves outcomes enough to justify its overhead remains unmeasured.

The comparison began with 2.0.1. The 2.1.0 section below distinguishes implemented checks from baseline evidence; it does not claim a completed comparative benchmark.

## Capability comparison

The table reports documented mechanisms, not results from running the projects. “Not established” means the inspected material did not establish a capability; it does not prove absence throughout a repository.

| Project | Relevant documented capability | Evidence and review control | Implication for Proofcraft |
| --- | --- | --- | --- |
| **Superpowers** | Separate implementation and task review, spec and quality verdicts, repair/re-review loops, final review and persistent progress records. | Fresh verification commands and actual output; review packages tied to task commit ranges; explicit handling of unresolved findings. | Independent criticism, iterative repair and proof before completion are established patterns. Four critic roles alone do not demonstrate additional value. |
| **Anthropic Ralph Loop** | Repeated autonomous work on the same task, retaining changes in files. | A stop hook repeats the prompt until a completion-promise string or iteration limit. | Continuing until a condition is met is commonplace. Proofcraft supplies a richer acceptance policy; it does not introduce the loop. |
| **GSD Core** | Requirement-to-test mapping, review orchestration, per-deliverable coverage and explicit uncertainty. | Covered-input digests detect stale verdicts; typed verification entries connect deliverables to evidence; judgment-dependent or insufficiently verified results receive separate handling. | Exact-candidate freshness and typed per-deliverable evidence are not exclusive to Proofcraft. |
| **Impeccable** | Design criticism, heuristic scoring, actionable findings and persistent review history. | Isolated qualitative and detector/browser assessments; finding IDs explain score improvements; degraded independence is disclosed. | Visual critique, separated assessments, evidence-linked scoring and follow-up already have specialist implementations. |
| **Hallmark** | Deliberate visual direction, structural variety, rendered inspection and repair. | Rendered lint, differentiated finding policies, fresh-context hero and finish reviews, and recapture after fixes. | Visual direction and independent render inspection are not novel. Proofcraft's broader, less prescriptive policy serves a different scope. |

Primary methods: [Superpowers review](https://github.com/obra/superpowers/blob/main/skills/subagent-driven-development/SKILL.md), [Superpowers verification](https://github.com/obra/superpowers/blob/main/skills/verification-before-completion/SKILL.md), [Ralph README](https://github.com/anthropics/claude-plugins-official/blob/main/plugins/ralph-loop/README.md), [GSD coverage](https://github.com/open-gsd/gsd-core/blob/next/docs/COMMANDS.md), [GSD freshness](https://github.com/open-gsd/gsd-core/blob/next/docs/how-to/verify-and-ship.md), [Impeccable critique](https://github.com/pbakaus/impeccable/blob/main/skill/reference/critique.md), [Hallmark skill](https://github.com/Nutlope/hallmark/blob/main/skills/hallmark/SKILL.md), [Hallmark review gates](https://github.com/Nutlope/hallmark/blob/main/skills/hallmark/references/gates.md).

## The policy distinction and its limits

Proofcraft 2.0.1 requires every primary deliverable to have declared coverage in new schema-2 runs. It fixes criterion meanings before building, blocks acceptance on unresolved material findings, and distinguishes missing evidence from a favorable judgment. Those rules can prevent a completed caption, attractive interface or polished report from concealing an absent companion deliverable.

There is a specific default-policy difference from GSD: its documented SUMMARY coverage block is optional and older summaries retain a prose-based path. Proofcraft makes coverage mandatory for its new format. This is a useful enforcement choice, not a new evidence technique. See [GSD's coverage contract and fallback](https://github.com/open-gsd/gsd-core/blob/next/docs/COMMANDS.md).

The 2.0.1 standard-library verifier provides a portable record-checking layer. Its gate does not execute checks, authenticate reviewers, discover omitted requirements or prove observations true. A poorly chosen contract can produce an internally consistent pass.

### Implemented in the 2.1.0

Schema 3 requires explicit criterion meanings and a `command_checks` map. `run-check` executes authorized frozen commands and records full byte logs, exit results, elapsed capture windows and before/after input hashes. The gate binds receipts to the command specification, run identity and reviewed inputs/logs. `check` remains read-only. Capture is neither a sandbox nor authenticated attestation; undeclared dependencies and observation truth remain outside its guarantee. See the [protocol](../skills/jp-proofcraft/references/protocol.md).

The workflow also challenges plausible wrong results before building, establishes early timing scope and freezes the old evaluator during self-maintenance. These are implemented controls. The [current campaign](../examples/self-review-2026-12-06/README.md) records their executed evidence and review status.

Neither version demonstrates that four critics beat fewer under an equal budget, that 9/10 predicts human preference, or that repairs reliably improve results. Startup and records consume effort. No speedup, cost saving or comparative quality advantage is established.

## When to use which

**Prefer Proofcraft** when a task combines materially different outputs, an omitted or unverified companion would matter, and the current workflow lacks a coherent acceptance record. Examples include a calculation with a decision memo, or an interface with factual copy and a presentation. Its value is making the required observations and incomplete states explicit across those outputs.

**An existing specialist workflow is sufficient** when it already supplies the relevant checks and review: Superpowers or GSD for an established development process; Impeccable or Hallmark for a focused visual task. Adding a second controller can duplicate reviews and bookkeeping without adding coverage. Ralph addresses continuation; any separate acceptance policy should be chosen for a concrete verification gap.

For a small reversible edit, the full four-role record may offer little practical benefit. For work requiring unavailable observation, specialist expertise or human judgment, a process score cannot substitute for that missing capability.

## Inspected versions and sources

| Project | Version or branch observed | Version source |
| --- | --- | --- |
| Superpowers | Latest release **v7.0.2**, short commit `22f0b46`; methods inspected on `main`. | [Release](https://github.com/obra/superpowers/releases/tag/v7.0.2) |
| Ralph Loop | Plugin manifest **1.0.1**, `main`. | [Manifest](https://github.com/anthropics/claude-plugins-official/blob/main/plugins/ralph-loop/.claude-plugin/plugin.json) |
| GSD Core | Latest release **v1.24.0**, short commit `9302bb7`; methods inspected on default branch `next`. | [Releases](https://github.com/open-gsd/gsd-core/releases) · [Package](https://github.com/open-gsd/gsd-core/blob/next/package.json) |
| Impeccable | Package **4.13.1**, `main`. | [Package](https://github.com/pbakaus/impeccable/blob/main/package.json) |
| Hallmark | Skill header **2.0.0**, `main`; not independently established as its latest release number. | [Skill header](https://github.com/Nutlope/hallmark/blob/main/skills/hallmark/SKILL.md) |

The comparison uses current GSD Core, following the [original project's migration notice](https://github.com/gsd-build/get-shit-done/blob/main/README.md). It does not use the archived project's capabilities as the current baseline.

## Research limits

This was bounded primary-source research across five alternatives. Branch URLs are mutable; release identifiers do not pin every inspected file. No competitor was executed or benchmarked. Baseline inspection covered instructions, protocol and rubric; the update checked relevant schema-3 gate logic, not the complete implementation. These findings establish overlap and policy distinctions, not exhaustive novelty or measured superiority.
