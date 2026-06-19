import os
import shutil
import subprocess
from pathlib import Path


def root() -> Path:
    return Path(os.environ.get("TASK_ROOT", "/workspace"))


def test_cmake_build_uses_modern_abi(tmp_path):
    src = root()
    work = tmp_path / "build"
    shutil.copytree(src, work)
    subprocess.run(["cmake", "-S", str(work), "-B", str(work / "build")], check=True)
    subprocess.run(["cmake", "--build", str(work / "build")], check=True)
    app = subprocess.run([str(work / "build" / "service")], text=True, capture_output=True)
    assert app.returncode == 0, app.stderr
    assert app.stdout.strip() == "v2:alice|adapter-ok"
    probe = subprocess.check_output([str(work / "build" / "abi_probe")], text=True).strip()
    assert probe == "v2:probe"
