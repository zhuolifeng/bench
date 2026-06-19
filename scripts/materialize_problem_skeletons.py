#!/usr/bin/env python3
"""Materialize Harbor task skeletons from difficult_problem_specs_100.md."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_SPECS = ROOT / "difficult_problem_specs_100.md"
DEFAULT_OUT = ROOT / "generated_harbor"


CATEGORY_SLUGS = {
    "Build Systems And Compilers": "software-engineering",
    "Distributed Services And DevOps": "devops",
    "Data Engineering": "data-processing",
    "Machine Learning And MLOps": "machine-learning",
    "Web And API Engineering": "software-engineering",
    "Systems, Networking, And Storage": "systems",
    "Security, Compliance, And Forensics": "security",
    "Scientific And Numerical Computing": "scientific-computing",
    "Algorithmic And Formal Tasks": "algorithms",
    "Observability And Reliability": "observability",
}


def slugify(text: str) -> str:
    text = text.lower()
    text = re.sub(r"[^a-z0-9]+", "_", text)
    return text.strip("_")


def parse_specs(path: Path) -> list[dict[str, str]]:
    tasks: list[dict[str, str]] = []
    category = "Uncategorized"
    pattern = re.compile(r"^(?P<num>\d{3})\. (?P<title>.+?) - (?P<body>.+)$")

    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            category = line[3:].strip()
            continue

        match = pattern.match(line)
        if not match:
            continue

        tasks.append(
            {
                "number": match.group("num"),
                "title": match.group("title").strip(),
                "body": match.group("body").strip(),
                "category": category,
                "category_slug": CATEGORY_SLUGS.get(category, slugify(category)),
            }
        )

    return tasks


def write_file(path: Path, content: str, force: bool) -> bool:
    if path.exists() and not force:
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return True


def task_toml(task: dict[str, str]) -> str:
    return f"""version = "1.0"

[metadata]
author_name = "TermiGen Hard Task Generator"
author_email = "bench@example.com"
difficulty = "hard"
category = "{task['category_slug']}"
tags = [ "terminal-bench-2", "hard", "generated-blueprint" ]
expert_time_estimate_min = 60.0
junior_time_estimate_min = 180.0

[verifier]
timeout_sec = 300.0

[agent]
timeout_sec = 1200.0

[environment]
build_timeout_sec = 900.0
cpus = 2
memory_mb = 4096
storage_mb = 10240
gpus = 0
allow_internet = false
mcp_servers = []

[verifier.env]

[solution.env]
"""


def instruction_md(task: dict[str, str]) -> str:
    return f"""# {task['title']}

You are working in a broken terminal task environment. Diagnose the issue, modify the files in the environment, and produce the final artifacts required by the verifier.

## Scenario

{task['body']}

## Expected Work

- Inspect the project layout and failing behavior before editing files.
- Identify the root cause rather than bypassing the verifier.
- Apply the smallest robust fix that makes the intended behavior pass.
- Run the relevant local checks before finishing.

## Completion Signal

The task is complete when `/tests/test.sh` exits with status 0 and writes `1` to `/logs/verifier/reward.txt`.
"""


def dockerfile(task: dict[str, str]) -> str:
    return f"""FROM ubuntu:22.04

ENV DEBIAN_FRONTEND=noninteractive
RUN apt-get update && apt-get install -y --no-install-recommends \\
    bash \\
    ca-certificates \\
    coreutils \\
    python3 \\
    python3-pip \\
    pytest \\
    && rm -rf /var/lib/apt/lists/*

WORKDIR /workspace
COPY README_TASK_BLUEPRINT.md /workspace/README_TASK_BLUEPRINT.md

# This skeleton is intentionally not a completed benchmark task yet.
# Materialize source files, broken behavior, and a real verifier before use.
"""


def blueprint_readme(task: dict[str, str]) -> str:
    return f"""# Task Blueprint: {task['title']}

Source spec number: {task['number']}
Category: {task['category']}

## Failure Design

{task['body']}

## Implementation Notes

Create a realistic broken environment for this spec. The initial state must fail the verifier, while a reference solution must pass three consecutive runs.

## Verifier Direction

Use deterministic assertions against final behavior or final artifacts. Do not check for a specific patch unless implementation structure makes that unavoidable.
"""


def test_sh() -> str:
    return """#!/bin/bash
set -euo pipefail

pytest /tests/test_outputs.py -rA
_EXIT_CODE=$?
mkdir -p /logs/verifier
if [ $_EXIT_CODE -eq 0 ]; then
    echo 1 > /logs/verifier/reward.txt
else
    echo 0 > /logs/verifier/reward.txt
fi
exit $_EXIT_CODE
"""


def test_outputs_py(task: dict[str, str]) -> str:
    return f'''"""
Placeholder verifier for generated task skeleton {task["number"]}.

Replace this file with task-specific behavioral assertions before benchmarking.
"""


def test_task_is_materialized():
    assert False, (
        "Task skeleton {task['number']} has not been materialized into a real "
        "benchmark environment yet. Replace environment files and verifier tests."
    )
'''


def blueprint_json(task: dict[str, str], task_id: str) -> str:
    payload = {
        "task_id": task_id,
        "number": task["number"],
        "title": task["title"],
        "category": task["category"],
        "category_slug": task["category_slug"],
        "spec": task["body"],
        "target_teacher_pass_at_1": "70-85%",
        "target_qwen_pass_at_1": "35-55%",
        "status": "skeleton",
    }
    return json.dumps(payload, indent=2, ensure_ascii=False) + "\n"


def materialize(tasks: list[dict[str, str]], out_dir: Path, force: bool) -> tuple[int, int]:
    written = 0
    skipped = 0

    for task in tasks:
        task_id = f"problem_{task['number']}_{slugify(task['title'])}"
        task_dir = out_dir / task_id
        files = {
            task_dir / "task.toml": task_toml(task),
            task_dir / "instruction.md": instruction_md(task),
            task_dir / "environment" / "Dockerfile": dockerfile(task),
            task_dir / "environment" / "README_TASK_BLUEPRINT.md": blueprint_readme(task),
            task_dir / "tests" / "test.sh": test_sh(),
            task_dir / "tests" / "test_outputs.py": test_outputs_py(task),
            task_dir / "blueprint.json": blueprint_json(task, task_id),
        }

        for path, content in files.items():
            if write_file(path, content, force):
                written += 1
            else:
                skipped += 1

        test_path = task_dir / "tests" / "test.sh"
        if test_path.exists():
            test_path.chmod(0o755)

    return written, skipped


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--specs", type=Path, default=DEFAULT_SPECS)
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT)
    parser.add_argument("--force", action="store_true")
    args = parser.parse_args()

    tasks = parse_specs(args.specs)
    if len(tasks) != 100:
        raise SystemExit(f"expected 100 specs, found {len(tasks)}")

    written, skipped = materialize(tasks, args.out, args.force)
    print(f"materialized {len(tasks)} task skeletons in {args.out}")
    print(f"files written: {written}; files skipped: {skipped}")


if __name__ == "__main__":
    main()
