# Engineering harness

Local Spring Boot migration pilot for VS Code, GitHub Enterprise and Copilot CLI.

## Start here

Use Python 3.10+ from the project root. Discovery needs no credentials or downloads.

    python3 -m unittest discover -s tests -v
    python3 -m harness inspect --repo fixtures/direct-version
    python3 -m harness inspect --repo fixtures/shared-platform

The first example returns preview_candidate. The second returns check_platform because the shared platform owns dependency management. Both leave resolved_boot_version unknown. See [supported syntax](docs/DISCOVERY.md). Real Gradle projects commonly return review.

**Next action** — Open [NEXT-TASK.md](NEXT-TASK.md) and give the assignment to Copilot in VS Code. The first change should demonstrate a trustworthy baseline on a synthetic service.

## Current scope

Working today — read-only static inspection of Gradle snippets, a JSON campaign, tests and a harness CLI. Skills are authored guidance. No Copilot integration, Gradle execution, recipe, migration or PR automation has been tested or enabled. The target 4.1.3 is provisional.

[Architecture](docs/ARCHITECTURE.md) · [Build sequence](BUILD-PLAN.md) · [Acceptance tests](docs/EVALUATION-PLAN.md) · [Builder rules](AGENTS.md)
