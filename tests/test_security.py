import pytest
from pathlib import Path
from my_ai_agent.tools import Calculator, WorkspaceReader

def test_calculator_dos_protection_exponent():
    calc = Calculator()
    # Large exponent should be caught
    result = calc.run("10**1001")
    assert not result.ok
    assert "Exponent 1001 exceeds safety limit of 1000" in result.output

def test_calculator_dos_protection_magnitude():
    calc = Calculator()
    # Result exceeding 1e100 should be caught
    # 10**100 is 1e100, so 10**101 should fail
    result = calc.run("10**101")
    assert not result.ok
    assert "Result exceeds magnitude safety limit (1e100)" in result.output

def test_calculator_dos_protection_multiplication():
    calc = Calculator()
    # Large multiplication that doesn't necessarily exceed magnitude immediately
    # but could be used to build up large numbers.
    # 2**5000 has bit_length of 5001.
    # (2**5000) * (2**5000) has bit_length sum of 10002.
    expr = f"({2**5000}) * ({2**5000})"
    result = calc.run(expr)
    assert not result.ok
    assert "Multiplication result exceeds bit-length safety limit" in result.output

def test_workspace_reader_truncation(tmp_path):
    workspace = tmp_path / "workspace"
    workspace.mkdir()
    large_file = workspace / "large.txt"
    content = "A" * 100
    large_file.write_text(content)

    reader = WorkspaceReader(workspace)
    # Read with small max_chars
    result = reader.run("large.txt", max_chars=10)
    assert result.ok
    assert len(result.output) > 10
    assert "content truncated to 10 characters" in result.output
    assert result.output.startswith("AAAAAAAAAA")

def test_workspace_reader_safe_read(tmp_path):
    workspace = tmp_path / "workspace"
    workspace.mkdir()
    small_file = workspace / "small.txt"
    small_file.write_text("hello")

    reader = WorkspaceReader(workspace)
    result = reader.run("small.txt", max_chars=10)
    assert result.ok
    assert result.output == "hello"
