import os
import shutil
import subprocess
from pathlib import Path


def root() -> Path:
    return Path(os.environ.get("TASK_ROOT", "/workspace"))


def test_workspace_does_not_leak_legacy_feature(tmp_path):
    work = tmp_path / "repo"
    shutil.copytree(root(), work)
    subprocess.run(["cargo", "test", "--workspace"], cwd=work, check=True)
    result = subprocess.run(["cargo", "run", "-q", "-p", "app"], cwd=work, text=True, capture_output=True)
    assert result.returncode == 0, result.stderr
    assert result.stdout.strip() == '{"value":42}'
    assert 'legacy-format' not in (work / "app" / "Cargo.toml").read_text()
