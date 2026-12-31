# First Copilot assignment — establish a reproducible baseline

Open a feature branch named feat/baseline. Read AGENTS.md and run the current tests. Implement only M2 from BUILD-PLAN.md.

1. Add a minimal runnable Spring Boot 3.5.3 Gradle service under fixtures/runnable-service. Keep the existing snippet fixtures untouched. Use Java 17, a verified compatible Gradle wrapper, a GET /ping endpoint returning {"status":"ok"}, a context test and an HTTP contract test. Document the wrapper source and verify its checksum. If downloads are blocked, report the missing integration evidence.
2. Implement python3 -m harness baseline --repo fixtures/runnable-service --out reports/pilot. Restrict execution to the trusted sample for this milestone. Copy it into a fresh temporary build directory without following symlinks. Reject output inside the target. Run the wrapper with an argument list, a timeout and a minimal environment. Never execute model-supplied commands.
3. Run clean build and dependencyInsight for org.springframework.boot:spring-boot on runtimeClasspath. Parse fresh JUnit XML. Write baseline.json with source revision or content fingerprint, Java and Gradle versions, resolved Boot version, test identities by suite, outcomes, duration, status and failure reason. Keep raw logs local and redact sensitive values.
4. Fail closed on missing evidence. Only a successful build, the expected resolved version and both executed passing tests qualify. Return zero for pass and nonzero for failure or blocked. Keep fake runner unit tests offline. Add a separate real integration command.
5. Prove two clean runs agree on version and test identities, excluding elapsed time. Verify source contents are unchanged. Run all tests and update README. Report actual commands and any unverified assumptions.

Stop after M2. Do not migrate the fixture, call a live model, add Jenkins or publish a PR.
