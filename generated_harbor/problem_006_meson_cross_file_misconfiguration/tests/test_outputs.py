import os
import shutil
import subprocess
from pathlib import Path


def root() -> Path:
    return Path(os.environ.get("TASK_ROOT", "/workspace"))


def test_cross_file_uses_target_pkg_config_paths(tmp_path):
    work = tmp_path / "repo"
    shutil.copytree(root(), work)
    result = subprocess.run(["python3", "tools/check_cross_file.py"], cwd=work, text=True, capture_output=True)
    assert result.returncode == 0, result.stderr + result.stdout
    text = (work / "cross" / "arm64.ini").read_text()
    assert "aarch64-linux-gnu" in text
    assert "exe_wrapper" in text
