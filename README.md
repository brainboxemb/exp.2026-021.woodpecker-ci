# EXP-021 — Woodpecker CI

A standalone build execution experiment, locally and on GitHub Actions.

- `.woodpecker/`: permanent native workflows (replaces build.yml).
- `job.yml`: work requested for this run, including parameters.
- `run_job.py`: minimal invocation adapter, not an execution engine.
- `.github/workflows/ci.yml`: CI orchestration (explicit trigger, checkout, tooling and evidence).

Run from the checkout with Python, Git, Bash and Woodpecker CLI v3.21.0 on PATH:

```sh
python -m pip install -r requirements-test.txt
python run_job.py
```

On GitHub, post `/woodpecker run` as owner or use manual dispatch. No automatic verification, packaging, Docker or server. This experiment covers build execution only; release, publication and other CI responsibilities are separate.

See [experiment and measurements](docs/experiment.md).
