import pytest
from my_ai_agent.tools import Calculator

def test_calculator_dos_pow():
    calc = Calculator()
    # This should be caught by exponent limit or result magnitude limit
    result = calc.run("2**1000000")
    assert not result.ok
    assert "allowed" in result.output.lower()

def test_calculator_dos_nested_pow():
    calc = Calculator()
    # 2**2**27 was slow (~13s), should be caught
    result = calc.run("2**2**27")
    assert not result.ok
    assert "allowed" in result.output.lower()

def test_calculator_dos_large_mult():
    calc = Calculator()
    # Use powers to avoid decimal parsing limit
    # (2**5000) * (2**5000) = 2**10000
    # bit_length of 2**5000 is 5001. 5001 + 5001 = 10002 > 10000.
    result = calc.run("(2**5000) * (2**5000)")
    assert not result.ok
    assert "maximum" in result.output.lower() or "bit length" in result.output.lower()

def test_calculator_safe_ops():
    calc = Calculator()
    assert calc.run("2 + 2").ok
    assert calc.run("10**3").ok
    assert calc.run("100 * 100").ok
