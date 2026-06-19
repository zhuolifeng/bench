import ctypes
import os
import shutil
import subprocess
from pathlib import Path


def root() -> Path:
    return Path(os.environ.get("TASK_ROOT", "/workspace"))


def exported_symbols(lib: Path) -> set[str]:
    output = subprocess.check_output(["nm", "-D", "--defined-only", str(lib)], text=True)
    symbols = set()
    for line in output.splitlines():
        parts = line.split()
        if len(parts) >= 3:
            symbols.add(parts[-1].split("@", 1)[0])
    return symbols


def test_only_public_symbol_is_exported(tmp_path):
    work = tmp_path / "repo"
    shutil.copytree(root(), work)
    subprocess.run(["make", "clean"], cwd=work, check=False)
    subprocess.run(["make"], cwd=work, check=True)
    symbols = exported_symbols(work / "libcalc.so")
    assert "public_add" in symbols
    assert "internal_reset_counter" not in symbols
    lib = ctypes.CDLL(str(work / "libcalc.so"))
    assert lib.public_add(2, 5) == 7
