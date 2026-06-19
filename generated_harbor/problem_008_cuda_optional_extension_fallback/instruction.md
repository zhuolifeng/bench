# CUDA optional extension fallback

The package should install and run on CPU-only machines. Its setup script currently probes CUDA at import/build time and aborts when CUDA is unavailable, even though the CPU implementation is sufficient.

Fix packaging so `pip install .` works without CUDA and the CPU fallback remains active.
