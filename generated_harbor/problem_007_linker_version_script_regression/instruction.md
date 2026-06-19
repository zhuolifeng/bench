# Linker version script regression

The shared library's version script accidentally exports internal maintenance symbols. This breaks downstream bindings that require a small stable ABI surface.

Fix the linker version script/build so only `public_add` is exported from `libcalc.so`.
