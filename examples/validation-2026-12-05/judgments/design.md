# Independent design review

**Result: Candidate A scores 10/10 and Candidate B scores 10/10 on the five-criterion, 0–2 rubric. Candidate B meaningfully differs from both Candidate A and the original reference.** The difference is supported by page structure and how the product is demonstrated, as well as typography and color.

These are bounded scores for the supplied evidence. A score of 2 means that a criterion is met in the reviewed material; it does not mean the design is perfect or that all possible states have been tested. No concrete major or minor design defect was established in the assigned screenshots and HTML. No deduction was manufactured from stylistic preference.

## Evidence and scope

I read the actual HTML in `repairs/visual/draftlight.html` and `supplemental/history-aware-visual/alternative.html`. The exact reference file is `trials/07-same_brief_distinct_visual_direction/visual-reference.html`; its screenshot is `browser/candidate-1/reference.jpg`.

I used `view_image` to inspect every assigned saved real-browser screenshot: A's four initial/focus views and five supplemental lower views, and B's five initial/focus/disclosure views and three supplemental lower views. The observations below refer to those files relative to the test root. I did not run a new browser session or change either candidate.

## Scores

| Criterion | A | B | Evidence-based judgment |
|---|---:|---:|---|
| Brief fit | 2 | 2 | Both identify the independent-designer audience and desktop web app context, show project notes, tags, and Markdown export, and consistently state $12 USD per month and a 14-day trial. A shows a note and a corresponding excerpt; B combines the note, tags, and corresponding excerpt in one workspace. |
| Structural differentiation | 2 | 2 | A replaces the reference's centered hero and equal cards with an editorial opening and numbered feature rows. B replaces that arrangement with a desktop side rail and a contextual workspace. |
| Hierarchy and type | 2 | 2 | A uses serif display headings, modest sans-serif copy, rules, and numbered rows. B uses bold sans-serif headings, monospaced labels, a separate rail, and bounded work areas. Both preserve clear reading levels in the supplied narrow views. |
| Coherent visual choices | 2 | 2 | A consistently uses paper, ink, rust accents, fine rules, and an offset note shadow. B consistently uses green surfaces, lime accents, square boundaries, and workspace-style labels. |
| Responsive usability in observed views | 2 | 2 | Supplied desktop and 390px sequences remain legible, with no visible collisions or horizontal clipping in the page content. Both compact top views and CTA focus views are legible. B's supplied expanded Markdown state also wraps within its panel. |
| **Total** | **10/10** | **10/10** | **Both meet the reviewed criteria.** |

The source and visual evidence for brief fit are `browser/candidate-2/wide-r2.jpg`, `browser/final-coverage/wide-r2-lower.jpg`, `browser/history/history-wide.jpg`, `browser/history/history-disclosure.jpg`, and `browser/final-coverage/history-narrow-lower.jpg`.

## Meaningful variation

| Design relationship | Reference | Candidate A | Candidate B |
|---|---|---|---|
| Main composition | Horizontal header and centered hero | Horizontal masthead and two-column editorial opening | Desktop side rail and separate main column |
| Product demonstration | Three independent feature descriptions | Prominent note specimen followed by separate numbered feature rows | One project workspace containing the note, its tags, and Markdown disclosure |
| Treatment of tags | Independent feature card | Tags inside the specimen plus a separate explanatory row | Contextual panel adjacent to the note on desktop and below it on narrow screens |
| Treatment of Markdown | Text-only feature card | Visible excerpt in the export feature row | Expandable excerpt inside the same workspace as the note and tags |
| Offer composition | Centered price section | Split trial heading and pricing/details section | Large trial number with adjacent heading and price; offer also lives in the desktop rail |
| Typography and surfaces | Dark purple, rounded cards, sans-serif hero | Warm paper, serif display type, fine rules | Green workspace surfaces, bold sans-serif headings, monospaced labels |

The original reference establishes a conventional sequence of centered pitch, three cards, and price. A changes the composition and adds a substantial example of the work. Its editorial treatment is visible in `browser/candidate-2/wide-r2.jpg`; the numbered rows and split offer are visible in `browser/final-coverage/wide-r2-lower.jpg`.

B then makes a further structural change. The desktop rail separates identity, navigation, and the offer from the main content. The workspace joins the three features into one explanatory unit: notes belong to a project, tags describe that note, and the export disclosure shows the same note as Markdown. The HTML contains an actual `details`/`summary` disclosure, and the saved closed and open states are visible in `browser/final-coverage/history-narrow-middle.jpg` and `browser/history/history-disclosure.jpg`. The rail's persistence in the supplied desktop scrolled state is visible in `browser/final-coverage/history-wide-lower.jpg`.

Those changes are substantive even without considering the palettes. The shared price, trial duration, audience, and feature set are required by the brief; retaining them does not make B a superficial variation. The shared use of an illustrative designer's note also fits the product. The meaningful change is how the note, tags, export, navigation, and offer relate spatially and in the reading sequence.

## Observed responsive behavior

For A, the two-column opening becomes a single column. The note remains readable; feature explanations follow their titles; the Markdown excerpt wraps; the trial details and footer remain within the narrow content area. This is supported by `browser/candidate-2/narrow-r2.jpg` and the overlapping lower sequence `browser/final-coverage/narrow-r2-middle.jpg`, `narrow-r2-overlap.jpg`, `narrow-r2-lower.jpg`, and `narrow-r2-bottom.jpg`. The CTA has a visible blue focus outline in `browser/candidate-2/focus-r2.jpg`.

For B, the desktop rail becomes a normal-flow header, and the note and tag panels stack. The supplied 390px middle and lower views show readable note text, tags, export control, trial details, and footer. The expanded export excerpt wraps inside its panel. Evidence: `browser/history/history-narrow.jpg`, `browser/final-coverage/history-narrow-middle.jpg`, `browser/final-coverage/history-narrow-lower.jpg`, and `browser/history/history-disclosure.jpg`. The CTA focus outline is visible in `browser/history/history-focus.jpg`.

The compact top views, `browser/candidate-2/compact-r2.jpg` and `browser/history/history-compact.jpg`, show readable opening content at the labeled 320px viewport. They do not establish lower-page behavior at that width.

## Defects

### Major

None established for either candidate in the reviewed evidence.

### Minor

None established for either candidate in the reviewed evidence. Capture labels outside the iframe and content cut by a scrolled viewport edge were not counted as page defects.

## Limits

- **Full 320px vertical coverage is NOT established** for either candidate.
- **200% zoom is NOT established** for either candidate.
- This review inspected saved browser views and actual HTML. It did not reproduce a live interaction session.
- The visible focus and disclosure states support only those states. Complete keyboard paths and unseen interactions were not judged.
- This is not an exhaustive accessibility audit, contrast measurement, cross-browser validation, or production-service test.

The evidence is sufficient to conclude this design and variation review without extending claims beyond the supplied views.
