from pathlib import Path
from my_ai_agent.tools import WorkspaceReader

def test_workspace_reader_binary_file_error(tmp_path: Path):
    reader = WorkspaceReader(tmp_path)
    binary_file = tmp_path / "binary.bin"
    binary_file.write_bytes(b"\xff\xfe\xfd")

    result = reader.run("binary.bin")

    assert result.ok is False
    # Current (bad) behavior: it returns "Path is outside the configured workspace"
    # because UnicodeDecodeError is a subclass of ValueError in some contexts,
    # or more likely, it's just being caught by the broad 'except ValueError'.
    # Actually UnicodeDecodeError is a subclass of ValueError.
    assert "not valid UTF-8" in result.output or "binary" in result.output

def test_workspace_reader_truncation_notice(tmp_path: Path):
    reader = WorkspaceReader(tmp_path)
    large_file = tmp_path / "large.txt"
    content = "A" * 100
    large_file.write_text(content, encoding="utf-8")

    # Run with small max_chars to force truncation
    result = reader.run("large.txt", max_chars=10)

    assert result.ok is True
    assert len(result.output) > 10
    assert "[... content truncated" in result.output
