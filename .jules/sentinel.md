## 2025-05-15 - Resource exhaustion in Calculator and WorkspaceReader
**Vulnerability:** The Calculator was susceptible to computational DoS through extremely large integer operations (especially exponents), and WorkspaceReader could cause OOM by reading large files entirely into memory even if only a small prefix was requested.
**Learning:** Even "safe" AST-based evaluation needs resource limits on the resulting values and operations. `bit_length()` is a useful metric for integer size limits.
**Prevention:** Implement explicit limits on exponents and result bit-lengths in mathematical evaluators. Use bounded reads (e.g., `file.read(limit)`) instead of `read_text()` for file operations that only need a subset of the data.

## 2025-05-15 - Memory exhaustion in JSONL memory loading
**Vulnerability:** `JsonlMemory.load` used `read_text().splitlines()`, which reads the entire conversation history into memory. This is a DoS vector if the history file grows very large.
**Learning:** Standard library `read_text()` is unsafe for potentially large files. Binary backward seeking is a much more efficient and safer way to read the "tail" of a file.
**Prevention:** Use a chunked, backward-seeking approach to read the end of log or history files when only the latest entries are needed.
