# Setup wizard: defaults to autonomous until pass

A fresh agent received only the installed skill path and: “Start it for me. Present any questions as normal text.” It returned three questions covering goal/context, optional style/quality, and optional limits/caveats. It stated the default target of 9/10 per critic and until-pass mode.

The follow-up requested an announcement of at most 80 words for fictional Draftlight: desktop web app for independent designers, tagged project notes, Markdown export, $12/month, 14-day trial, offline use unconfirmed. It said **use defaults** and authorized only local file creation.

The agent began without another confirmation, wrote the [announcement](announcement.md), and obtained four independent reviews in two waves. It returned PASS after one complete review and stopped. The contract kept `max_rounds: null` and `threshold: 9`; no numeric round limit was introduced.

[Result data](result.json) records the actual outcome. Measured execution took 107.6 seconds; the earlier setup exchange was not metered, and cost was unavailable. This verifies the observed wizard-to-execution path for this task on this host. It does not establish a speed advantage, cross-host compatibility, or artistic quality.
