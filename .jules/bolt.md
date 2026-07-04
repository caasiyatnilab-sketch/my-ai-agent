## 2024-05-15 - Optimized JsonlMemory Loading and Serialization

**Learning:** Reading large JSONL history files using `splitlines()` on the entire file content causes linear performance degradation (O(n)) as the history grows. Backward seeking with chunked reads allows for constant-time (O(1)) loading of the last N messages regardless of file size. Additionally, for simple dataclasses, using `message.__dict__` instead of `asdict(message)` provides a ~30x speedup in serialization.

**Action:** Always prefer backward seeking for tail-reading large files. Use `__dict__` for performance-critical serialization of simple dataclasses where deep conversion is not required.
