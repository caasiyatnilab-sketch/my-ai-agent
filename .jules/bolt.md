## 2024-05-20 - Binary Backward Seeking Performance
**Learning:** Using binary backward seeking to read the tail of a file provides O(1) time complexity relative to file size, which is critical for log or history files that grow indefinitely. Reading the entire file only to slice the last few lines is a common but severe O(n) bottleneck.
**Action:** Always prefer `file.seek(0, 2)` and chunked backward reads when only the end of a file is needed.

## 2024-05-20 - Dataclass Serialization Overhead
**Learning:** `dataclasses.asdict()` is convenient but ~30% to 2x slower than `obj.__dict__` for simple dataclasses during JSON serialization. In hot paths (like appending to memory), this overhead adds up.
**Action:** Use `__dict__` for simple dataclass serialization when performance is a priority.
