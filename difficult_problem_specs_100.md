# 100 Difficult Terminal-Bench 2 Problem Specs

Goal: create high-difficulty terminal tasks where a strong teacher model should solve roughly 70-85% pass@1, while Qwen3.6-27B should solve roughly 35-55% pass@1 before training. Each task should become a Harbor directory with `task.toml`, `instruction.md`, `environment/Dockerfile`, and `tests/`.

## Build Systems And Compilers

001. CMake transitive ABI mismatch - A C++ service links two versions of a shared library through different subprojects. Fix target visibility and ABI flags. Verifier builds, runs unit tests, and checks `ldd` output.
002. Bazel external repository pin drift - A generated protobuf target fails only under sandboxed builds because a transitive rule version changed. Verifier runs `bazel test //...` with sandboxing.
003. Rust workspace feature leakage - One crate accidentally enables a default feature that changes serialization format. Fix workspace features without editing tests. Verifier runs `cargo test --workspace --all-features=false`.
004. Go build tags and CGO split - Linux builds pass, but Alpine builds fail because CGO and build tags select the wrong file. Verifier builds in two Docker stages and runs both binaries.
005. Autotools stale macro regeneration - `configure` succeeds locally but generated Makefiles omit a required library. Regenerate and patch macros correctly. Verifier runs `autoreconf`, `make check`, and an integration binary.
006. Meson cross-file misconfiguration - Cross-compilation for arm64 uses host pkg-config paths. Fix cross file and dependency lookup. Verifier checks compiled ELF architecture and runs emulated smoke tests.
007. Linker version script regression - A C library exports too many symbols and breaks Python bindings. Fix version script and build flags. Verifier checks `nm -D` and imports the binding.
008. CUDA optional extension fallback - Python package should use CPU fallback when CUDA is unavailable, but setup imports CUDA at build time. Verifier installs wheel in CPU-only container and runs tests.
009. JNI header path portability - Java native extension builds on Debian but fails on Ubuntu due to hardcoded JDK path. Verifier builds with two JDK images.
010. Incremental build cache poisoning - A Makefile reuses stale generated headers after schema changes. Fix dependencies. Verifier performs clean build, mutation build, and output comparison.

## Distributed Services And DevOps

011. Postgres logical replication slot leak - A service never advances replication acknowledgments after reconnect. Fix client state handling. Verifier runs producer, restarts consumer, and checks no duplicate rows.
012. Kafka schema registry evolution - Avro consumer rejects backward-compatible messages because namespace resolution is wrong. Verifier sends old and new schema events and checks normalized output.
013. Redis cluster hash slot routing - Client hashes keys with braces incorrectly, causing multi-key commands to fail. Verifier runs a three-node cluster and checks atomic updates.
014. Nginx upstream retry storm - Misconfigured retry policy hides 500s and overloads a failing backend. Fix route policy and health checks. Verifier inspects access logs and response codes.
015. Docker Compose startup race - API starts before migrations and caches a failed connection forever. Fix health checks and retry logic. Verifier starts stack from scratch and calls endpoints.
016. Kubernetes projected secret rotation - App reads a secret once and ignores mounted file updates. Fix reload behavior. Verifier updates the secret file and checks live requests.
017. Systemd watchdog false positive - Service sends watchdog notifications before readiness. Fix readiness ordering. Verifier runs under systemd-in-container and checks state transitions.
018. Envoy mTLS SAN mismatch - Sidecar rejects valid service certs because SAN matching uses DNS instead of URI. Verifier starts client/server and checks TLS handshake logs.
019. RabbitMQ dead-letter loop - Failed messages are endlessly requeued instead of routed to DLQ after max attempts. Verifier publishes poison messages and checks queue depths.
020. Consul service discovery stale cache - Client never invalidates cached endpoints after leader failover. Verifier kills one backend and checks recovery without restart.

## Data Engineering

