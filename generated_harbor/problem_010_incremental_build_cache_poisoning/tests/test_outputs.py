import os
import shutil
import subprocess
from pathlib import Path


def root() -> Path:
    return Path(os.environ.get("TASK_ROOT", "/workspace"))


def run_app(work: Path) -> str:
    return subprocess.check_output([str(work / "app")], text=True).strip()


def test_incremental_schema_change_regenerates_header(tmp_path):
    work = tmp_path / "repo"
    shutil.copytree(root(), work)
    subprocess.run(["make", "clean"], cwd=work, check=False)
    subprocess.run(["make"], cwd=work, check=True)
    assert run_app(work) == "v1"
    (work / "schema.txt").write_text("SCHEMA_VERSION=v2\n")
    subprocess.run(["make"], cwd=work, check=True)
    assert run_app(work) == "v2"
    makefile = (work / "Makefile").read_text()
    assert "generated.h: tools/gen_header.py schema.txt" in makefile
