# Creator kit

JP Proofcraft by **Jeferson Propheta** gives an agent four focused critics and a clear stopping rule. It reviews Design, Content, Language, and Visual QA, then repairs concrete findings within the chosen budget.

[Try the visual guide](https://jpnulls.github.io/gauntlet-loop/) · [Repository](https://github.com/jpnulls/gauntlet-loop) · [Full instructions](../skills/jp-proofcraft/SKILL.md)

## Ready-to-share walkthrough

[Watch the 40-second film](https://jpnulls.github.io/gauntlet-loop/#demo) or [download the MP4](assets/gauntlet-loop-demo.mp4). The [cover](assets/demo-cover.png), [English captions](assets/demo-en.srt), [validation record](assets/demo-validation.json), and [rebuildable source](../demo/README.md) are included.

The film follows Lemo-Opuscar's production workflow and uses original motion design and music. It explains the process; it is not a recording of an autonomous run. Keep that distinction when sharing clips. The original film and cover are available under CC BY 4.0 with credit to **Jeferson Propheta (@jpnulls)**. [Credits and dependency licenses](../demo/CREDITS.md) explain the separate terms for the production kit and font.

## Record a real run

Use a disposable copy of this repository and its `docs/index.html` as the starting page. Record the commit, installed skill version, agent and model, available tools, and elapsed time. Keep the original page so viewers can compare it with the delivered version.

Install the skill in that project:

```bash
npx skills add jpnulls/gauntlet-loop --skill jp-proofcraft
```

Start with this request:

```text
Use $jp-proofcraft on docs/index.html.

Audience: someone trying JP Proofcraft for the first time.
Goal: help them install the skill, choose a run length, and copy a useful prompt.
Design: AAA craft, simple, elegant, with purposeful motion.
Budget: at most 2 rounds and 15 minutes for the entire run.
Requirements: preserve the install command, links, author credit, all four critics,
the 9/10 threshold, English text, and the meaning of every budget option.
Keep the prompt builder working with keyboard and touch.

Use the current project. Ask only for missing essentials.
Return the best evaluated version, actual scores, completed checks, and any gaps.
```

Clients may use `/gauntlet-loop` or the skill name in plain text. The setup is repeatable; the exact scores and edits can vary with the agent, model, and available evidence. Two rounds allow an initial review and one evaluated repair. A first-round pass ends the run immediately.

## A 60-second recording outline

| Time | Show | Explain |
| --- | --- | --- |
| 0–8 seconds | The original page and one observable problem, if present. | What the audience needs to do. |
| 8–18 seconds | The request, with its round and time limits visible. | The budget covers the whole run. |
| 18–32 seconds | Actual critic findings and their evidence. | Every category must reach the target. |
| 32–45 seconds | The repair, or the reason no repair was needed. | Which concrete issue changed. |
| 45–55 seconds | The delivered page and an important interaction. | Show what works and what remains. |
| 55–60 seconds | The final status and repository URL. | Invite viewers to reproduce the run. |

Label cuts and time compression. Keep the complete run receipt available with the recording. If the run stops at a limit or lacks a required capability, show that outcome. A simulated animation should be labeled as an explanation, with illustrative scores identified as such.

## Claims a demonstration can support

- Four scored review roles, a default target of at least 9/10 each, and explicit stopping states.
- The chosen run's observed findings, edits, elapsed time, and completed checks.
- Selective adapters for craft, retrieval, verification, illustration, and compact internal briefs.

Claims need additional evidence before publication: a percentage speedup, token savings, reliable performance across models, or a claim that the skill consistently beats another workflow. AAA is the intended craft standard. A passing record does not certify artistic quality or prove that a human authored the result. An adapted upstream lens is different from executing that upstream tool.

## Draft launch copy

The following is a draft for the project author to review and publish:

> I built JP Proofcraft to give coding agents a clearer review process: Design, Content, Language, and Visual QA, each scored against the same brief. Set one round, two rounds, or continue until all four pass. You receive the actual result and any remaining gaps when the budget ends.
>
> The visual guide builds a prompt you can copy. Try it on a small project and share the result: https://jpnulls.github.io/gauntlet-loop/
>
> Source and installation: https://github.com/jpnulls/gauntlet-loop

Optional closing line: “If it helps your work, a GitHub star helps others find it.”

## Credit and links

Use **“JP Proofcraft by Jeferson Propheta (@jpnulls)”** when naming the project. The root [CITATION.cff](../CITATION.cff) provides citation metadata. Preserve the [licenses](../LICENSE) and [upstream attribution](../skills/jp-proofcraft/references/sources.md) when redistributing adaptations. No upstream author or company endorsement is implied.

- [Usage guide](https://jpnulls.github.io/gauntlet-loop/)
- [Repository](https://github.com/jpnulls/gauntlet-loop)
- [Selective capabilities](../skills/jp-proofcraft/references/integrations.md)
- [Report a reproducible issue or example](https://github.com/jpnulls/gauntlet-loop/issues/new/choose)
- [Adoption plan](adoption-plan.md)
