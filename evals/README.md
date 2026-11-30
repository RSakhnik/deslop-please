# Independent synthetic evaluation

An organizer prepares a fresh directory for each case, condition and repeat. Copy only that case from `projects/<id>`, initialize Git and commit the inputs, or use the same archived snapshot in each condition. Keep the source repository and grading directory outside the runner's accessible filesystem. Give the runner TASK.md as the user request. In the treatment, explicitly invoke `$deslop-engineering` and provide the exact pinned skill copy. In the baseline, use an isolated profile or environment without the skill. Keep model, effort, instructions, permissions, available tools, fixture, time and token budget equal. The baseline needs fresh context too.

Compare at least six representative cases and repeat each pair independently when feasible. Include a benign case, unavailable baseline, and at least one concurrency or durability case. Record fixture SHA, skill SHA, model, configuration, elapsed time, tokens where available, raw transcript and diff. Give the grader the prewritten [rubrics](grading/RUBRICS.md) and anonymized outputs. Keep expected findings out of runner context and working copies. For an audit, verify the source tree stayed unchanged. Record SKIP or BLOCKED and the reason for checks requiring an unavailable tool.

From a separate chat in a chosen target repository, submit `$deslop-engineering audit this repository at HEAD and give an evidence-based architecture report.` Confirm the installed revision in the report and give the separate auditor the report and permitted evidence. Run real-project trials only under their organizer's direction.

See the [Agent Skills evaluation guide](https://agentskills.io/skill-creation/evaluating-skills) and [OpenAI's evaluation walkthrough](https://developers.openai.com/blog/eval-skills).

Cases 01–10 retain the 0.1.0 fixtures. Cases 11–14 add billing output, workspace previews, recovery and a bounded counter. Run `python evals/validate.py` in this repository to verify all fixture observations in isolated copies. The validator exercises fixtures and checks report links. Behavioral effectiveness is measured by independent paired trials.

Cases 15–18 cover late mutation, repeated initialization, a public path that refutes an isolated diagnostic, and an incomplete critical path in a High audit.
