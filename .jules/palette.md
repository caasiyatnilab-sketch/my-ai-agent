## 2025-05-15 - Explicit Error Separation for Tool Feedback
**Learning:** Isolate path validation from file-reading logic when using broad exception catching like `except ValueError`. Specialized errors like `UnicodeDecodeError` (which is a subclass of `ValueError`) can be unintentionally swallowed, leading to misleading error messages (e.g., "Path outside workspace" instead of "Binary file").
**Action:** Always catch specific, expected exceptions first and provide targeted feedback to help users diagnose the actual issue.
