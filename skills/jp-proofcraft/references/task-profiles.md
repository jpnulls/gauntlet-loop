# Task profiles

Choose the relevant profile before freezing the brief and rubric. Read only its section; combine profiles when the requested deliverables genuinely need different treatment. These are suggested criteria, not extra review stages or mandatory features.

Keep the four machine roles `design`, `content`, `language`, and `visual_qa`. Display the fourth as **Verification**, or **Visual QA** for visual work. Design evaluates the solution or information structure on nonvisual tasks. Verification tests the delivered behavior, reasoning, calculations, or format that matters for that task. Do not require screenshots for a backend function or invent visual work to satisfy a rubric.

Each row below contains exactly five suggested criterion IDs. Give each a concrete observation in the contract before building. Replace an irrelevant criterion with a useful one within the same role before review; do not award full points for an inapplicable check. Preserve five criteria per role and the configured threshold. All mandatory acceptance conditions still apply beyond the scores.

## Select and define success

1. Identify the audience or operator, intended outcome, inputs, output format, and relevant constraints. Infer harmless choices; ask only when missing information materially changes correctness or usefulness.
2. Record one or two observable acceptance conditions and likely failure examples. “AAA,” “viral,” and “production-ready” do not define a test by themselves. Translate them into task-specific conditions without promising popularity or universal perfection.
3. List every requested deliverable and give each its own acceptance obligations and evidence. A passing caption does not verify its video. Shared facts must agree across all deliverables.
4. Separate the audience-facing artifact from the execution report. Include process details in the artifact only when its reader needs them to understand, decide, or act. Keep run scores, tool fallbacks, and orchestration receipts in the report unless requested in the artifact.
5. Match review depth to complexity and consequences. Use concise contracts and focused evidence for small tasks; do not manufacture tests, frameworks, or documentation to make the process look substantial.

## 1. Interfaces and visual design

**Essential inputs:** Intended user and primary action, actual content, existing identity or references, required surfaces and states. Preserve an established brand unless change is requested. Distinctiveness must serve this brief; a color swap does not establish a different visual direction.

| Role | Five suggested criteria |
| --- | --- |
| Design | `direction`, `hierarchy`, `identity`, `interaction`, `coherence` |
| Content | `task_support`, `completeness`, `accuracy`, `information_order`, `consistency` |
| Language | `clarity`, `voice`, `specificity`, `action_labels`, `fidelity` |
| Visual QA | `layout`, `adaptation`, `accessibility`, `states`, `delivery_integrity` |

**Evidence:** Inspect the delivered narrow and wide views, critical states, and primary interaction. Review actual content and supplied facts. Include relevant keyboard, focus, contrast, and reduced-motion behavior; a screenshot cannot prove an interaction.

**Failure examples:** The page looks polished but the primary action fails. Two requested distinct concepts retain the same composition and content hierarchy with only different colors.

## 2. Code, backend, and automation

**Essential inputs:** Required behavior, existing interfaces and callers, inputs/outputs, runtime, relevant invariants and failure conditions. Read [engineering.md](engineering.md). Do not add an application framework or UI to make nonvisual work reviewable.

| Role | Five suggested criteria |
| --- | --- |
| Design | `boundaries`, `contracts`, `state_model`, `simplicity`, `operability` |
| Content | `behavior`, `data_integrity`, `failure_handling`, `security`, `compatibility` |
| Language | `naming`, `interface_terms`, `errors`, `documentation`, `fidelity` |
| Verification | `behavioral_checks`, `edge_cases`, `integration`, `side_effects`, `reproducibility` |

**Evidence:** Run focused checks of changed behavior, affected callers, relevant failures, and side effects. Use project build/type/lint checks when applicable. Language reviews observable names, interface meanings, errors, and useful documentation; it does not demand a humanized coding style or new comments on obvious code.

**Failure examples:** An endpoint returns success after silently discarding required input. Retrying a job duplicates a consequential side effect when the contract requires idempotency.

## 3. Research and decision support

**Essential inputs:** The question or decision, reader, relevant date/geography, available evidence, decision constraints, and acceptable uncertainty. Compare the options that matter to this decision, not a large generic catalog.

| Role | Five suggested criteria |
| --- | --- |
| Design | `question_framing`, `option_comparability`, `reasoning_structure`, `decision_usefulness`, `scope` |
| Content | `source_quality`, `claim_support`, `counterevidence`, `completeness`, `uncertainty` |
| Language | `clarity`, `terminology`, `calibration`, `attribution`, `fidelity` |
| Verification | `source_access`, `claim_mapping`, `consistency`, `freshness`, `delivery_integrity` |

**Evidence:** Read the sources that support consequential claims; record source dates and applicable context. Check calculations and units when present. Distinguish supplied facts, retrieved evidence, inference, and unresolved uncertainty. Search snippets and plausible citations do not establish support for an unseen source. Follow applicable source and browsing requirements.

**Failure examples:** A cited source discusses the topic but does not support the adjacent conclusion. A recommendation ignores a constraint that would eliminate the proposed option.

## 4. Data, calculations, and spreadsheets

**Essential inputs:** Data source and schema, metric definition, units, date/granularity, missing/duplicate-data policy, and required output. Ask about ambiguous definitions that change the answer; do not silently choose a favorable denominator.

