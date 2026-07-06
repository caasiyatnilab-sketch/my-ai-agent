# Palette's UX Journal

## 2025-07-06 - Explicit Truncation and Binary Detection in WorkspaceReader
**Learning:** In terminal-based or agent-driven interfaces, providing explicit feedback when content is truncated (rather than silent clipping) and specific errors for non-supported file types (binary vs. out-of-bounds) significantly improves predictability and trust.
**Action:** Always check if content exceeds limits before returning, and add a visible notice if it does. Isolate path validation from file-reading logic to avoid generic "path outside workspace" errors swallowing "invalid file format" errors.
