from pathlib import Path

from my_ai_agent.tools import WorkspaceReader


def test_workspace_reader_truncation(tmp_path: Path) -> None:
    large_file = tmp_path / "large.txt"
    large_file.write_text("A" * 100, encoding="utf-8")
    reader = WorkspaceReader(tmp_path)

    max_chars = 10
    result = reader.run("large.txt", max_chars=max_chars)

    assert result.ok is True
    assert len(result.output) > max_chars
    assert f"truncated to {max_chars} characters" in result.output
    assert result.output.startswith("A" * max_chars)


def test_workspace_reader_binary_file(tmp_path: Path) -> None:
    binary_file = tmp_path / "binary.bin"
    with open(binary_file, "wb") as f:
        f.write(b"\xff\xfe\xfd")
    reader = WorkspaceReader(tmp_path)

    result = reader.run("binary.bin")

    assert result.ok is False
    assert "not valid UTF-8" in result.output


def test_workspace_reader_traversal_remains_blocked(tmp_path: Path) -> None:
    reader = WorkspaceReader(tmp_path)
    result = reader.run("../outside.txt")

    assert result.ok is False
    assert "outside" in result.output
