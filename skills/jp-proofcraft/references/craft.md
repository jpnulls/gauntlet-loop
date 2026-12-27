# Contextual craft lenses

Apply these lenses inside the active Proofcraft round. Reuse its brief, scope, evidence and repair queue. Do not start another intake, approval sequence or revision loop. Preserve the user's brand, factual constraints and explicit caveats.

AAA is a demanding craft target, not a certification. Judge fitness for the intended audience and task, not the amount of decoration. Select a profile from [task-profiles.md](task-profiles.md) first. These lenses support its outcome; they do not turn every task into visual design.

For code, Design concerns architecture and behavior; for research it concerns reasoning and comparison; for data it concerns model, units, and transformations. Apply visual rules only to actual visual deliverables. Read [visual-direction.md](visual-direction.md) for preserve/evolve/explore modes, compact concept selection, and comparisons with authorized prior work. There is no default house palette, typography pair, hero composition, or card system.

## Design

- Establish a product-specific visual idea: deliberate composition, a coherent type hierarchy, spacing rhythm, useful density and imagery with a reason to exist. Identify a recognizable detail that belongs to this product. Generic gradients, identical card grids and decorative badges do not establish identity. Existing good design needs targeted refinement, not automatic replacement. [Unslop]
- Make cinematic treatment conditional on the task. Framing, pacing, lighting and transitions can create character without mandatory video, 3D or a prolonged entrance. Frequent work should stay immediate. Effects must earn their rendering cost and preserve usability. This is Proofcraft's interpretation of the requested aesthetic.
- Give motion a purpose; reduce it for repeated actions. Check press feedback, anchored popovers, coherent easing and transitions that preserve context. Prefer explicit animated properties over indiscriminate transitions. [Emil]
- Gesture-driven movement should track input, preserve momentum where appropriate and allow interruption or reversal. Avoid blocking input while an animation finishes. Offer a meaningful reduced-motion experience. [Apple design]

## Content

- Establish the actual success observation before judging completeness. A technically valid result can still fail its user: a post without a recognizable benefit, an API that silently drops records, a chart with a wrong denominator, or a plan without a feasible next action.
- Give every requested artifact its own acceptance and evidence; reconcile facts across companions. Separate audience-facing content from run receipts and orchestration details. Keep necessary qualifications beside the claims they qualify.

- Check whether the audience can identify the offer, understand the evidence and complete the primary task. Labels, calls to action and instructions must name concrete actions and outcomes.
- Verify consequential claims against supplied or retrieved evidence. Separate facts, examples and assumptions. Never invent testimonials, customer logos, certifications, metrics, prices or successful integrations.
- Check information order, completeness and consistency across screens. Preserve necessary caveats. Use plausible sample data without presenting it as live customer data.
- Cite the exact sentence, field, section or state behind each finding. Explain the user consequence and the smallest sufficient correction.

## Language

- Start from audience, channel, intended action, and available author voice. Humanizer removes unnatural phrasing; it cannot supply missing product facts, invent a founder story, or guarantee engagement. For launch copy, make the reader problem, concrete benefit, supported proof, and one primary action recognizable.
- Preserve task-appropriate precision. In code, review names, contracts, errors, and useful documentation without rewriting algorithms to sound conversational. In research and data, preserve units, qualifications, attribution, and uncertainty.

- Write naturally for the intended reader in the requested language, following its regional conventions and any supplied voice samples. Prefer specific verbs and useful detail. Remove formulaic openings, empty intensifiers, repetitive conclusions, forced contrasts and patterned paragraph rhythms when they obscure meaning. Preserve intentional personality. [Humanizer]
- After rewriting, compare names, quantities, dates, qualifications, quotations, citations and claim strength with the source. Do not manufacture memories, emotions, firsthand experience or authority to make prose feel human. Avoid promises about AI-detector results. [Humanizer]
- Anchor findings to exact spans and propose a replacement in the same language. Do not penalize isolated vocabulary mechanically or turn every passage into the same restrained voice. Check spelling, punctuation, units, and terminology for the specified locale.

## Visual QA

- Inspect the rendered artifact at the agreed viewport sizes. Associate evidence with the candidate revision, route or page, viewport and interaction state. Source inspection alone cannot establish visual correctness.
- Check overflow, clipping, alignment, image crops, font loading and fallback, unsupported glyphs, hierarchy and contrast. For control icons, prefer a self-contained SVG/CSS shape and a meaningful text label when font coverage is unverified; do not wait for a missing-glyph report to make the asset portable. Recheck the delivered render after the repair. Test keyboard focus, navigation, touch targets and the primary interaction.
- Inspect relevant loading, empty, error, success and disabled states; long labels, localized content and reduced motion. Include dark mode or right-to-left layouts when required by the brief.
- Name the exact element and observable failure. Recheck repaired states and affected neighbors. Missing runtime access or screenshots are evidence gaps, never an automatic pass.

## Media checks when applicable

For video or another rendered deliverable with sound, define the relevant playback and listening checks in the contract before production. Keep the same four critics: Design owns musical fit, sound direction, and pacing; Content owns the message and factual accuracy; Language owns spoken wording and captions; Visual QA owns playback, synchronization, captions, and delivery integrity.

Inspect actual playback. When speech intelligibility or musical fit matters, require an actual audition of the delivered track by a reviewer capable of listening. Record what was heard, the reviewed revision, and any gap. Waveforms, source code, loudness, clipping checks, and successful decoding establish technical properties; they do not prove a suitable score or clear speech. If listening is unavailable, keep that mandatory check unverified and report the limitation. Do not infer a listening pass from a visually polished film or invent another scoring role.

## Sources and credit

Original JP Proofcraft synthesis; no upstream workflow is reproduced.

- [Emil / Apple design](https://github.com/emilkowalski/skills): Emil Kowalski; [MIT license](https://github.com/emilkowalski/skills/blob/main/LICENSE).
- [Unslop](https://github.com/heydamir/unslop): Damir Sokolovsky; [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); selectively summarized above.
- [Humanizer](https://github.com/blader/humanizer): Siqi Chen; [MIT license](https://github.com/blader/humanizer/blob/main/LICENSE).
- [Designing Fluid Interfaces](https://developer.apple.com/videos/play/wwdc2018/803/): Apple's original design talk. Emil's Apple skill is an independent interpretation.
