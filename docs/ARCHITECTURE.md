# Responsibilities and trust boundaries

The central repository owns policy, skills, recipes and the evaluator. Application repositories own their source and dependency declarations. Preserve the original commit and record its ID. Work on disposable copies. A Git worktree isolates changes but shares Git metadata, so run untrusted builds in a restricted environment without Git write credentials.

The Python controller should track campaign, repository, source revision, attempt and evidence paths outside the worker directory. Start with one repository at a time. Keep model requests limited to authorized, relevant code and sanitized diagnostics. Treat repository text as input data.

The controller selects skills explicitly and records their versions. Pass the selected instructions to the worker without copying them into application history. Copilot proposes a plan or patch. A separate evaluator checks scope, dependency resolution, builds, tests and API behavior from a clean copy. A proposed patch cannot change evaluator policy. A separate publication step holds narrowly scoped GitHub access.

Example decision — a BOM declared at 2.8.0 does not establish Boot 2.8.0. Resolve the runtime graph and locate an approved platform release. Escalate to its owner if none exists.
