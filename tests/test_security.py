from my_ai_agent.tools import Calculator, WorkspaceReader


def test_calculator_dos_exponent():
    calc = Calculator()
    result = calc.run("10**1001")
    assert not result.ok
    assert "Exponent too large" in result.output


def test_calculator_dos_magnitude():
    calc = Calculator()
    result = calc.run("10**101")
    assert not result.ok
    assert "Result magnitude exceeds" in result.output


def test_calculator_dos_multiplication():
    calc = Calculator()
    # 10**1000 is about 3322 bits. 10**1000 * 10**1000 * 10**1000 * 10**1000 > 10000 bits
    # Wait, the check is left.bit_length() + right.bit_length() > 10000
    # (10**1000) * (10**1000) would be ~6644 bits.
    # (10**1000 * 10**1000) * (10**1000 * 10**1000)
    # Actually 10**1000 already fails magnitude check.
    # Let's use smaller numbers that stay under 1e100 but have many bits if possible?
    # No, 1e100 is very small compared to 10000 bits.
    # 10000 bits is ~3000 digits. 1e100 is 101 digits.
    # So the magnitude check will almost always trigger first for floats/large ints.
    # But for integers, we might have many bits but small magnitude? No, magnitude is value.

    result = calc.run("10**100 * 10**100")
    assert not result.ok
    assert "Result magnitude exceeds" in result.output


def test_workspacereader_streaming(tmp_path):
    workspace = tmp_path / "workspace"
    workspace.mkdir()
    large_file = workspace / "large.txt"
    with open(large_file, "w") as f:
        f.write("A" * 10000)

    reader = WorkspaceReader(workspace)
    result = reader.run("large.txt", max_chars=100)
    assert result.ok
    assert len(result.output) == 100
    assert result.output == "A" * 100


def test_workspacereader_binary(tmp_path):
    workspace = tmp_path / "workspace"
    workspace.mkdir()
    binary_file = workspace / "binary.bin"
    with open(binary_file, "wb") as f:
        f.write(b"\xff\xfe\xfd")  # Invalid UTF-8

    reader = WorkspaceReader(workspace)
    result = reader.run("binary.bin")
    assert not result.ok
    assert "Binary file detected" in result.output
