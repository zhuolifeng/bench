# Rust workspace feature leakage

The workspace accidentally enables the serializer crate's legacy default feature through a path dependency. The binary should emit numeric JSON payloads, but currently emits string payloads.

Fix the workspace dependency configuration so default legacy features do not leak into the app. Do not change the serializer implementation or the tests.
