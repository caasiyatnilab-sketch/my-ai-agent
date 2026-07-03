# Bolt's Journal - Critical Learnings

## 2026-07-03 - Optimize JSONL memory loading and serialization
**Learning:** Loading conversation history by reading the entire JSONL file and splitting lines is O(N) where N is the file size. For long-running agents, this becomes a major bottleneck and memory risk. Implementing backward seeking with buffered chunks reduces this to O(limit), providing a ~170x speedup (0.024s to 0.00014s for 100k lines) and constant memory usage. Additionally, using `message.__dict__` for simple dataclasses is ~40% faster than `asdict(message)` during serialization.
**Action:** Use backward-seeking for any "tail" style file reads (logs, history) and prefer `__dict__` over `asdict()` for performance-critical serialization of simple dataclasses.
