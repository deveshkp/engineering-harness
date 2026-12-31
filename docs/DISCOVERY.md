# Spring migration pilot

From this folder run with Python 3.10+ and no external packages.

    python3 -m unittest discover -s tests -v
    python3 -m spring_migration inspect fixtures/direct-version --json
    python3 -m spring_migration inspect fixtures/shared-platform --json
    python3 -m spring_migration inspect /path/to/your/checkout --json

The inspector reads local files. It never invokes Gradle, contacts a model, edits a project or publishes results. Exit 0 means a report was produced, including review outcomes. Exit 2 means an argument or input error.

| Route | What to do |
|---|---|
| preview_candidate | Verify the declared plugin and resolved dependencies before a future preview |
| check_platform | Check the upstream BOM and ask its owning team which release supplies the required Boot version |
| review | Check file and line evidence, resolve ambiguity and add a regression fixture before expanding detection |

The two synthetic Gradle snippets are discovery fixtures only. The example.bank platform is fictional. Its 2.8.0 version belongs to the platform. The effective Spring Boot version remains unknown for both examples. The campaign file holds illustrative inputs from the build plan. Confirm release availability and internal approval before any upgrade.

## Supported input

Single-line literal Boot plugin IDs with explicit versions and implementation or api platform/enforcedPlatform calls in build.gradle or build.gradle.kts. Configure known shared coordinates in the campaign. Simple Java plugin and unversioned starter lines are recognized. Unrecognized lines, settings scripts, version catalogs, properties, additional modules and mixed declarations trigger conservative review. Build output, Git and Gradle cache directories are skipped. This heuristic does not parse Groovy or Kotlin, evaluate scripts, follow plugin management or verify compatibility. Never authorize changes from the route alone.

## Next experiment

Choose one service with a direct declaration and passing tests. Compare the report with the Gradle runtime dependency graph in a trusted build environment. Capture unsupported patterns as sanitized fixtures. Add a preview command using an isolated worktree, a baseline test run and pinned OpenRewrite recipes. Save the diff and before/after test counts. Reject a failing baseline, skipped tests, unrelated changes or unresolved versions. Require a second run to produce no further changes. Only then add bounded model-assisted repair and human-reviewed pull requests.
