import os
import shutil
import subprocess
import sys
from pathlib import Path


def root() -> Path:
    return Path(os.environ.get("TASK_ROOT", "/workspace"))


def test_package_installs_without_cuda(tmp_path):
    work = tmp_path / "repo"
    target = tmp_path / "site"
    shutil.copytree(root(), work)
    env = os.environ.copy()
    env.pop("CUDA_HOME", None)
    subprocess.run(
        [sys.executable, "-m", "pip", "install", "--no-index", "--no-deps", "--target", str(target), "."],
        cwd=work,
        env=env,
        check=True,
    )
    code = "import optional_kernel; assert optional_kernel.scale([1, 3], 4) == [4, 12]"
    subprocess.run([sys.executable, "-c", code], env={**env, "PYTHONPATH": str(target)}, check=True)
