# Palette's Journal - Critical Learnings Only

## 2025-05-22 - Distinguishing Path Traversal from Content Errors
**Learning:** In Python, catching a broad exception like `ValueError` when validating paths (e.g., with `relative_to`) can accidentally swallow other `ValueError` subclasses like `UnicodeDecodeError`. This leads to misleading error messages (e.g., "Path is outside workspace" for a binary file).
**Action:** Isolate path validation logic from file reading logic and catch `UnicodeDecodeError` specifically to provide accurate user feedback.

## 2025-05-22 - Explicit Truncation Feedback
**Learning:** Silent truncation in CLI tools can confuse users who expect to see the full content of a file. Providing a visual indicator of truncation helps set correct expectations and prevents data misinterpretation.
**Action:** Always include a clearly formatted truncation notice (e.g., `[... content truncated ...]`) when output length is limited by the system.
