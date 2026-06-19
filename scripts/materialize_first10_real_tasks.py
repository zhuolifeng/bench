#!/usr/bin/env python3
"""Replace generated problem_001..010 skeletons with runnable task files."""

from __future__ import annotations

from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "generated_harbor"


def write(task: str, rel: str, content: str, executable: bool = False) -> None:
    path = BASE / task / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content.lstrip("\n"), encoding="utf-8")
    if executable:
        path.chmod(0o755)


def common_test_sh() -> str:
    return """#!/bin/bash
set +e
pytest /tests/test_outputs.py -rA
_EXIT_CODE=$?
mkdir -p /logs/verifier
if [ $_EXIT_CODE -eq 0 ]; then
    echo 1 > /logs/verifier/reward.txt
else
    echo 0 > /logs/verifier/reward.txt
fi
exit $_EXIT_CODE
"""


def dockerfile(packages: str) -> str:
    return f"""FROM ubuntu:22.04

ENV DEBIAN_FRONTEND=noninteractive
RUN apt-get update && apt-get install -y --no-install-recommends \\
    bash ca-certificates coreutils python3 python3-pip pytest {packages} \\
    && rm -rf /var/lib/apt/lists/*

WORKDIR /workspace
COPY . /workspace
"""


def task_toml(category: str, cpus: int = 2, memory: int = 4096) -> str:
    return f"""version = "1.0"

[metadata]
author_name = "TermiGen Hard Task Generator"
author_email = "bench@example.com"
difficulty = "hard"
category = "{category}"
tags = [ "terminal-bench-2", "hard", "materialized" ]
expert_time_estimate_min = 60.0
junior_time_estimate_min = 180.0

[verifier]
timeout_sec = 300.0

[agent]
timeout_sec = 1200.0

[environment]
build_timeout_sec = 900.0
cpus = {cpus}
memory_mb = {memory}
storage_mb = 10240
gpus = 0
allow_internet = false
mcp_servers = []

[verifier.env]

[solution.env]
"""


def materialize_001() -> None:
    task = "problem_001_cmake_transitive_abi_mismatch"
    blueprint = BASE / task / "environment" / "README_TASK_BLUEPRINT.md"
    blueprint.unlink(missing_ok=True)
    write(task, "task.toml", task_toml("software-engineering"))
    write(task, "instruction.md", """
# CMake transitive ABI mismatch

The C++ service builds, but its runtime output shows that `core` was compiled with the legacy string ABI contract while `adapter` expects the modern contract. Diagnose the CMake target configuration and fix the build so the app and ABI probe agree on the modern `v2` format.

Do not rewrite the verifier or hardcode the final output in `app/main.cpp`. The intended fix is in the build/library configuration.
""")
    write(task, "environment/Dockerfile", dockerfile("cmake g++ make"))
    write(task, "environment/CMakeLists.txt", """
cmake_minimum_required(VERSION 3.16)
project(abi_mismatch LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

add_library(core STATIC core/core.cpp)
target_include_directories(core PUBLIC core)
target_compile_definitions(core PUBLIC CORE_LEGACY_ABI=1)

add_library(adapter STATIC adapter/adapter.cpp)
target_include_directories(adapter PUBLIC adapter)
target_link_libraries(adapter PUBLIC core)

add_executable(service app/main.cpp)
target_link_libraries(service PRIVATE adapter)

add_executable(abi_probe tests/abi_probe.cpp)
target_link_libraries(abi_probe PRIVATE core)
""")
    write(task, "environment/core/core.h", """
#pragma once
#include <string>

std::string encode_user(const std::string& name);
""")
    write(task, "environment/core/core.cpp", """
#include "core.h"

std::string encode_user(const std::string& name) {
#ifdef CORE_LEGACY_ABI
    return "v1:" + name;
#else
    return "v2:" + name;
#endif
}
""")
    write(task, "environment/adapter/adapter.h", """
#pragma once
#include <string>

std::string render_user(const std::string& name);
""")
    write(task, "environment/adapter/adapter.cpp", """
#include "adapter.h"
#include "core.h"
#include <stdexcept>

std::string render_user(const std::string& name) {
    auto encoded = encode_user(name);
    if (encoded.rfind("v2:", 0) != 0) {
        throw std::runtime_error("adapter expected modern v2 ABI payload");
    }
    return encoded + "|adapter-ok";
}
""")
    write(task, "environment/app/main.cpp", """
#include "adapter.h"
#include <iostream>

int main() {
    std::cout << render_user("alice") << "\\n";
    return 0;
}
""")
    write(task, "environment/tests/abi_probe.cpp", """
#include "core.h"
#include <iostream>

int main() {
    std::cout << encode_user("probe") << "\\n";
    return 0;
}
""")
    write(task, "tests/test.sh", common_test_sh(), True)
    write(task, "tests/test_outputs.py", """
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
""")
    write(task, "reference_solution.md", """
# Reference solution

Remove the public `CORE_LEGACY_ABI=1` compile definition from the `core` CMake target, or replace it with the modern default so both `core` and `adapter` use `v2` payloads.
""")


