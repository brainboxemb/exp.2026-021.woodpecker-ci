"""Translate a job request into a single native Woodpecker CLI invocation.

---
kind: implementation
component: job
purpose: Select existing workflows and pass job parameters without implementing an executor.
context:
  experiment: docs/experiment.md
---
"""

import re
import shutil
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

import yaml


def main() -> int:
    """Read job.yml from the repository root and delegate execution to Woodpecker."""
    root = Path(__file__).resolve().parent
    request = yaml.safe_load((root / "job.yml").read_text(encoding="utf-8"))
    if not isinstance(request, dict) or set(request) != {"workflows", "parameters"}:
        raise ValueError("job.yml requires workflows and parameters")
    names = request["workflows"]
    parameters = request["parameters"]
    if (not isinstance(names, list) or not names
            or any(not isinstance(n, str) or not re.fullmatch(r"[a-z][a-z0-9-]*", n) for n in names)
            or len(set(names)) != len(names)):
        raise ValueError("Select unique workflow names")
    if not isinstance(parameters, dict) or any(
        not isinstance(k, str) or not re.fullmatch(r"[A-Z][A-Z0-9_]*", k)
        or not isinstance(v, str) for k, v in parameters.items()
    ):
        raise ValueError("Parameters must be uppercase names and string values")
    paths = [root / ".woodpecker" / (name + ".yml") for name in names]
    if any(not path.is_file() for path in paths):
        raise ValueError("Unknown Woodpecker workflow")
    command = ["woodpecker-cli", "exec", "--backend-engine", "local",
               "--repo-path", str(root), "--pipeline-event", "manual"]
    for key, value in parameters.items():
        command.extend(("--env", f"{key}={value}"))
    (root / "results").mkdir(exist_ok=True)
    if len(paths) == 1:
        return subprocess.run([*command, str(paths[0])], cwd=root).returncode
    with TemporaryDirectory() as directory:
        for path in paths:
            shutil.copyfile(path, Path(directory) / path.name)
        return subprocess.run([*command, directory], cwd=root).returncode


if __name__ == "__main__":
    raise SystemExit(main())
