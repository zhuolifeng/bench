#!/usr/bin/env python3
from configparser import ConfigParser
from pathlib import Path

cfg = ConfigParser()
cfg.read(Path("cross") / "arm64.ini")

assert cfg["host_machine"]["cpu_family"].strip("'\"") == "aarch64"
libdir = cfg["properties"]["pkg_config_libdir"].strip("'\"")
assert "aarch64-linux-gnu" in libdir, libdir
assert "/usr/lib/pkgconfig" != libdir, libdir
assert "exe_wrapper" in cfg["binaries"], "missing exe_wrapper for CI smoke tests"
print("cross-file-ok")
