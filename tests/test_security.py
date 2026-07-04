import pytest
from pathlib import Path
from my_ai_agent.tools import Calculator, WorkspaceReader

def test_calculator_exponent_limit():
    calc = Calculator()
    # 2**1000 should be OK (approx 1e301, wait, magnitude limit is 1e100)
    # Let's use smaller base
    result = calc.run("2**100")
    assert result.ok is True

    result = calc.run("2**1001")
    assert result.ok is False
    assert "Exponent too large" in result.output

def test_calculator_magnitude_limit():
    calc = Calculator()
    result = calc.run("10**100")
    assert result.ok is True

    result = calc.run("10**101")
    assert result.ok is False
    assert "magnitude too large" in result.output

def test_calculator_multiplication_limit():
    calc = Calculator()
    # Large operands that don't trigger the 4300 digit limit but might be slow
    # 10**1000 has bit length approx 3322.
    # (10**1000) * (10**1000) should be OK (total bits < 10000)
    result = calc.run("(10**1000) * (10**1000)")
    assert result.ok is False # Because magnitude 10**2000 > 10**100
    assert "magnitude too large" in result.output

    # Let's test the bit_length limit specifically
    # 10**2000 * 10**2000 would have > 10000 bits total
    # But wait, 10**2000 is rejected by exponent limit.
    # We need to use multiplication of already large numbers or multiple multiplications.
    # Let's try something that is allowed by exponent but exceeds bit length.
    # 10**1000 is approx 3322 bits.
    # (10**1000) * (10**1000) * (10**1000) * (10**1000)
    # Actually, the check is on each BinOp.
    # So we need one Mult with two large operands.
    op1 = 10**1000
    op2 = 10**1000
    # To bypass exponent limit of 1000 for the operands, we can use smaller exponents
    # (10**500) * (10**500) -> 10**1000 (bits ~ 3322)
    # (10**500 * 10**500) * (10**500 * 10**500)
    expr = "(10**900) * (10**900)"
    result = calc.run(expr)
    assert result.ok is False
    # It might hit bit length limit before or after magnitude.
    # 10**1800 magnitude > 10**100.
    assert "too large" in result.output

def test_workspace_reader_truncation(tmp_path):
    reader = WorkspaceReader(tmp_path)
    large_file = tmp_path / "large.txt"
    large_file.write_text("a" * 100, encoding="utf-8")

    result = reader.run("large.txt", max_chars=10)
    assert result.ok is True
    assert len(result.output) > 10
    assert "[... content truncated ...]" in result.output
    assert result.output.startswith("aaaaaaaaaa")

def test_workspace_reader_binary_file(tmp_path):
    reader = WorkspaceReader(tmp_path)
    binary_file = tmp_path / "binary.bin"
    binary_file.write_bytes(b"\xff\xfe\xfd")

    result = reader.run("binary.bin")
    assert result.ok is False
    assert "decode" in result.output
