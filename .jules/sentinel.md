## 2026-07-04 - Resource Exhaustion Protection in Tools
**Vulnerability:** Denial of Service (DoS) and Out-of-Memory (OOM) risks in `Calculator` and `WorkspaceReader` tools.
**Learning:** Python's `ast.eval` or even a manual tree walker can be vulnerable to resource exhaustion if it allows unbounded power operations or large multiplications. Similarly, reading files into memory before truncation can lead to OOM on large files.
**Prevention:** Implement explicit resource limits (exponents, result magnitudes, bit-lengths) in mathematical evaluators and use `file.read(limit)` instead of `file.read_text()` for large file handling.
