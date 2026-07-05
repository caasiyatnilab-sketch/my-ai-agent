## 2025-05-15 - Resource Exhaustion in Agent Tools
**Vulnerability:** The `Calculator` tool was susceptible to CPU/memory exhaustion (DoS) via extreme power operations and large multiplications. The `WorkspaceReader` was susceptible to OOM by reading entire files into memory regardless of size.
**Learning:** Python's `int_max_str_digits` limit (CVE-2020-10735) only prevents large integer-to-string conversions during output/parsing but doesn't stop the CPU-intensive calculation itself. Explicit checks on exponent magnitude and combined operand bit-lengths are necessary.
**Prevention:** Always enforce strict resource limits (bit-length, magnitude, timeout) on tools that perform arbitrary computation or I/O. Use `file.read(limit)` instead of `read_text()` for untrusted file access.