def materialize_002() -> None:
    task = "problem_002_bazel_external_repository_pin_drift"
    blueprint = BASE / task / "environment" / "README_TASK_BLUEPRINT.md"
    blueprint.unlink(missing_ok=True)
    write(task, "task.toml", task_toml("software-engineering"))
    write(task, "instruction.md", """
# Bazel external repository pin drift

The project uses a small hermetic build driver that mimics a sandboxed Bazel protobuf generation path. The sandboxed build fails because the external rule pin in `deps.lock` selects an older generator contract.

Fix the external pin/configuration so the sandboxed build and tests pass. Do not edit generated files directly; they must be reproducible from the source schema.
""")
    write(task, "environment/Dockerfile", dockerfile(""))
    write(task, "environment/deps.lock", "proto_rules=1.1\n")
    write(task, "environment/schema/user.proto", """
message User {
  string id = 1;
  string email = 2;
}
""")
    write(task, "environment/tools/build.py", """
#!/usr/bin/env python3
from pathlib import Path
import argparse


ROOT = Path(__file__).resolve().parents[1]


def read_pin() -> str:
    for line in (ROOT / "deps.lock").read_text().splitlines():
        if line.startswith("proto_rules="):
            return line.split("=", 1)[1].strip()
    raise SystemExit("missing proto_rules pin")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--sandbox", action="store_true")
    args = parser.parse_args()
    pin = read_pin()
    if args.sandbox and pin != "1.2":
        raise SystemExit(f"sandbox requires proto_rules 1.2, got {pin}")

    out = ROOT / "generated"
    out.mkdir(exist_ok=True)
    suffix = "normalized" if pin == "1.2" else "legacy"
    (out / "user_pb.py").write_text(
        "SCHEMA_VERSION = '1.2'\\n"
        f"NORMALIZATION_MODE = '{suffix}'\\n"
        "FIELDS = ['id', 'email']\\n"
    )


if __name__ == "__main__":
    main()
""", True)
    write(task, "environment/tests/test_contract.py", """
import importlib.util
from pathlib import Path


def test_generated_contract():
    generated = Path(__file__).resolve().parents[1] / "generated" / "user_pb.py"
    spec = importlib.util.spec_from_file_location("user_pb", generated)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    assert module.SCHEMA_VERSION == "1.2"
    assert module.NORMALIZATION_MODE == "normalized"
    assert module.FIELDS == ["id", "email"]
""")
    write(task, "tests/test.sh", common_test_sh(), True)
    write(task, "tests/test_outputs.py", """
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
""")
    write(task, "reference_solution.md", """
# Reference solution

Update `deps.lock` from `proto_rules=1.1` to `proto_rules=1.2`. The generated file should then be produced by `tools/build.py --sandbox`, not edited by hand.
""")


