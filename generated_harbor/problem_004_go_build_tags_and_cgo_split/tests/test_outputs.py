import os
import shutil
import subprocess
from pathlib import Path


def root() -> Path:
    return Path(os.environ.get("TASK_ROOT", "/workspace"))


def build_and_run(work: Path, tag: str | None) -> str:
    out = work / ("app_" + (tag or "default"))
    env = os.environ.copy()
    env["CGO_ENABLED"] = "0"
    cmd = ["go", "build", "-o", str(out)]
    if tag:
        cmd.extend(["-tags", tag])
    cmd.append(".")
    subprocess.run(cmd, cwd=work, env=env, check=True)
    return subprocess.check_output([str(out)], text=True).strip()


def test_all_go_modes_build_without_cgo(tmp_path):
    work = tmp_path / "repo"
    shutil.copytree(root(), work)
    assert build_and_run(work, None) == "default"
    assert build_and_run(work, "edge") == "edge"
    assert build_and_run(work, "cloud") == "cloud"
