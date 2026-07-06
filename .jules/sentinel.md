# Sentinel Security Journal

This journal tracks critical security learnings for the AI agent project.

## 2025-05-15 - Initial Audit
**Vulnerability:** Resource exhaustion in `Calculator` and `WorkspaceReader` tools.
**Learning:** Tools that perform arbitrary math or file I/O must have strict limits to prevent DoS/OOM. `ast.parse` is safe but `operator.pow` and `read_text()` are not.
**Prevention:** Implement depth/magnitude limits for math and streaming/chunked reads for files.
