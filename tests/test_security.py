import pytest
from pathlib import Path
from my_ai_agent.tools import Calculator, WorkspaceReader

def test_calculator_dos_protection():
    calc = Calculator()
    # 10**10**10 should be rejected or handled without hanging
    result = calc.run("10**10**10")
    assert result.ok is False
    assert "too large" in result.output.lower() or "limit" in result.output.lower()

def test_workspace_reader_binary_file_error_message(tmp_path):
    binary_file = tmp_path / "binary.bin"
    with open(binary_file, "wb") as f:
        f.write(b"\xff\xfe\xfd")

    reader = WorkspaceReader(tmp_path)
    result = reader.run("binary.bin")

    # Current behavior returns "Path is outside the configured workspace" (WRONG)
    # Desired behavior should mention it's not a text file or could not be read
    assert result.ok is False
    assert "outside" not in result.output.lower()

def test_workspace_reader_large_file_oom(tmp_path):
    large_file = tmp_path / "large.txt"
    content = "a" * 1_000_000
    large_file.write_text(content, encoding="utf-8")

    reader = WorkspaceReader(tmp_path)
    # Should only read max_chars
    result = reader.run("large.txt", max_chars=100)

    assert result.ok is True
    assert len(result.output) == 100
