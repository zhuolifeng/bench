FROM ubuntu:22.04

ENV DEBIAN_FRONTEND=noninteractive
RUN apt-get update && apt-get install -y --no-install-recommends \
    bash \
    ca-certificates \
    coreutils \
    python3 \
    python3-pip \
    pytest \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /workspace
COPY README_TASK_BLUEPRINT.md /workspace/README_TASK_BLUEPRINT.md

# This skeleton is intentionally not a completed benchmark task yet.
# Materialize source files, broken behavior, and a real verifier before use.
