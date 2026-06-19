import os
import shutil
import subprocess
from pathlib import Path


def root() -> Path:
    return Path(os.environ.get("TASK_ROOT", "/workspace"))


def test_jni_build_uses_active_jdk_headers(tmp_path):
    work = tmp_path / "repo"
    shutil.copytree(root(), work)
    subprocess.run(["make", "clean"], cwd=work, check=False)
    result = subprocess.run(["make", "check"], cwd=work, text=True, capture_output=True)
    assert result.returncode == 0, result.stdout + result.stderr
    assert "jni-ok" in result.stdout
    makefile = (work / "Makefile").read_text()
    assert "/opt/jdk" not in makefile