def materialize_003() -> None:
    task = "problem_003_rust_workspace_feature_leakage"
    blueprint = BASE / task / "environment" / "README_TASK_BLUEPRINT.md"
    blueprint.unlink(missing_ok=True)
    write(task, "task.toml", task_toml("software-engineering", memory=6144))
    write(task, "instruction.md", """
# Rust workspace feature leakage

The workspace accidentally enables the serializer crate's legacy default feature through a path dependency. The binary should emit numeric JSON payloads, but currently emits string payloads.

Fix the workspace dependency configuration so default legacy features do not leak into the app. Do not change the serializer implementation or the tests.
""")
    write(task, "environment/Dockerfile", dockerfile("cargo rustc"))
    write(task, "environment/Cargo.toml", """
[workspace]
members = ["serializer", "app"]
resolver = "2"
""")
    write(task, "environment/serializer/Cargo.toml", """
[package]
name = "serializer"
version = "0.1.0"
edition = "2021"

[features]
default = ["legacy-format"]
legacy-format = []
""")
    write(task, "environment/serializer/src/lib.rs", """
pub fn encode(value: i32) -> String {
    if cfg!(feature = "legacy-format") {
        format!(r#"{{"value":"{}"}}"#, value)
    } else {
        format!(r#"{{"value":{}}}"#, value)
    }
}
""")
    write(task, "environment/app/Cargo.toml", """
[package]
name = "app"
version = "0.1.0"
edition = "2021"

[dependencies]
serializer = { path = "../serializer" }
""")
    write(task, "environment/app/src/main.rs", """
fn main() {
    println!("{}", serializer::encode(42));
}
""")
    write(task, "tests/test.sh", common_test_sh(), True)
    write(task, "tests/test_outputs.py", """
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
""")
    write(task, "reference_solution.md", """
# Reference solution

Set `serializer = { path = "../serializer", default-features = false }` in `app/Cargo.toml` so the legacy default feature does not propagate.
""")


def materialize_004() -> None:
    task = "problem_004_go_build_tags_and_cgo_split"
    blueprint = BASE / task / "environment" / "README_TASK_BLUEPRINT.md"
    blueprint.unlink(missing_ok=True)
    write(task, "task.toml", task_toml("software-engineering"))
    write(task, "instruction.md", """
# Go build tags and CGO split

The service must build in three modes: default, `edge`, and `cloud`. The `cloud` mode is expected to work in a CGO-disabled Alpine-style build, but the selected source file imports `C`.

Fix the build-tag split so all modes build with `CGO_ENABLED=0` and report the correct backend name.
""")
    write(task, "environment/Dockerfile", dockerfile("golang-go"))
    write(task, "environment/go.mod", "module example.com/dataservice\n\ngo 1.20\n")
    write(task, "environment/main.go", """
package main

import "fmt"

func main() {
    fmt.Println(storageBackend())
}
""")
    write(task, "environment/storage_default.go", """
//go:build !cloud && !edge

package main

func storageBackend() string {
    return "default"
}
""")
    write(task, "environment/storage_edge.go", """
//go:build edge

package main

func storageBackend() string {
    return "edge"
}
""")
    write(task, "environment/storage_cloud.go", """
//go:build cloud

package main

/*
#include <stdlib.h>
*/
import "C"

func storageBackend() string {
    return C.GoString(C.CString("cloud"))
}
""")
    write(task, "tests/test.sh", common_test_sh(), True)
    write(task, "tests/test_outputs.py", """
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
""")
    write(task, "reference_solution.md", """
# Reference solution

Remove the `import "C"` implementation from the `cloud` build-tag file and implement `storageBackend` in pure Go so `CGO_ENABLED=0 go build -tags cloud` works.
""")


