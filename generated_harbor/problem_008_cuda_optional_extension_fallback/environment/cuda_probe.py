import os


def require_cuda():
    if not os.environ.get("CUDA_HOME"):
        raise RuntimeError("CUDA_HOME is required even for CPU fallback")
