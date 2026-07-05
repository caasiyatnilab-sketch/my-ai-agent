from pathlib import Path

from my_ai_agent.tools import WorkspaceReader


def test_workspace_reader_binary_file(tmp_path: Path):
    binary_file = tmp_path / "binary.bin"
    binary_file.write_bytes(b"\x80\x81\x82")
    reader = WorkspaceReader(tmp_path)
    result = reader.run("binary.bin")
    assert result.ok is False
    assert "Cannot read binary file" in result.output


def test_workspace_reader_truncation(tmp_path: Path):
    large_file = tmp_path / "large.txt"
    large_file.write_text("A" * 100, encoding="utf-8")
    reader = WorkspaceReader(tmp_path)
    # Test with small max_chars to trigger truncation
    result = reader.run("large.txt", max_chars=10)
    assert result.ok is True
    assert "truncated" in result.output
    assert len(result.output) > 10
    assert result.output.startswith("A" * 10)
