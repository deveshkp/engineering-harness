# Delivery sequence

Open a separate reviewable change for each milestone. Each stage consumes the prior stage's evidence.

| Stage | Work | Exit evidence |
|---|---|---|
| M1 · complete | Inspect Gradle declarations offline | Direct and shared snippets route differently. Mixed ownership triggers review. |
| M2 · next | Follow NEXT-TASK.md | Two clean sample builds with matching test identities and verified version |
| M3 | Add a planning-only Copilot CLI adapter with a fake runner first. Build context from the profile, baseline, campaign and selected skill text. Validate structured output against an allowlist. | Invalid actions, unavailable CLI and timeout fail closed. Show a sanitized live plan separately if authorized. |
| M4 | Verify approved versions, Gradle compatibility and pinned OpenRewrite recipes. Preview using a central init script in a disposable environment. Stage latest approved 3.5.x, then 4.0 and approved 4.1.x with separate checks. | Inspectable patch, unchanged source checkout and evidence for each pin. Stop on shared ownership. |
| M5 | Apply the approved diff in isolation. Independently rebuild, compare tests and run startup and API checks. | Re-run the recipe with no additional diff. Reject unauthorized edits and unresolved versions. |
| M6 | Send sanitized failure evidence to Copilot for a targeted repair. Cap at three repairs, stop on repeated failures, revert failed patches. | Demonstrate recovery and escalation. Record attempts, elapsed time and skill revisions. |
| M7 | Pilot one authorized GitHub Enterprise service. Add opt-in draft PR creation and then Jenkins orchestration. | One verified PR per repository and campaign. Repeat runs avoid duplicates. Human review before merge. |
