# What changed between 2.1.0 and 2.2.0?

Suppose a team revises a brief without changing the files. The earlier report format could still accept a review written for the previous brief. Version 2.2.0 lets the controller bind each response to the contract, round, candidate and evidence map.

## Reproduce the comparison

Use Python 3.10+ in a full Git clone with both commits available. From the repository root, run the following command.

```bash
python3 examples/review-integrity-2.2/compare.py
```

The [script](compare.py) reads the two pinned versions of `gate.py` and `checks.py` from local Git history and runs them in separate temporary directories. It uses synthetic records. It makes no network requests or model calls. Inspect the source before running it. A source ZIP alone does not include the Git objects.

| One change to a complete record | [2.1.0](https://github.com/jpnulls/gauntlet-loop/tree/197a88731321dcc570332d0b75937ba5a85f4226) | [2.2.0 with bound reviews](https://github.com/jpnulls/gauntlet-loop/tree/39e1f5b920ad59114d1a8a0a4f4e176beb925c6e) |
| --- | --- | --- |
| None | PASS | PASS |
| The brief changes locale. The controller updates its report but keeps the earlier critic responses. | PASS | INVALID |
| Earlier reviews are reused in a later round. | PASS | INVALID |
| Two source IDs swap their target files. | PASS | INVALID |
| A scored criterion still says “Not reviewed yet.” | PASS | INVALID |
| A critic cites another candidate. | INVALID | INVALID |
| A criterion uses a score outside the allowed scale. | INVALID | INVALID |
| A required judgment is missing. | BLOCKED | BLOCKED |

The test uses the same files, submitted judgments and obligations for both versions. The 2.2.0 run enables `bind_reviews` and uses the new response format. Old contracts retain their original behavior. Each row starts from the complete control. A failure to reproduce any of the stated decisions exits with an error.

These cases were chosen to exercise the release changes. The result measures whether the verifier detects those mistakes. It does not measure their prevalence, assess the truth of a review or predict how often an app ships successfully.

## How much context goes to reviewers?

The script also serializes four assignments from the same 2.2.0 fixture twice. In one layout each critic receives all four sets of criterion descriptions. In the other, each receives only the descriptions for the assigned role. The rest of each packet stays the same.

| Four assignments combined | Compact JSON, UTF-8 |
| --- | ---: |
| All descriptions repeated for each critic | 12,465 bytes |
| Role-specific descriptions | 7,486 bytes |

That removes 4,979 bytes (39.9%) from these four messages. The shared files and evidence map are excluded from both sizes. This is a comparison of two dispatch layouts using the example rubric. It measures message size only. Model tokens, latency and cost depend on the host and workload.

## What the critics caught in the release itself

During the first review, a critic reproduced a passing record with the default “Not reviewed yet.” message and another with reassigned citations. The release added [regression tests](../../skills/jp-proofcraft/scripts/test_packets.py) for both. The [full suite](https://github.com/jpnulls/gauntlet-loop/actions/runs/52174980264) passed 113 tests on the released commit. The independent review produced the findings. The deterministic tests make them repeatable.
