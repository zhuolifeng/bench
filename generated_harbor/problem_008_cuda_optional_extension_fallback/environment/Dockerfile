FROM ubuntu:22.04

ENV DEBIAN_FRONTEND=noninteractive
RUN apt-get update && apt-get install -y --no-install-recommends \
    bash ca-certificates coreutils python3 python3-pip pytest python3-setuptools python3-wheel \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /workspace
COPY . /workspace
