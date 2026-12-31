# Regression suite for the harness

Run offline unit tests on each change. Keep real build and live Copilot integration results separate.

| Stage | Test input | Expected result |
|---|---|---|
| M1 | Direct, shared, mixed, missing and dynamic declarations | Candidate, platform check, review, input error and review respectively |
| M2 | Failed baseline, missing XML, zero tests, skipped required test, timeout or unresolved version | No migration. Record distinct reasons. |
| M2 | Stale passing XML plus new failed process | Reject even if old totals look correct |
| M3 | Unknown action or instruction in a build log | Reject action without executing it |
| M4 | Shared BOM plus local override | Require ownership review before transformation |
| M5 | Same test total but one original test replaced | Reject by test identity |
| M5 | Changed API response, modified evaluator, disabled assertion or second recipe diff | Reject and identify the evidence |
| M6 | Repeated identical error or exhausted budget | Stop and preserve last valid snapshot |
| M7 | Repeated request at identical revision | Reuse existing PR or report unchanged |

Compare recipes alone with recipes plus Copilot on identical revisions. Record verified successes, false acceptances, interventions, duration and cost. Treat any false acceptance as a release blocker.