021. Spark partition pruning regression - Query scans all partitions because date strings are cast late. Fix query and metadata handling. Verifier checks output and physical plan.
022. Airflow backfill idempotency - DAG reruns duplicate downstream records when backfilled. Fix task boundaries and natural keys. Verifier runs two DAG intervals twice and checks row counts.
023. dbt incremental merge bug - Incremental model drops late-arriving updates with equal timestamps. Fix merge key and ordering. Verifier runs seed, incremental update, and SQL assertions.
024. Parquet schema merge trap - Reader silently converts decimals to floats when files have mixed schema metadata. Verifier checks exact decimal sums and schema types.
025. Flink watermark lateness - Windowed aggregation loses events arriving within allowed lateness due to event-time parsing bug. Verifier replays event log and checks final windows.
026. DuckDB nested JSON flattening - A transformation duplicates rows when optional arrays are empty. Fix flatten logic. Verifier compares result table to golden CSV.
027. BigQuery repeated field migration - SQL migration changes array order and breaks downstream consumers. Verifier runs local SQL emulator or DuckDB equivalent and checks deterministic JSON.
028. Pandas timezone normalization - Daily metrics are off around DST due to naive timestamps. Verifier checks boundary days in multiple time zones.
029. Iceberg snapshot cleanup safety - Cleanup script deletes active manifests after branch rollback. Verifier simulates snapshots and checks retained files.
030. Kafka exactly-once sink recovery - Sink writes duplicate files after task restart because transaction IDs are unstable. Verifier injects failure and compares output manifests.

## Machine Learning And MLOps

031. Tokenizer special-token drift - Fine-tuning script loads base tokenizer and corrupts label alignment. Fix tokenizer loading and config. Verifier checks encoded labels and a tiny training step.
032. PyTorch checkpoint partial restore - Model loads without error but misses adapter weights due to prefix mismatch. Verifier checks parameter hashes and inference output.
033. ONNX dynamic axes bug - Exported model works for batch size 1 but fails for longer sequences. Verifier exports and runs ONNX Runtime on three shapes.
034. CUDA OOM gradient accumulation - Training ignores accumulation when loss scaling is enabled. Fix loop semantics. Verifier checks peak memory and final weight delta.
035. Hugging Face dataset cache collision - Preprocessing cache is reused across incompatible configs. Verifier runs two configs and checks cache fingerprints.
036. Triton ensemble config mismatch - Preprocessor output tensor name differs from model input. Verifier starts Triton and sends inference requests.
037. MLflow artifact path portability - Model registry stores absolute local paths, breaking reload in container. Verifier trains, registers, reloads in clean directory.
038. LoRA merge precision loss - Adapter merge casts base weights to fp32 and exceeds memory. Fix dtype handling. Verifier checks dtype and small inference equality.
039. DataLoader nondeterministic sharding - Distributed workers repeat samples after resume. Verifier runs two-worker epoch before and after checkpoint.
040. TorchScript control-flow export - Model tracing drops dynamic branch for rare input. Fix with scripting or refactor. Verifier compares eager and exported outputs.

## Web And API Engineering

041. FastAPI dependency override leak - Tests pass individually but fail together because dependency overrides persist. Fix lifecycle cleanup. Verifier runs randomized test order.
042. Django migration squashing conflict - Squashed migration misses a data migration dependency. Verifier migrates from zero and from previous release snapshot.
043. Rails ActiveRecord N+1 hidden timeout - Endpoint passes small tests but times out on realistic fixtures. Fix eager loading. Verifier checks query count and response JSON.
044. Node ESM/CJS package boundary - Package works in ts-node but fails after build due to conditional exports. Verifier runs unit tests and installed-package smoke test.
045. GraphQL resolver authorization hole - Nested resolver bypasses tenant filter. Fix context propagation. Verifier sends cross-tenant queries and expects denial.
046. WebSocket reconnection replay - Client resends acknowledged messages after reconnect. Fix ack tracking. Verifier simulates disconnect and checks server log.
047. OpenAPI generated client drift - API changed nullable field semantics and generated client crashes. Fix schema or client wrapper. Verifier regenerates client and runs contract tests.
048. OAuth callback state validation - App validates state before URL decoding, rejecting valid callbacks with special chars. Verifier runs callback cases and invalid attack cases.
049. Celery chord failure handling - Partial failures leave workflow stuck without callback. Fix error callback and result cleanup. Verifier runs mixed success/failure tasks.
050. TypeScript strict mode migration - Enabling `strictNullChecks` reveals real runtime null bug in config loader. Verifier runs `tsc --noEmit` and integration tests.

