# EXP-021 — Woodpecker CI

Evaluate the upstream Woodpecker CLI as a standalone execution engine, locally and on GitHub Actions.

## Scope

1. Install the pinned upstream CLI and measure download, extraction and startup on Linux and Windows.
2. Execute one selected Python test and then, on a separate request, the whole test file using native Woodpecker YAML.
3. Check native failure propagation, test evidence and whether execution requires a second checkout.
4. Trigger the same pipeline explicitly through GitHub comments and manual dispatch.

No CI server, Docker, custom executor, wheels, publication or automatic verification on commits and merges. This is a separate experiment; EXP-019 is not changed.

Upstream references: [local execution](https://woodpecker-ci.org/docs/usage/local-execution), [local backend](https://woodpecker-ci.org/docs/administration/configuration/backends/local), [workflow syntax](https://woodpecker-ci.org/docs/usage/workflow-syntax).

## Status

Initial experiment; measurements must come from actual runs.
