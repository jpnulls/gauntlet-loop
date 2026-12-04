# Engineering gate

Read when implementing or changing code. The builder applies this gate before criticism; it is not a fifth critic and does not start another loop.

## Ponytail adapter

Use the smallest **complete** implementation of the agreed brief. Inspect affected callers and project conventions first. Reuse existing components and dependencies; prefer platform facilities when compatible with the project. Add abstractions only when the current task needs them. Repair the root cause and all affected integration points. Favor readable code over clever compression. Preserve required behavior, validation, error handling, security, and accessibility. Give meaningful new logic a focused behavioral test; cosmetic changes need no artificial test suite.

These principles are an original summary informed by [DietrichGebert/Ponytail](https://github.com/DietrichGebert/ponytail), available under [MIT](https://github.com/DietrichGebert/ponytail/blob/main/LICENSE). Load an existing trusted Ponytail skill if available; this adapter works without it. Do not install its full plugin, lifecycle hooks, or persistent global rules merely to execute this workflow.

## Evidence required when relevant

- Run the project's applicable build, typecheck, and lint checks. Record commands and results; distinguish new failures from existing ones.
- Exercise the changed user-critical workflow and integration boundaries, including important failure states. Tests must detect a plausible regression.
- Inspect changed trust boundaries, authorization, input handling, and sensitive output. Scan the proposed diff for secrets with available project tooling; never print secret values. Record unavailable checks.
- Check changed loading, rendering, and interaction behavior against the brief's performance budget. Label controlled measurements as lab evidence. Field claims require actual field data; never invent scores, benchmark statistics, or speedups.

Associate evidence with the candidate version. Re-run checks whose inputs changed. A mandatory failed or unavailable check prevents PASS even when all four critics score nine or higher.
