# Visual guide: a real review and repair

This case records the prepublication review of the Gauntlet Loop usage guide on December 4, 2026. It is a development example, not a timed benchmark or a claim that the guide received four numerical scores.

## Brief

Create a simple, elegant English guide that helps a first-time user install the skill, understand rounds, and copy a useful prompt. Apply Emil's Apple design principles and Humanizer editorial guidance. Keep the page responsive and the controls accessible.

## What the review found

| Observation in the original source | Change | Verification |
| --- | --- | --- |
| Mobile CSS hid heading line breaks that were the only separator between words. | Added a literal space after the breaks. | At 390 px, headings read normally and the document width is 390 px. |
| Every character typed into the brief replaced the live mode description. | Update the live description only when its text changes. | Source inspection confirms unrelated typing no longer rewrites that announcement. |
| The selected segment and input boundaries were too faint. | Added a dark green selected-state indicator and a darker input border. | Inspected the rendered desktop and mobile controls. |

The [original HTML](before.html) is preserved. The reviewed result was published in [commit 34bfcae](https://github.com/jpnulls/gauntlet-loop/commit/34bfcaece8635c76bcfeb30ec055244bd76876d3). The [live guide](https://jpnulls.github.io/gauntlet-loop/) may receive later additions.

## Checks actually completed

- Read-only independent source review of wording, instruction consistency, HTML, JavaScript, and accessibility.
- Actual desktop and 390 px browser render inspection.
- The two-round selector updates the generated budget.
- Adding 15 minutes preserves both the round and whole-run time limits.
- The Copy prompt action writes that exact prompt to the clipboard; Copy install command also succeeds.
- A zero-minute value produces an inline error and prevents successful copying.
- Local heading/link targets and form labels resolve; JavaScript syntax check passes.
- No browser console errors were observed during these checks.

No measured speedup, token saving, or cross-browser certification is implied. Screen-reader announcement behavior was checked in the source, not with a screen reader.

## Reproduce

Open the original HTML in a browser at a narrow viewport, compare the heading text, and inspect the mode update function. Use the [creator kit](../../docs/creator-kit.md) to run a fresh two-round evaluation with your own agent. Record your actual findings and scores; they may differ.
