# Reference solution

Remove the public `CORE_LEGACY_ABI=1` compile definition from the `core` CMake target, or replace it with the modern default so both `core` and `adapter` use `v2` payloads.
