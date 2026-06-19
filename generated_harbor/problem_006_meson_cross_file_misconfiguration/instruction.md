# Meson cross-file misconfiguration

The cross file for the arm64 build points pkg-config at host library paths and omits an executable wrapper. The project includes a deterministic validator that checks the cross-file contract used by CI.

Fix `cross/arm64.ini` so it describes an aarch64 target without leaking host pkg-config paths.
