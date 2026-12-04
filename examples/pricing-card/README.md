# Pricing card: one bounded round

This synthetic writing task uses **Gridnote, a fictional product**. The agent received the [source facts](source.md) and produced the [pricing card](pricing-card.md) with Gauntlet Loop 1.1.0.

## Request

```text
Use $gauntlet-loop to write a concise Markdown pricing card from source.md.
Audience: independent designers.
Goal: understand the offer and start the 7-day trial.
Include a title, short description, price, confirmed features, and action label.
Use warm, clear English, at most 100 words, and preserve the exact facts.
Budget: one round and at most 5 minutes for the entire run.
Use defaults and ask only for genuinely missing essentials.
```

## Observed result

The run delivered 40 words in **one evaluated round, 107.77 seconds**. The deterministic record verifier returned PASS with exit code 0. [Result data](result.json) records the scores and file fingerprints.

| Review role | Score |
| --- | ---: |
| Design | 9.5/10 |
| Content | 10/10 |
| Language | 9.5/10 |
| Visual QA | 10/10 |

All worker slots were occupied, so this run used the disclosed **four separate passes by one agent** fallback. These are not independent-agent scores. The separate [skill-package review](../../docs/validation.md) did use four independent critic contexts.

The two half-point deductions concern the same optional refinement: the invitation “Give your next idea a place to start” is broadly reusable. With the required quality bar met and no serious findings, the agent delivered the evaluated text unchanged.

The checks covered the word limit, required fields, exact $19 monthly price, seven-day trial, confirmed functions, desktop web platform, and byte-identical delivery. Agent-Reach, Hairline, and Anatomy were skipped because this small text task did not need them. No external research or illustration was added.

## Reproduce and interpret

Use a supported agent with the installed skill, give it `source.md`, and submit the request above. Record the host/model, available tools, selected budget, actual review method, and outcome. The original run used the ChatGPT agent host; the precise runtime model revision was not recorded. Outputs and scores can vary.

This example checks a small writing task. It does not test a working application, a trial signup, browser rendering, conversion performance, or cross-model reliability. Cost and token telemetry were unavailable. The elapsed time is an observation from this run, not a speed comparison.
