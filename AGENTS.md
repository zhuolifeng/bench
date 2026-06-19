# Repository Guidelines

## Project Structure & Module Organization
The repository has a small root and a very large task corpus. Use `README.md` for dataset-level usage, `bash_agent.py` for TerminalBench 1.0 runs, and `bash_agent_harbor.py` for Harbor runs. Harbor tasks live under `environments_harbor/<task_name>/` and typically contain `task.toml`, `instruction.md`, `environment/Dockerfile`, and `tests/`. The legacy TerminalBench 1.0 archive is stored as `termigen_env.zip`; extracted `environments/` content is optional and not committed by default.

## Build, Test, and Development Commands
There is no single project-wide build step; work is usually task-specific.

- `python -m py_compile bash_agent.py bash_agent_harbor.py`: quick syntax check for the agent entrypoints.
- `harbor run -p environments_harbor/ -t hello-world --agent-import-path bash_agent_harbor:BashAgent --debug`: run one Harbor task locally.
- `tb run --dataset-path environments --task-id hello-world --agent-import-path bash_agent:BashAgent --log-level debug`: run one extracted TerminalBench 1.0 task.
- `pytest environments_harbor/<task>/tests/test_outputs.py`: inspect verifier logic when editing a task’s expected behavior.

## Coding Style & Naming Conventions
Keep Markdown, TOML, and Python edits compact and readable. Follow existing style in the touched file: Python uses 4-space indentation and snake_case; task directories use lowercase, underscore-separated names with a difficulty suffix such as `go_build_tags_conditional_hard`. Preserve canonical filenames like `task.toml`, `instruction.md`, `test.sh`, and `test_outputs.py`.

## Testing Guidelines
Every Harbor task should keep verifier inputs and expectations aligned. Update `tests/test.sh` only when the execution contract changes; it normally runs `pytest /tests/test_outputs.py` and writes reward output. Put assertions in `test_outputs.py`, name tests `test_*`, and prefer deterministic checks against files under `/tmp/solution` or other explicit artifacts produced by the solution.

## Commit & Pull Request Guidelines
Recent history uses short, imperative subjects such as `Fix ...`, `Add ...`, and `Remove ...`. Keep commits narrowly scoped to one agent change or one task family. For pull requests, include the affected task paths, a short rationale, exact validation commands, and screenshots only when the change affects rendered docs or UI output.

## Task Authoring Notes
When adding or updating a task, keep metadata in `task.toml` consistent with the verifier and Docker environment. Avoid broad repository-wide refactors; contributors usually work on isolated tasks or the two agent entrypoints.