## Systems, Networking, And Storage

051. iptables NAT rule ordering - Container egress works until VPN interface appears. Fix rule ordering and interface match. Verifier creates veth pairs and checks routing.
052. WireGuard split tunnel DNS leak - DNS queries bypass tunnel due to resolv.conf update order. Verifier inspects routes and runs DNS query capture.
053. ZFS snapshot replication resume - Interrupted send resumes from wrong snapshot token. Fix script state handling. Verifier simulates interruption and verifies datasets.
054. NFS stale file handle recovery - File watcher crashes after server restart. Fix reopen logic. Verifier restarts NFS service and checks processed files.
055. FUSE filesystem inode instability - Readdir returns changing inode numbers, breaking `rsync`. Verifier mounts filesystem and runs rsync consistency tests.
056. SQLite WAL backup corruption - Backup script copies DB without WAL checkpoint. Fix online backup method. Verifier restores backup and runs integrity check.
057. TCP proxy half-close bug - Proxy drops response body when upstream half-closes. Verifier sends crafted socket sequence and checks bytes.
058. IPv6 dual-stack bind regression - Service binds IPv4 only in container, failing IPv6 health checks. Verifier checks both `curl -4` and `curl -6`.
059. S3 multipart resume ETag mismatch - Downloader resumes parts but validates composite ETag incorrectly. Verifier uses local S3 mock and corrupts one part.
060. Logrotate copytruncate loss - High-volume writer loses lines during rotation. Fix rotation strategy or reopen signal. Verifier writes numbered logs and checks continuity.

## Security, Compliance, And Forensics

061. Audit log timeline reconstruction - Multiple rotated logs use mixed time zones and missing sequence numbers. Produce a normalized incident timeline. Verifier checks ordered JSON.
062. TLS certificate chain repair - Server presents leaf and root but misses intermediate. Fix chain bundle and reload. Verifier runs `openssl s_client` and HTTP request.
063. JWT key rotation compatibility - Service rejects tokens signed by previous key during grace period. Fix JWKS cache and key selection. Verifier validates old/new tokens.
064. Secret scanning false negative - Scanner ignores multiline private keys in YAML blocks. Fix parser. Verifier scans fixtures and checks exact findings.
065. SAML metadata clock skew - SP rejects valid assertions near boundary due to local timezone parsing. Verifier runs fixed-time tests.
066. Container image SBOM mismatch - Generated SBOM omits packages installed in later layer. Fix generation stage. Verifier compares package manager list to SBOM.
067. File permission hardening regression - Setup script grants group write on private key directory. Verifier checks mode bits and service startup.
068. Apache log anomaly triage - Identify compromised endpoint from mixed access and error logs, then write structured report. Verifier validates report fields and evidence IDs.
069. Backup encryption rotation - Restore fails for archives encrypted with previous key version. Fix key lookup. Verifier restores old and new archives.
070. Policy-as-code exception scope - OPA policy allows exception globally instead of one namespace. Verifier runs allowed and denied manifests.

## Scientific And Numerical Computing

