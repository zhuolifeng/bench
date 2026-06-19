# CMake transitive ABI mismatch

The C++ service builds, but its runtime output shows that `core` was compiled with the legacy string ABI contract while `adapter` expects the modern contract. Diagnose the CMake target configuration and fix the build so the app and ABI probe agree on the modern `v2` format.

Do not rewrite the verifier or hardcode the final output in `app/main.cpp`. The intended fix is in the build/library configuration.
