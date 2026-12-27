# Changelog

## 2.2.0 · 2026-12-27 (America/Sao_Paulo)

- A team could reuse the same artifact under a changed brief and carry over the wrong review. New schema 3 contracts can set `bind_reviews` to true. Each response must then match the contract, snapshot, evidence map and round. This prevents an evidence ID from silently changing meaning. Scored criteria cannot keep the default unfinished reason. The example enables it. Existing contracts keep their behavior.
- Added `critic-packet` to prepare one role at a time without distributing the other verdicts. The command runs locally and requires no model. Reviewer identity and production quality still need independent evidence.
- Removed the English-only instruction that could overwrite a product's language during repairs. The wizard and guide now distinguish the working language from the product locale.
- Added a portable Factory adapter. It explains when to apply specialist guidance, how to batch corrections and how to test for data loss that leaves counts unchanged.
- Fixed a false rejection when the Python API received a project root through a directory alias, including temporary folders on macOS. Files outside the resolved root remain rejected.


## 2.1.0 · 2026-12-05 (America/Sao_Paulo)

- Added schema 3 with required observable criterion meanings and an explicit `command_checks` map. Tasks without executable checks use an empty map; schema-1 and schema-2 records retain compatibility with limitations warnings.
- Added `gate.py run-check` to execute an authorized frozen argument list and capture the working directory, timeout, run/check identity, input hashes before and after execution, complete byte logs, exit result and elapsed capture window. Existing receipt paths are not overwritten; retries preserve failed attempts.
- Bound executable-check acceptance to the frozen command specification, run identity, declared input files and recorded logs in the reviewed snapshot. Failed, timed-out, launch-error, input-mutating or stale receipts cannot satisfy their command gate. `gate.py check` remains read-only; command capture is neither a sandbox nor authenticated attestation.
- Added a prebuild challenge for plausible wrong results that could pass the proposed checks, using meaningful known-bad fixtures where applicable. Content and Verification review this within the existing four-role workflow.
- Clarified early timing scope and self-maintenance: preserve the earliest observable start, disclose a late timing window, and freeze the old controller/rubric/verifier while evaluating their proposed replacement.
- Added a current primary-source comparison and explicit usage boundaries. No exclusive mechanism, comparative superiority or measured speedup is claimed.
- The [self-review campaign](examples/self-review-2026-12-06/README.md) records baseline observations, candidate test results and review status. Its folder uses the UTC date, December 6. Final review and publication evidence are recorded separately in the campaign receipt.

## Documentation and film branding · 2026-12-05

- Completed active JP Proofcraft branding across the film, captions, poster, cover, creator kit, and production docs. Updated the film’s installation selector to `jp-proofcraft`, showed until-pass as the default, and aligned the fourth critic with Verification.
- Preserved the published cinematic audio stream while rerendering the picture. The film remains an explicitly fictional workflow example.
- Corrected obsolete skill links, the creator kit’s invocation, upstream naming, and the root attribution path. Existing repository and Pages addresses remain compatible. Historical evidence is preserved.
- The installed skill remains version 2.0.1; this is a presentation and documentation update.
- A final currency audit verified the deployed guide and media, aligned the roadmap with completed tests, updated the issue-form version example, and separated browser playback evidence from offline film validation.

## 2.0.1 · 2026-12-05

- Ran all eight catalog scenarios, three blinded same-task controls, independent content/language/verification/design reviews with disclosed scopes, and actual cloud-browser visual checks. Published the artifacts and limitations in the [test campaign](examples/validation-2026-12-05/README.md).
- Added an explicit optional `execution_receipt` path. The controller writes this receipt after the gate; it is excluded from primary deliverables and the snapshot. Substantive reports remain reviewed deliverables. Four regression tests bring the verifier suite to 73 passing tests.
- Separated review-only assessment completion from the assessed target's status. A supported assessment of an incomplete post-and-demo bundle can pass while the original target remains BLOCKED.
- Made small-task records proportional, limited reference reads, and kept criterion judgments in one place. A copy retest reduced its receipt from 1,037 to 173 words; elapsed-time improvement was not demonstrated.
- Required complete command receipts for successful and failed checks, and explicit task-root fixture resolution. Historical missing logs remain disclosed rather than reconstructed.
- Required portable SVG/CSS control icons when font coverage is unverified. A missing-glyph defect was repaired and rendered again.
- Kept default threshold 9 and `max_rounds: null`. Blind comparisons tied with plain prompts in this limited sample; no general quality, speed, or originality advantage is claimed.

## 2.0.0 · 2026-12-05

- Renamed the invocation to **jp-proofcraft**, displayed as **JP Proofcraft**, by Jeferson Propheta. The repository URL remains stable; the canonical package is now `skills/jp-proofcraft`.
- Fixed intake so “use defaults” cannot bypass material audience, channel, outcome, or source decisions.
- Added seven task profiles with domain-specific criteria and per-deliverable acceptance. Verification includes Visual QA when relevant; the stable record key remains `visual_qa`.
- Added preserve/evolve/explore visual directions, compact concept selection, structural comparisons, and authorized local direction history. One chosen candidate is built.
- Fixed launch-copy evaluation and separated audience-facing content from run reports.
- Added schema-2 declared deliverables, typed evidence obligations, reviewer coverage, score/finding consistency, and recorded time/cost checks. Schema 1 remains readable with a limitations warning.
- Corrected the visual guide's universal motion/design instruction so nonvisual tasks receive appropriate defaults.
- Added an eight-case behavioral evaluation catalog. The validation record distinguishes executed trials, structural tests, and untested scenarios.

## 1.1.1 · 2026-12-05

- Made the setup wizard and autonomous until-pass default explicit. Round limits are optional and never inferred.
- Clarified that the first complete passing review is final; no duplicate four-critic confirmation is needed.
- Added regression coverage for continuing beyond two rounds, configured per-critic targets, and an explicit two-round limit; 42 tests pass.
- Added hard-cost-cap preflight and actual listening requirements for relevant media reviews.

## Demo soundtrack update · 2026-12-04

- Replaced the isolated plucked notes with an original cinematic score: sampled strings, low brass, a deep pulse, concert percussion, and a controlled build.
- Preserved the approved encoded video stream, timing, and captions.

## 1.1.0 · 2026-12-04

- Added a visual usage guide with a round selector, optional time limit, and copyable prompt.
- Added a 40-second Lemo-Opuscar workflow demo with English captions, original music, production source, and measured delivery checks.
- Added selective capability guidance for Agent-Reach retrieval and Hallmark interface checks.
- Added Hairline for useful line illustrations and Anatomy for necessary mechanism explanations, within the existing run budget.
- Added compact internal dispatch inspired by Caveman, with exact requirements and evidence preserved. Distinguished this adaptation from executing the upstream file compressor.
- Added public distribution guidance, a creator kit, an adoption plan, citation metadata, and issue forms.
- Kept one controller and four scoring critics. Optional capabilities share the same contract, evidence, and stopping rules.

## 1.0.1 · 2026-12-04

- Made the complete workflow English-only, including intake, examples, critic instructions, reports, metadata, and generated text.
- Set the example contract's working language and locale to English.

## 1.0.0 · 2026-12-04

- Released the four-critic build, review, and repair workflow with a default target of 9/10 in each category.
- Added fixed rounds, time and cost limits, evidence reuse, final review requirements, and explicit terminal states.
- Added the Emil/Apple, Unslop, Humanizer, and Ponytail craft adapters.
- Added the Python evidence verifier, contract template, and deterministic tests.
