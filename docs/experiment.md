# Experiment 01 — Build execution

## Architecture

```mermaid
flowchart LR
    A[job.yml: requested workflows and parameters] --> B[run_job.py]
    C[.woodpecker/: permanent native workflows] --> B
    B --> D[Woodpecker CLI local backend]
    D --> E[Native tools and results]
```

No build.yml, project-specific task model or independent executor. The adapter checks names, supplies native --env flags and invokes Woodpecker once. If several workflows are requested, it supplies the selected native files together in a temporary directory, without modifying their contents. All share the same parameters. Within each workflow Woodpecker manages step execution. The upstream v3.21.0 CLI executes multiple workflows sequentially and does not yet implement workflow-level dependency scheduling (see [runExec](https://github.com/woodpecker-ci/woodpecker/blob/v3.21.0/cli/exec/exec.go)); use steps within one workflow for dependencies and parallel work. No custom scheduler.

## Request

```yaml
workflows:
  - tests
parameters:
  TEST_SELECTION: tests/test_sample.py::test_addition
```

Change TEST_SELECTION to tests/test_sample.py to run the whole file, without changing the permanent workflow or the adapter. Run python run_job.py locally or request /woodpecker run on GitHub. The trigger does not select tasks. It executes the committed job.yml at the exact triggering revision. Parameters are ordinary non-secret strings; workflow code must use shell-safe variable expansion. Do not execute untrusted workflow definitions with the local backend.

## Verification

The standalone CLI itself already passed on Linux and Windows. Verify the new adapter using the same single-test request; check the actual JUnit result and then change only job.yml to select both tests. No further artificial tests of Woodpecker features. Other CI responsibilities are outside this experiment.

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


### Successful installation retry

[Run 51114308828](https://github.com/brainboxemb/exp.2026-021.woodpecker-ci/actions/runs/51114308828), source `8694036b78fe203c072d858f8fc3115ad60590fb`.

| Measurement | Linux | Windows |
| --- | ---: | ---: |
| Download | 0.197 s | 0.456 s |
| Extraction | 0.225 s | 1.182 s |
| Version invocation | 0.011 s | 0.319 s |
| Python dependency installation | 6.032 s | 14.016 s |
| Woodpecker invocation including test | 0.775 s | 1.086 s |
| Result | 1 passed | 1 passed |

Both jobs succeeded. These are hosted-runner measurements of the original direct CLI invocation, not of the new adapter.