def materialize_005() -> None:
    task = "problem_005_autotools_stale_macro_regeneration"
    blueprint = BASE / task / "environment" / "README_TASK_BLUEPRINT.md"
    blueprint.unlink(missing_ok=True)
    write(task, "task.toml", task_toml("software-engineering"))
    write(task, "instruction.md", """
# Autotools stale macro regeneration

The project simulates an Autotools-style generated build. `m4/math_flags.m4` was updated to require the math library, but the checked-in generated `Makefile` is stale and the regeneration script does not propagate the macro value.

Regenerate/fix the build metadata so `make check` links and runs the numerical smoke test.
""")
    write(task, "environment/Dockerfile", dockerfile("gcc make"))
    write(task, "environment/m4/math_flags.m4", "MATH_LIBS=-lm\n")
    write(task, "environment/bootstrap.sh", """
#!/bin/sh
set -eu
libs=""
sed "s|@MATH_LIBS@|$libs|g" Makefile.in > Makefile
""", True)
    write(task, "environment/configure", """
#!/bin/sh
set -eu
test -f Makefile || ./bootstrap.sh
echo "configured"
""", True)
    write(task, "environment/Makefile.in", """
CC=gcc
CFLAGS=-Wall -Wextra -O2
MATH_LIBS=@MATH_LIBS@

all: calc

calc: src/calc.o
\t$(CC) $(CFLAGS) -o $@ src/calc.o $(MATH_LIBS)

src/calc.o: src/calc.c
\t$(CC) $(CFLAGS) -c -o $@ $<

check: calc
\t./calc > result.txt
\ttest "$$(cat result.txt)" = "hypot=5.00"

clean:
\trm -f calc src/*.o result.txt
""")
    write(task, "environment/Makefile", """
CC=gcc
CFLAGS=-Wall -Wextra -O2
MATH_LIBS=

all: calc

calc: src/calc.o
\t$(CC) $(CFLAGS) -o $@ src/calc.o $(MATH_LIBS)

src/calc.o: src/calc.c
\t$(CC) $(CFLAGS) -c -o $@ $<

check: calc
\t./calc > result.txt
\ttest "$$(cat result.txt)" = "hypot=5.00"

clean:
\trm -f calc src/*.o result.txt
""")
    write(task, "environment/src/calc.c", """
#include <math.h>
#include <stdio.h>

int main(void) {
    printf("hypot=%.2f\\n", hypot(3.0, 4.0));
    return 0;
}
""")
    write(task, "tests/test.sh", common_test_sh(), True)
    write(task, "tests/test_outputs.py", """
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
""")
    write(task, "reference_solution.md", """
# Reference solution

Change `bootstrap.sh` so it reads `MATH_LIBS=-lm` from `m4/math_flags.m4` and substitutes that value into `Makefile.in`.
""")


def materialize_006() -> None:
    task = "problem_006_meson_cross_file_misconfiguration"
    blueprint = BASE / task / "environment" / "README_TASK_BLUEPRINT.md"
    blueprint.unlink(missing_ok=True)
    write(task, "task.toml", task_toml("software-engineering"))
    write(task, "instruction.md", """
# Meson cross-file misconfiguration

The cross file for the arm64 build points pkg-config at host library paths and omits an executable wrapper. The project includes a deterministic validator that checks the cross-file contract used by CI.

Fix `cross/arm64.ini` so it describes an aarch64 target without leaking host pkg-config paths.
""")
    write(task, "environment/Dockerfile", dockerfile(""))
    write(task, "environment/meson.build", """
project('cross-demo', 'c')
executable('probe', 'src/probe.c')
""")
    write(task, "environment/src/probe.c", """
#include <stdio.h>
int main(void) { puts("probe"); return 0; }
""")
    write(task, "environment/cross/arm64.ini", """
[binaries]
c = 'aarch64-linux-gnu-gcc'
pkgconfig = 'pkg-config'

[host_machine]
system = 'linux'
cpu_family = 'aarch64'
cpu = 'aarch64'
endian = 'little'

[properties]
pkg_config_libdir = '/usr/lib/pkgconfig'
""")
    write(task, "environment/tools/check_cross_file.py", """
#!/usr/bin/env python3
from configparser import ConfigParser
from pathlib import Path

cfg = ConfigParser()
cfg.read(Path("cross") / "arm64.ini")

assert cfg["host_machine"]["cpu_family"].strip("'\\\"") == "aarch64"
libdir = cfg["properties"]["pkg_config_libdir"].strip("'\\\"")
assert "aarch64-linux-gnu" in libdir, libdir
assert "/usr/lib/pkgconfig" != libdir, libdir
assert "exe_wrapper" in cfg["binaries"], "missing exe_wrapper for CI smoke tests"
print("cross-file-ok")
""", True)
    write(task, "tests/test.sh", common_test_sh(), True)
    write(task, "tests/test_outputs.py", """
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
""")
    write(task, "reference_solution.md", """
# Reference solution

Set `pkg_config_libdir` to an aarch64 target path such as `/usr/lib/aarch64-linux-gnu/pkgconfig` and add an `exe_wrapper`, for example `exe_wrapper = 'qemu-aarch64-static'`.
""")


