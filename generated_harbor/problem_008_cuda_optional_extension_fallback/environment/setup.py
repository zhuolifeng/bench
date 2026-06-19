from setuptools import setup, find_packages
import cuda_probe

cuda_probe.require_cuda()

setup(
    name="optional-kernel",
    version="0.1.0",
    packages=find_packages(),
)
