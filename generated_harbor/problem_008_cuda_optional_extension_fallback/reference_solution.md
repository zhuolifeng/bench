# Reference solution

Do not call `cuda_probe.require_cuda()` unconditionally from `setup.py`. CUDA probing should be optional or runtime-gated so CPU-only installation succeeds.
