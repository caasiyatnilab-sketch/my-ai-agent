import pytest
from pathlib import Path
from my_ai_agent.tools import WorkspaceReader

def test_workspace_reader_truncation_notice(tmp_path):
    workspace = tmp_path
    reader = WorkspaceReader(workspace)
    large_file = workspace / "large_file.txt"
    large_file.write_text("A" * 100, encoding="utf-8")

    max_chars = 10
    result = reader.run("large_file.txt", max_chars=max_chars)

    assert result.ok is True
    assert len(result.output) > max_chars
    assert f"[... content truncated to {max_chars} characters ...]" in result.output
    assert result.output.startswith("A" * 10)

def test_workspace_reader_binary_file_error(tmp_path):
    workspace = tmp_path
    reader = WorkspaceReader(workspace)
    binary_file = workspace / "binary_file.bin"
    binary_file.write_bytes(b"\xff\xfe\xfd\x00")

    result = reader.run("binary_file.bin")

    assert result.ok is False
    assert "not a valid UTF-8 text file" in result.output