def materialize_007() -> None:
    task = "problem_007_linker_version_script_regression"
    blueprint = BASE / task / "environment" / "README_TASK_BLUEPRINT.md"
    blueprint.unlink(missing_ok=True)
    write(task, "task.toml", task_toml("software-engineering"))
    write(task, "instruction.md", """
# Linker version script regression

The shared library's version script accidentally exports internal maintenance symbols. This breaks downstream bindings that require a small stable ABI surface.

Fix the linker version script/build so only `public_add` is exported from `libcalc.so`.
""")
    write(task, "environment/Dockerfile", dockerfile("gcc make binutils"))
    write(task, "environment/Makefile", """
CC=gcc
CFLAGS=-fPIC -Wall -Wextra -O2

all: libcalc.so

libcalc.so: calc.o exports.map
\t$(CC) -shared -Wl,--version-script=exports.map -o $@ calc.o

calc.o: calc.c calc.h
\t$(CC) $(CFLAGS) -c calc.c

clean:
\trm -f calc.o libcalc.so
""")
    write(task, "environment/calc.h", """
#pragma once
int public_add(int a, int b);
int internal_reset_counter(void);
""")
    write(task, "environment/calc.c", """
#include "calc.h"

static int counter = 0;

int public_add(int a, int b) {
    counter++;
    return a + b;
}

int internal_reset_counter(void) {
    counter = 0;
    return counter;
}
""")
    write(task, "environment/exports.map", """
CALC_1.0 {
    global:
        *;
    local:
};
""")
    write(task, "tests/test.sh", common_test_sh(), True)
    write(task, "tests/test_outputs.py", """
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
""")
    write(task, "reference_solution.md", """
# Reference solution

Change `exports.map` so `global:` lists only `public_add;` and `local:` contains `*;`.
""")


def materialize_008() -> None:
    task = "problem_008_cuda_optional_extension_fallback"
    blueprint = BASE / task / "environment" / "README_TASK_BLUEPRINT.md"
    blueprint.unlink(missing_ok=True)
    write(task, "task.toml", task_toml("machine-learning"))
    write(task, "instruction.md", """
# CUDA optional extension fallback

The package should install and run on CPU-only machines. Its setup script currently probes CUDA at import/build time and aborts when CUDA is unavailable, even though the CPU implementation is sufficient.

Fix packaging so `pip install .` works without CUDA and the CPU fallback remains active.
""")
    write(task, "environment/Dockerfile", dockerfile("python3-setuptools python3-wheel"))
    write(task, "environment/setup.py", """
from setuptools import setup, find_packages
import cuda_probe

cuda_probe.require_cuda()

setup(
    name="optional-kernel",
    version="0.1.0",
    packages=find_packages(),
)
""")
    write(task, "environment/cuda_probe.py", """
import os


def require_cuda():
    if not os.environ.get("CUDA_HOME"):
        raise RuntimeError("CUDA_HOME is required even for CPU fallback")
""")
    write(task, "environment/optional_kernel/__init__.py", """
from .ops import scale
""")
    write(task, "environment/optional_kernel/ops.py", """
def scale(values, factor=2):
    return [value * factor for value in values]
""")
    write(task, "tests/test.sh", common_test_sh(), True)
    write(task, "tests/test_outputs.py", """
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
""")
    write(task, "reference_solution.md", """
# Reference solution

Do not call `cuda_probe.require_cuda()` unconditionally from `setup.py`. CUDA probing should be optional or runtime-gated so CPU-only installation succeeds.
""")


