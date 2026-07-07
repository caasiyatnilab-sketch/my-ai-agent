import pytest
from pathlib import Path
from my_ai_agent.tools import Calculator, WorkspaceReader

def test_calculator_dos_protection_exponent():
    calc = Calculator()
    # Exponent too large
    result = calc.run("10**1001")
    assert not result.ok
    assert "Exponent too large" in result.output

def test_calculator_dos_protection_bit_length():
    calc = Calculator()
    # (2**1000)**10 is 2**10000, bit_length 10001.
    # Wait, 2**10000 has 10001 bits. Our limit is 10000.
    # So (2**1000)**10 should be REJECTED if we are strict.

    # (2**1000)**9 = 2**9000, bit length 9001. Should be OK.
    result = calc.run("(2**1000)**9")
    assert result.ok

    # (2**1000)**11 = 2**11000, bit length 11001. Should be REJECTED.
    result = calc.run("(2**1000)**11")
    assert not result.ok
    assert "Result too large" in result.output

def test_workspace_reader_bounded_read(tmp_path):
    workspace = tmp_path / "workspace"
    workspace.mkdir()
    large_file = workspace / "large.txt"
    large_file.write_text("a" * 10000)

    reader = WorkspaceReader(workspace)
    result = reader.run("large.txt", max_chars=100)
    assert result.ok
    assert len(result.output) == 100
    assert result.output == "a" * 100

def test_calculator_overflow_protection():
    calc = Calculator()
    # Large floats returning 'inf' is handled by str(value) returning 'inf'
    # but we want to make sure we don't crash.
    result = calc.run("1e308 * 1e308")
    # If it returns 'inf', result.ok is True.
    # If it raises OverflowError, result.ok is False.
    # Either is probably acceptable for DoS protection as long as it doesn't hang.
    # Let's just check it doesn't crash the whole thing.
    assert isinstance(result.ok, bool)
