# Setup wizard and defaults

Start this simple wizard when the skill is invoked. Prefill the user's supplied answers and current project context. Use the host's native question interface when it supports the needed answers; otherwise ask the same questions as one numbered chat message. Keep free-text answers possible. Do not create a separate UI or ask for already supplied information.

Show only unresolved fields. A bare invocation needs an objective before building; never invent one. If a goal is supplied and the user chooses defaults, the wizard is complete. In a noninteractive run, use the supplied goal and defaults; if an essential goal or input is absent, report the missing input as BLOCKED rather than guessing. Once answered, summarize the brief and start work without an extra approval step.

## Compact wizard

> **1. Goal and context:** What should we create or improve, for whom, and what should it accomplish? Share the project or materials.
>
> **2. Style and quality:** Defaults are AAA craft, natural English, and at least 9/10 from each critic. Any preferred style, reference, or different score target?
>
> **3. Optional limits and caveats:** I will keep improving until all four critics pass. For a shorter run, choose 1, 2, or another number of rounds, or add a time/cost limit. What must I preserve, include, or avoid?

Users may answer in one sentence. Where the native interface supports run-mode choices, offer **Until pass (default)** first, then **1 round** and **2 rounds**, while accepting a custom count. An omitted budget keeps until-pass mode; do not infer two rounds from a desire for speed. Ask about format, devices, English variant, or essential constraints only when context is insufficient. Keep questions and outputs in English.

## Capture in the brief

| Field | Default or decision |
| --- | --- |
| Outcome | A concrete user action or useful deliverable; do not invent the business objective. |
| Audience and context | Infer from supplied materials; ask when competing interpretations change the result. |
| Scope | Explicit pages, flows, or sections and what completion means; preserve existing features. |
| Design | AAA craft; distinctive composition; cinematic treatment where suitable; restrained frequent interactions. |
| References | One useful comparison if available; never claim to have inspected an inaccessible reference. |
| Voice and locale | Write in English; match the intended audience and any supplied English voice sample. Use the requested English variant when specified. |
| Existing assets | Prefer authorized brand materials and real product content. Clearly identify examples and synthetic data. |
| Threshold | Each critic at least 9/10 by default; accept an explicit target from 0 to 10. No average or silent lowering. |
| Rounds | Until pass, `max_rounds: null`; a positive integer only when the user opts in. One round = one assessed candidate. |
| Time and cost | Apply explicit limits to all phases. Check whether a hard cost cap can actually be enforced before spending; unavailable metering does not authorize an estimated substitute. |
| Caveats | Must keep, must do, must avoid, exclusions, confidentiality, source/licensing constraints, deadlines. |
| Surfaces | User's target devices; for web UI default narrow and wide screens plus critical states. |
| Accessibility | Relevant keyboard, focus, readable contrast, reduced motion, and clear errors; use actual applicable standards when claimed. |
| Delivery | Existing project or requested file/site format; publishing only within the user's authorization. |

Offer **1 round** for a fast assessed version and **2 rounds** for one evaluated repair opportunity. Keep the configured threshold unchanged. Smaller scope needs the user's agreement; a short budget alone never authorizes dropping requirements. Do not promise completion within a number of minutes before knowing the work.

Make a short acceptance brief naming the goal, direction, target score, run mode, limits, and caveats. Put machine fields in the contract example and narrative conditions in additional keys. Record assumptions separately from user-supplied facts. Then execute build–review–repair autonomously, without asking whether to run the next round. A changed objective, critical flow, threshold, or scope revises the contract; ordinary repairs do not reopen the wizard.