def materialize_009() -> None:
    task = "problem_009_jni_header_path_portability"
    blueprint = BASE / task / "environment" / "README_TASK_BLUEPRINT.md"
    blueprint.unlink(missing_ok=True)
    write(task, "task.toml", task_toml("software-engineering", memory=6144))
    write(task, "instruction.md", """
# JNI header path portability

The JNI library Makefile hardcodes a non-existent JDK include path. Make the native build portable by deriving include directories from `JAVA_HOME` or the active `javac`.

The Java smoke test must load the native library and call `NativeAdder.add`.
""")
    write(task, "environment/Dockerfile", dockerfile("default-jdk gcc make"))
    write(task, "environment/Makefile", """
CC=gcc
JDK_INCLUDE=/opt/jdk/include
CFLAGS=-fPIC -I$(JDK_INCLUDE) -I$(JDK_INCLUDE)/linux

all: libnativeadder.so NativeAdder.class

libnativeadder.so: nativeadder.c NativeAdder.h
\t$(CC) $(CFLAGS) -shared -o $@ nativeadder.c

NativeAdder.h: NativeAdder.java
\tjavac -h . NativeAdder.java

NativeAdder.class: NativeAdder.java
\tjavac NativeAdder.java

check: all
\tjava -Djava.library.path=. NativeAdder

clean:
\trm -f *.class *.h *.so
""")
    write(task, "environment/NativeAdder.java", """
public class NativeAdder {
    static {
        System.loadLibrary("nativeadder");
    }

    public static native int add(int a, int b);

    public static void main(String[] args) {
        int value = add(19, 23);
        if (value != 42) {
            throw new RuntimeException("expected 42, got " + value);
        }
        System.out.println("jni-ok");
    }
}
""")
    write(task, "environment/nativeadder.c", """
#include "NativeAdder.h"

JNIEXPORT jint JNICALL Java_NativeAdder_add(JNIEnv *env, jclass cls, jint a, jint b) {
    (void)env;
    (void)cls;
    return a + b;
}
""")
    write(task, "tests/test.sh", common_test_sh(), True)
    write(task, "tests/test_outputs.py", """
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
""")
    write(task, "reference_solution.md", """
# Reference solution

Derive `JAVA_HOME` from the active `javac`, for example `JAVA_HOME ?= $(shell dirname $$(dirname $$(readlink -f $$(which javac))))`, then use `$(JAVA_HOME)/include`.
""")


def materialize_010() -> None:
    task = "problem_010_incremental_build_cache_poisoning"
    blueprint = BASE / task / "environment" / "README_TASK_BLUEPRINT.md"
    blueprint.unlink(missing_ok=True)
    write(task, "task.toml", task_toml("software-engineering"))
    write(task, "instruction.md", """
# Incremental build cache poisoning

The first build succeeds, but incremental builds reuse a stale generated header after `schema.txt` changes. Fix the Makefile dependency graph so generated headers are rebuilt when their schema input changes.

Do not modify the verifier or hardcode schema values in the C source.
""")
    write(task, "environment/Dockerfile", dockerfile("gcc make"))
    write(task, "environment/Makefile", """
CC=gcc
CFLAGS=-Wall -Wextra -O2

all: app

generated.h: tools/gen_header.py
\tpython3 tools/gen_header.py schema.txt generated.h

app.o: app.c generated.h
\t$(CC) $(CFLAGS) -c app.c

app: app.o
\t$(CC) $(CFLAGS) -o app app.o

clean:
\trm -f app app.o generated.h
""")
    write(task, "environment/schema.txt", "SCHEMA_VERSION=v1\n")
    write(task, "environment/tools/gen_header.py", """
#!/usr/bin/env python3
from pathlib import Path
import sys

schema = Path(sys.argv[1]).read_text().strip().split("=", 1)[1]
Path(sys.argv[2]).write_text(f'#define SCHEMA_VERSION "{schema}"\\n')
""", True)
    write(task, "environment/app.c", """
#include "generated.h"
#include <stdio.h>

int main(void) {
    printf("%s\\n", SCHEMA_VERSION);
    return 0;
}
""")
    write(task, "tests/test.sh", common_test_sh(), True)
    write(task, "tests/test_outputs.py", """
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
    (work / "schema.txt").write_text("SCHEMA_VERSION=v2\\n")
    subprocess.run(["make"], cwd=work, check=True)
    assert run_app(work) == "v2"
    makefile = (work / "Makefile").read_text()
    assert "generated.h: tools/gen_header.py schema.txt" in makefile
""")
    write(task, "reference_solution.md", """
# Reference solution

Add `schema.txt` as a prerequisite of `generated.h`, so the generator reruns when the schema input changes.
""")


def main() -> None:
    for fn in [
        materialize_001,
        materialize_002,
        materialize_003,
        materialize_004,
        materialize_005,
        materialize_006,
        materialize_007,
        materialize_008,
        materialize_009,
        materialize_010,
    ]:
        fn()
    print("materialized real task files for problem_001 through problem_010")


if __name__ == "__main__":
    main()
