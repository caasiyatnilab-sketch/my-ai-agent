# Palette's Journal - UX & Accessibility Learnings

## 2025-05-15 - Improving WorkspaceReader Feedback
**Learning:** Broad exception catching (like `except ValueError`) in Python can swallow specific errors like `UnicodeDecodeError`, leading to misleading UX (e.g., reporting a binary file as "outside workspace").
**Action:** Always handle specialized exceptions separately from broad ones to provide accurate feedback.
