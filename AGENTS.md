# Instructions for the agent developing the harness

Read README.md, NEXT-TASK.md and BUILD-PLAN.md. Work one milestone at a time.
Run python3 -m unittest discover -s tests -v before and after. Preserve the spring_migration CLI and harness inspect JSON contract.
Keep development separate from operating the migration worker. The worker guidance lives under .github/skills. Use synthetic data in tests.
Do not run arbitrary application build scripts in the developer environment. Use only the synthetic fixture for the first integration test. Keep reports, credentials, private source and execution logs out of Git.
Do not edit application checkouts in place. Never disable tests to obtain a pass. Record missing prerequisites as blocked. Report changed files, commands, evidence and gaps. Stop before pushing, merging or deploying unless the operator explicitly requests that action.