| Role | Five suggested criteria |
| --- | --- |
| Design | `metric_definition`, `schema`, `transformation`, `analytical_fit`, `reproducibility` |
| Content | `source_integrity`, `logic`, `assumptions`, `units`, `conclusions` |
| Language | `definitions`, `labels`, `precision`, `uncertainty`, `fidelity` |
| Verification | `recomputation`, `edge_cases`, `reconciliation`, `traceability`, `export_integrity` |

**Evidence:** Trace representative inputs through formulas or code, recompute meaningful outputs, and reconcile totals where relevant. Exercise missing values, duplicates, boundary values, and unit/date conversions that affect the result. Inspect a chart or exported workbook when requested; appearance cannot establish numerical validity.

**Failure examples:** A correct-looking chart uses the wrong population denominator. Currency values or percentages are combined using incompatible units.

## 5. Communication and marketing

**Essential inputs:** Audience and recognizable problem, channel/format, intended reader action, offer or message, available proof, and author voice. The action may be to understand, decide, or act; do not add a sales pitch to an informational task. Resolve material ambiguity in one compact question or record a defensible assumption when authorized to use defaults.

| Role | Five suggested criteria |
| --- | --- |
| Design | `audience_fit`, `opening`, `hierarchy`, `pacing`, `channel_fit` |
| Content | `problem`, `benefit`, `evidence`, `primary_action`, `claim_integrity` |
| Language | `clarity`, `voice`, `specificity`, `rhythm`, `fidelity` |
| Verification | `format`, `links`, `asset_consistency`, `readability`, `delivery_integrity` |

**Evidence:** Identify the actual passage that establishes the reader's problem, the useful benefit, supported claims, and one primary next action. Check channel constraints, destination links, and facts shared with accompanying assets. Use a supplied voice sample when available. A claim about improved conversion, speed, reach, or popularity needs observed evidence; a review score is not that evidence.

**Writing direction:** Lead with information the intended reader values. Keep necessary qualifications next to the claims they qualify; put detailed execution rules in documentation or the delivery report when appropriate. Preserve personality and varied natural cadence without inventing experiences, emotions, testimonials, or a founder story. Do not enforce a formula of fragments, rhetorical contrasts, or identical punchy openings. Label illustrative footage and simulated results clearly.

**Failure examples:** A launch post accurately lists operating rules but never makes its intended reader's benefit clear. Copy presents an illustrative demo or an unmeasured speedup as an observed result.

## 6. Documents, presentations, and operational plans

**Essential inputs:** Reader/operator, decision or action, format, essential source material, and real constraints. For plans, resolve the dependencies, responsibilities, and timing that materially determine feasibility; do not invent commitments on someone else's behalf.

| Role | Five suggested criteria |
| --- | --- |
| Design | `sequence`, `navigation`, `density`, `representation`, `coherence` |
| Content | `completeness`, `actionability`, `dependencies`, `feasibility`, `factuality` |
| Language | `clarity`, `terminology`, `voice`, `precision`, `fidelity` |
| Verification | `cross_references`, `consistency`, `format_integrity`, `usability`, `output_integrity` |

**Evidence:** Check source fidelity, cross-references, tables, and the actual requested export. For procedures, walk through the important action using available evidence; do not claim a procedure was executed merely because it was described. Render documents/slides when layout matters. Plain text needs no invented browser test.

**Failure examples:** A plan lists activities but leaves a necessary dependency or responsibility unresolved. A PDF export clips the table needed to make the decision.

## 7. Video, audio, and explanatory media

**Essential inputs:** Audience, message, distribution format, duration when required, source assets, style/voice, and the distinction between actual behavior and illustration. Apply [craft.md](craft.md)'s media checks.

| Role | Five suggested criteria |
| --- | --- |
| Design | `direction`, `composition`, `pacing`, `sound_fit`, `coherence` |
| Content | `message`, `accuracy`, `sequence`, `proof_status`, `completeness` |
| Language | `clarity`, `voice`, `caption_fidelity`, `reading_time`, `claim_fidelity` |
| Visual QA | `playback`, `synchronization`, `legibility`, `accessibility`, `delivery_integrity` |

**Evidence:** Inspect actual delivered playback and relevant visual frames, measure the exported duration, verify captions and synchronization, and listen when musical fit or intelligibility matters. Technical levels and decoding do not establish musical suitability. Required listening that cannot be performed remains unverified. Replace criteria that genuinely do not apply, such as caption fidelity in a silent film without text, before building.

**Failure examples:** An illustrated sequence is described as a recording of a live run. A technically clean track is awarded a musical-fit pass without anyone capable of hearing it reviewing the delivered audio.

## Hybrid tasks and final review

Keep one controller, four critics, and one shared evidence map. Freeze one set of five criteria per role that covers the combined outcome; add per-artifact obligations rather than multiplying roles or silently expanding the scoring scale. Each critic covers its applicable criteria across the declared deliverables. Track individual artifact obligations explicitly and retain all material findings; do not average away a missing deliverable or a serious defect. A final PASS requires the configured scores and acceptance evidence for the complete agreed scope. Check shared names, quantities, dates, links, and claims against the actual delivered revisions.