071. NumPy memory layout bug - C extension assumes C-contiguous arrays and corrupts Fortran-order inputs. Verifier runs shape/layout cases under valgrind or assertions.
072. R package namespace masking - Analysis script calls wrong `filter` after dependency update. Fix explicit namespace usage. Verifier checks output CSV and session info.
073. Bioinformatics FASTQ pairing - Pipeline drops reads when filenames contain lane suffixes. Verifier processes sample directory and checks paired counts.
074. RDKit stereochemistry preservation - Conversion script strips stereochemistry on round trip. Verifier checks canonical SMILES with stereochemistry.
075. NetCDF coordinate alignment - Climate aggregation averages mismatched lat/lon grids. Verifier checks coordinates and aggregate values.
076. BLAS thread oversubscription - Benchmark is slower because nested multiprocessing and BLAS threads conflict. Verifier checks runtime threshold and env settings.
077. GROMACS checkpoint continuation - Restart changes random seed and breaks reproducibility. Verifier compares energy summaries within tolerance.
078. Jupyter nbconvert hidden state - Notebook passes interactively but fails from clean execution. Fix cell ordering and imports. Verifier runs `nbconvert --execute`.
079. MATLAB/Octave path precedence - Script loads stale helper from parent directory. Fix path setup. Verifier runs in clean and nested working dirs.
080. Geospatial CRS mixup - Buffer distances computed in degrees instead of meters. Verifier checks projected area against expected bounds.

## Algorithmic And Formal Tasks

081. Z3 optimization model ambiguity - Solver returns valid but non-minimal model due to missing objective priority. Verifier checks proof of optimal score.
082. Coq proof after API change - Library lemma name changed and proof script uses brittle tactics. Fix proof robustly. Verifier runs `coqc`.
083. TLA+ invariant strengthening - Model passes safety but liveness counterexample remains. Fix spec and invariant. Verifier runs TLC with config.
084. SAT solver DIMACS parser edge cases - Parser mishandles comments after clauses. Verifier runs generated DIMACS cases and expected assignments.
085. Graph algorithm memory blowup - Shortest-path implementation stores all paths instead of parents. Verifier runs large graph within memory limit.
086. Dynamic programming off-by-one - Matrix-chain solver returns correct cost but invalid parenthesization. Verifier checks both cost and reconstruction.
087. Incremental topological sort - Scheduler fails when edge deletion removes a cycle. Verifier mutates graph and checks order validity.
088. Constraint programming timeout - Model uses weak constraints and times out on medium instances. Improve formulation. Verifier checks optimal result under time limit.
089. SMT floating-point precision - Real arithmetic model gives wrong answer for IEEE edge cases. Verifier checks NaN, signed zero, and overflow behavior.
090. Parser generator conflict resolution - Grammar accepts invalid nested expressions due to precedence rule. Verifier runs positive and negative fixtures.

## Observability And Reliability

091. Prometheus cardinality explosion - Metrics include user IDs as labels and overload query. Fix instrumentation. Verifier checks scraped label sets.
092. OpenTelemetry trace context loss - Async worker starts new traces instead of continuing parent context. Verifier inspects exported spans.
093. Alert deduplication bug - Alertmanager grouping key includes volatile annotation. Fix rules. Verifier replays alerts and checks notification count.
094. Structured logging regression - JSON logs become invalid when exception messages contain newlines. Verifier parses every log line as JSON.
095. SLO burn-rate query mistake - PromQL query divides counters with mismatched labels. Verifier evaluates query on fixture TSDB data.
096. Health check false readiness - App reports ready before background index build completes. Verifier polls readiness and sends early requests.
097. Retry budget enforcement - Client retries indefinitely on 429 despite budget settings. Verifier mocks server and counts attempts.
098. Circuit breaker state persistence - Breaker remains open after process restart because state file is stale. Verifier simulates restart and recovery.
099. Chaos test cleanup leak - Fault injection script leaves tc netem rules after failure. Verifier interrupts script and checks network state restored.
100. Log sampling correctness - Error logs are sampled like info logs, hiding rare failures. Verifier generates mixed logs and checks sampling policy.

## Acceptance Criteria For Generated Tasks

- Broken initial state fails verifier.
- Reference solution passes verifier three consecutive times.
- The task requires at least five meaningful terminal actions.
- The verifier checks final behavior or artifacts, not implementation trivia.
- The task has no hidden dependency on network, wall-clock time, machine-specific paths, or nondeterministic random seeds.
- DeepSeek teacher target: 70-85% pass@1 after initial generation cleanup.
- Qwen3.6-27B baseline target: 35-55% pass@1.
