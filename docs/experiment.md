# Experiment 01 — Standalone execution

## Question

Can the upstream Woodpecker CLI replace our custom executor for selected Python tests without installing a server, using Docker, or cloning twice?

## Native workflow

`job.yml` is a Woodpecker workflow, not a custom format. `jobs/all.yml` and `jobs/failure.yml` are independent requests. The local backend uses the shell named by `image`. Bash, Git and Python must be available on PATH (on Windows, Git Bash).

## Local execution

Use Woodpecker v3.21.0 from its [official release](https://github.com/woodpecker-ci/woodpecker/releases/tag/v3.21.0). Extract the archive, add the executable to PATH, then run from the checkout:

```sh
python -m pip install -r requirements-test.txt
woodpecker-cli --version
woodpecker-cli exec --backend-engine local --repo-path . --pipeline-event manual job.yml
woodpecker-cli exec --backend-engine local --repo-path . --pipeline-event manual jobs/all.yml
```

The two requests should generate results/single.xml with one passing test and results/all.xml with two passing tests, respectively. Neither should create a wheel. To test failure propagation, explicitly execute jobs/failure.yml; the command should fail and results/unexpected.txt must not appear.

## GitHub execution

Run **Woodpecker experiment** manually, or create an owner comment on an experiment issue with exactly one of:

- `/woodpecker single`
- `/woodpecker all`
- `/woodpecker failure`

A request executes only its named workflow on Linux and Windows, with the exact triggering revision. The workflow records CLI installation and execution durations and retains native test output. No push or merge triggers. The local backend is not isolated; only trusted repository code should run.

## Acceptance

- Record separate download, extraction, startup, Python dependency setup and workflow execution times.
- Verify selected test identities and counts; do not infer them from a successful exit alone.
- Verify no extra clone, no server and no Docker.
- Verify intentional nonzero result and that the following step was not run.
- Distinguish hosted runner evidence from a developer's local machine.

## Results

### First single-test request

[Run 51114064022](https://github.com/brainboxemb/exp.2026-021.woodpecker-ci/actions/runs/51114064022), source `30d020f66eb3f9e71e955e8f4f95ee43a717d136`.

| Measurement | Linux x64 | Windows x64 |
| --- | ---: | ---: |
| Archive bytes | 21,387,681 | 21,762,515 |
| Download | 0.494 s | 0.621 s |
| Extraction | 0.232 s | Failed |
| CLI version invocation | 0.015 s | Not run |
| Python dependency installation | 5.965 s | Not run |
| Complete Woodpecker invocation | 0.416 s | Not run |
| Selected test | 1 passed (test_addition) | Not run |

Linux completed successfully and retained the native JUnit report. Windows failed before execution because GNU tar interpreted the drive-letter archive path as a remote host. Use Python's standard ZIP extraction on Windows rather than GNU tar; this is an installation problem, not yet evidence about the local backend on Windows. The retry remains to be verified.
