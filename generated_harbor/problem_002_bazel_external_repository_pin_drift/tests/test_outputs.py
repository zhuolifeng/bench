import os
import shutil
import subprocess
from pathlib import Path


def root() -> Path:
    return Path(os.environ.get("TASK_ROOT", "/workspace"))


def test_sandboxed_generation_is_reproducible(tmp_path):
    work = tmp_path / "repo"
    shutil.copytree(root(), work)
    subprocess.run(["python3", "tools/build.py", "--sandbox"], cwd=work, check=True)
    subprocess.run(["python3", "-m", "pytest", "tests/test_contract.py", "-q"], cwd=work, check=True)
    generated = (work / "generated" / "user_pb.py").read_text()
    assert "NORMALIZATION_MODE = 'normalized'" in generated
