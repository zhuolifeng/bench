# Autotools stale macro regeneration

The project simulates an Autotools-style generated build. `m4/math_flags.m4` was updated to require the math library, but the checked-in generated `Makefile` is stale and the regeneration script does not propagate the macro value.

Regenerate/fix the build metadata so `make check` links and runs the numerical smoke test.
