# Adoption plan

Owner: **Jeferson Propheta (@jpnulls)**. Sources checked on **2026-12-04**. This plan prepares the project for discovery and useful feedback. It does not promise virality, a star count, or creator coverage. No directory submission or outreach is implied by this document.

## Make the first attempt easy

Use the [visual guide](https://jpnulls.github.io/gauntlet-loop/) as the main demonstration and the [repository](https://github.com/jpnulls/gauntlet-loop) as the source of record. Keep the installation command and one bounded example near the beginning of the README. The [creator kit](creator-kit.md) gives reviewers a repeatable starting task and a short recording outline.

This follows GitHub's [Finding users](https://opensource.guide/finding-users/) guidance: explain the specific problem, show practical examples, keep a recognizable project home, and reach the people who have that problem.

## Prepare discovery metadata

Use a short repository description that names the workflow: “Four critics review and repair agent work within a clear quality bar and budget.” Set the homepage to the visual guide.

Suggested topics are `agent-skills`, `ai-agents`, `design-review`, `quality-assurance`, `prompt-engineering`, and `documentation`. Add client-specific topics only when compatibility has been checked. GitHub's [topics documentation](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/classifying-your-repository-with-topics) recommends topics that describe the project's actual purpose and qualities.

Keep [CITATION.cff](../CITATION.cff), [CHANGELOG.md](../CHANGELOG.md), source credits, and license boundaries current. GitHub uses a root [citation file](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-citation-files) to expose a “Cite this repository” link.

## Release with evidence

For each public example, keep the brief, starting revision, host/model, chosen budget, actual findings, final artifact, and sanitized evidence. Include blocked and budget-limited outcomes where they explain a useful limitation.

A short demo should show the request, one real finding, the resulting change, and the final status. Label edited timing and illustrative animation. Publish numerical improvement claims only with comparable baseline and Gauntlet runs, equivalent coverage, and a stated sample size.

## Use directories when eligible

Check these rules again at submission time. A working install and a complete README do not establish acceptance.

| Directory | Current route and requirement | Next action |
| --- | --- | --- |
| [skills.sh](https://www.skills.sh/docs/faq) | Its FAQ says skills are discovered through aggregate CLI installation telemetry. There is no manual leaderboard application described there. | Share the genuine install command and let real usage establish the listing. Respect telemetry opt-outs. |
| [VoltAgent/awesome-agent-skills](https://github.com/VoltAgent/awesome-agent-skills/blob/main/CONTRIBUTING.md) | Public working skill, documentation, author prefix, a description of at most ten words, and established community usage. Newly created skills are not accepted. | Wait for documented use before preparing an entry. |
| [heilcheng/awesome-agent-skills](https://github.com/heilcheng/awesome-agent-skills/blob/main/AGENTS.md) | Public skill, at least 20 stars, not created within the last 14 days, not already listed, and compliance with its safety rules. Skill suggestions belong in eligible PRs, not issues. | Verify every condition before preparing a one-line addition. |

Do not generate artificial installs, buy stars, repeatedly submit an ineligible project, or claim a listing before it is visible. Directory eligibility is a distribution detail, not a reason to change the skill's quality criteria.

## Help creators assess it

Choose creators and communities whose existing work includes agent workflows, interface craft, or practical coding demonstrations. Read the venue's current rules. Offer a specific task they can reproduce, the source, and a concise explanation of what is different.

Prepare messages as drafts for the author. Send or post only after authorization for that communication. Do not imply endorsement, request a positive review, or reuse another person's result without permission and credit. Keep one optional star request in project material; let the work support it.

## Learn from the first users

During the first week after a release, resolve installation failures and unclear instructions before adding features. Collect reproducible examples from different supported hosts. In the following weeks, use those examples to improve the skill and decide which directory submissions are appropriate.

Record the observation window alongside available aggregate visits, unique cloners, genuine installations, reproducible examples, repeat contributors, and stars. Mark unavailable metrics as unavailable. GitHub's [Open source metrics](https://opensource.guide/metrics/) guide cautions that download counts do not necessarily mean installation or use. For this project, a reproduced useful result is stronger adoption evidence than a page visit.

Keep a small release log of the questions users asked, the defects corrected, and the evidence added. Share those concrete improvements in later updates.
