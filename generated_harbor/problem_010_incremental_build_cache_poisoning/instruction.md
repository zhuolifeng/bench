# Incremental build cache poisoning

The first build succeeds, but incremental builds reuse a stale generated header after `schema.txt` changes. Fix the Makefile dependency graph so generated headers are rebuilt when their schema input changes.

Do not modify the verifier or hardcode schema values in the C source.
