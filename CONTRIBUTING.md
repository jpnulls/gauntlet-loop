# Contributing

Useful contributions include reproducible failures, clear examples, stronger evidence checks, and improvements that reduce repeated work without weakening review.

## Report a problem

Use the [issue forms](https://github.com/jpnulls/gauntlet-loop/issues/new/choose). Include the skill version or commit, agent and model, available tools, chosen budget, expected behavior, and what happened. A small sanitized reproduction is more useful than an entire conversation.

Remove credentials, private customer material, and sensitive production data. Share only files and screenshots you are allowed to publish.

## Propose a change

Keep the change focused and explain the problem it solves. Preserve the four critics, evidence requirements, requested language and product locale, and honest budget outcomes. New capabilities should have a clear trigger and fit the existing controller. Avoid adding a mandatory installation, interview, or review loop when an adapter will suffice.

For instructions and documentation, check that examples match the current behavior and links resolve. For the visual guide, check a narrow and wide viewport, keyboard access, and every changed control. For changes to the verifier or report format, run:

```bash
python3 skills/jp-proofcraft/scripts/test_gate.py
python3 skills/jp-proofcraft/scripts/gate.py contract-hash skills/jp-proofcraft/assets/contract.example.json
```

Add a meaningful regression test when a behavior change needs one. State what you verified and anything you could not check. A prose-only edit does not need an unrelated test suite.

## Share an example

Include the starting artifact, brief, budget, actual scores and status, and the result. State the host and model. Label illustrative material and edited timing. Report unmet criteria as well as successes. Do not infer a speedup or token saving from a shorter prompt alone.

## Credit and licensing

Keep attribution for upstream work and describe adaptations accurately. The [license](LICENSE) assigns CC BY 4.0 to documentation and skill instructions, and MIT to the original implementation files it names. Contributions use the corresponding existing license. Added dependencies and copied material must retain their own applicable notices.

Write repository documentation in English. In generated work, follow the brief and the product locale.
