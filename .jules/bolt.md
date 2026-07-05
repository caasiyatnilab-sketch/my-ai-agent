## 2025-05-22 - Optimize JSONL Memory Loading with Backward Seeking
**Learning:** For append-only log files like JSONL conversation histories, reading the entire file to extract only the most recent entries becomes a significant O(n) bottleneck as the file grows. Implementing a binary backward-seeking read reduced load times by over 600x (0.2s to 0.0003s) for a 50,000-line file.
**Action:** Always consider backward seeking or indexed access for "recent-N" data patterns in flat files.
