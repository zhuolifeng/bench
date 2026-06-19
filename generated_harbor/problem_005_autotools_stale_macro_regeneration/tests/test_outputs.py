import os
import shutil
import subprocess
from pathlib import Path


def root() -> Path:
    return Path(os.environ.get("TASK_ROOT", "/workspace"))


def test_regenerated_makefile_uses_math_libs(tmp_path):
    work = tmp_path / "repo"
    shutil.copytree(root(), work)
    subprocess.run(["./bootstrap.sh"], cwd=work, check=True)
    subprocess.run(["./configure"], cwd=work, check=True)
    subprocess.run(["make", "clean"], cwd=work, check=False)
    subprocess.run(["make", "check"], cwd=work, check=True)
    assert "MATH_LIBS=-lm" in (work / "Makefile").read_text()
