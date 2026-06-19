# Bazel external repository pin drift

The project uses a small hermetic build driver that mimics a sandboxed Bazel protobuf generation path. The sandboxed build fails because the external rule pin in `deps.lock` selects an older generator contract.

Fix the external pin/configuration so the sandboxed build and tests pass. Do not edit generated files directly; they must be reproducible from the source schema.
